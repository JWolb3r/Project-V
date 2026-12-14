"""Common models over aligned feature blocks in a single plaintext process."""

import warnings
from dataclasses import dataclass

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.spatial.distance import cdist
from scipy.special import expit, logsumexp, softmax
from sklearn.exceptions import ConvergenceWarning
from sklearn.model_selection import StratifiedKFold

from ..registry import hidden_layer_sizes
from ..views import align_party_blocks, raw_party_blocks
from .sklearn import local_preparation


@dataclass
class BlockModel:
    mapping: object
    transforms: tuple
    classes: tuple
    model: object

    def predict_raw(self, features):
        return self.predict_blocks(raw_party_blocks(features, self.mapping))

    def predict_blocks(self, raw_blocks):
        ids = next(iter(raw_blocks.values())).index if raw_blocks else pd.Index([])
        if ids.empty or ids.hasnans:
            raise ValueError("Expected nonempty sample IDs")
        aligned = align_party_blocks(raw_blocks, self.mapping, ids, raw=True)
        arrays = tuple(transform.transform(aligned[p]).to_numpy(dtype=float)
                       for p, transform in enumerate(self.transforms))
        return pd.DataFrame(self.model.predict(arrays), index=ids, columns=self.classes)


def fit_block_model(spec, blocks, labels, classes, mapping, scaler, seed):
    if labels.index.hasnans or not labels.index.is_unique or set(labels) != set(classes):
        raise ValueError("Expected all declared classes and unique, valid fit IDs")
    aligned = align_party_blocks(blocks, mapping, labels.index)
    arrays = tuple(aligned[p].to_numpy(dtype=float) for p in range(mapping.spec.parties))
    target = pd.Index(classes).get_indexer(labels)
    transforms = tuple(local_preparation(scaler, aligned[p].columns) for p in range(mapping.spec.parties))
    fit = FITTERS[spec.family]
    canonical = pd.Index(mapping.columns)
    feature_ids = tuple(canonical.get_indexer(frame.columns) for frame in aligned.values())
    model = fit(arrays, target, len(classes), spec.parameters, seed, feature_ids)
    return BlockModel(mapping, transforms, classes, model)


def optimize(objective, initial, max_iter, algorithm, *, maxls=20):
    result = minimize(objective, initial, jac=True, method="L-BFGS-B",
                      options={"maxiter": max_iter, "gtol": 1e-4, "ftol": 64 * np.finfo(float).eps,
                               "maxls": maxls})
    if not result.success:
        if (result.status != 1 or result.nit < max_iter or not np.isfinite(result.fun)
                or not np.isfinite(result.x).all()):
            raise ValueError(f"{algorithm} did not converge: {result.message}")
        warnings.warn(f"{algorithm} reached max_iter={max_iter}. Using the last weights.",
                      ConvergenceWarning, stacklevel=2)
    return result.x


def weight_shapes(blocks, width):
    return [((block.shape[1], width), block.shape[1] * width) for block in blocks]


def unpack_weights(flat, shapes):
    offset = 0
    weights = []
    for shape, size in shapes:
        weights.append(flat[offset:offset + size].reshape(shape))
        offset += size
    return weights, flat[offset:]


def add_partials(blocks, weights, bias):
    return bias + sum(block @ weight for block, weight in zip(blocks, weights, strict=True))


@dataclass
class LinearMargin:
    weights: list
    bias: np.ndarray

    def margins(self, blocks):
        return add_partials(blocks, self.weights, self.bias)


@dataclass
class CalibratedMargins:
    folds: tuple
    classes: int

    def predict(self, blocks):
        scores = np.zeros((len(blocks[0]), self.classes))
        for model, slope, bias in self.folds:
            calibrated = expit(model.margins(blocks) * slope + bias)
            if self.classes == 2:
                scores += np.column_stack((1 - calibrated[:, 0], calibrated[:, 0]))
            else:
                totals = calibrated.sum(axis=1, keepdims=True)
                scores += np.divide(calibrated, totals, out=np.full_like(calibrated, 1 / self.classes),
                                    where=totals > 0)
        return scores / len(self.folds)


def fit_sigmoid(margins, positive):
    # Platt scaling smooths the binary targets on the held-out calibration fold.
    positives = positive.sum()
    negatives = len(positive) - positives
    targets = np.where(positive, (positives + 1) / (positives + 2), 1 / (negatives + 2))

    def objective(params):
        logits = params[0] * margins + params[1]
        loss = np.logaddexp(0, logits) - targets * logits
        residual = expit(logits) - targets
        return loss.sum(), np.array([margins @ residual, residual.sum()])

    initial = np.array([0., np.log((positives + 1) / (negatives + 1))])
    return optimize(objective, initial, 500, "Vertical SVM calibration")


def fit_margin(blocks, target, classes, params, seed, feature_ids):
    if np.bincount(target, minlength=classes).min() < 3:
        raise ValueError("Vertical SVM calibration requires at least three rows per class")
    calibrated_folds = []
    for fit, valid in StratifiedKFold(3).split(target, target):
        model = fit_squared_hinge(tuple(block[fit] for block in blocks), target[fit], classes, params)
        margins = model.margins(tuple(block[valid] for block in blocks))
        positive_classes = [1] if classes == 2 else range(classes)
        slope, bias = np.array([fit_sigmoid(margins[:, j], target[valid] == label)
                                for j, label in enumerate(positive_classes)]).T
        calibrated_folds.append((model, slope, bias))
    return CalibratedMargins(tuple(calibrated_folds), classes)


def fit_squared_hinge(blocks, target, classes, params):
    width = 1 if classes == 2 else classes
    shapes = weight_shapes(blocks, width)
    signed = 2 * (target[:, None] == (np.array([1]) if width == 1 else np.arange(classes))) - 1
    penalty = 1 / (params["C"] * len(target))

    def objective(flat):
        weights, bias = unpack_weights(flat, shapes)
        shortfall = np.maximum(0, 1 - signed * add_partials(blocks, weights, bias))
        residual = -2 * signed * shortfall / len(target)
        gradient = [(block.T @ residual).ravel() for block in blocks]
        gradient.append(residual.sum(axis=0))
        return (np.square(shortfall).sum() / len(target) + penalty * (flat @ flat) / 2,
                np.concatenate(gradient) + penalty * flat)

    flat = optimize(objective, np.zeros(sum(size for _, size in shapes) + width),
                    params["max_iter"], "Vertical linear SVM")
    return LinearMargin(*unpack_weights(flat, shapes))


@dataclass
class SplitMLP:
    input_weights: list
    hidden_bias: np.ndarray
    output_weights: np.ndarray
    output_bias: np.ndarray
    hidden_layers: tuple = ()

    def logits(self, blocks):
        hidden = np.maximum(0, add_partials(blocks, self.input_weights, self.hidden_bias))
        activations = [hidden]
        for weights, bias in self.hidden_layers:
            hidden = np.maximum(0, hidden @ weights + bias)
            activations.append(hidden)
        return hidden @ self.output_weights + self.output_bias, activations

    def predict(self, blocks):
        logits, _ = self.logits(blocks)
        if logits.shape[1] == 1:
            return np.column_stack((expit(-logits[:, 0]), expit(logits[:, 0])))
        return softmax(logits, axis=1)


def fit_mlp(blocks, target, classes, params, seed, feature_ids):
    widths = hidden_layer_sizes(params["hidden_width"])
    outputs = 1 if classes == 2 else classes
    feature_count = sum(block.shape[1] for block in blocks)
    penalty = params["alpha"] / len(target)
    rows = np.arange(len(target))
    rng = np.random.RandomState(seed)
    # Draw the first layer in canonical feature order before splitting by party.
    bound = np.sqrt(6 / (feature_count + widths[0]))
    first = rng.uniform(-bound, bound, (feature_count, widths[0]))
    initial = [first[ids] for ids in feature_ids]
    initial.append(rng.uniform(-bound, bound, widths[0]))
    for inputs, units in zip(widths, (*widths[1:], outputs), strict=True):
        bound = np.sqrt(6 / (inputs + units))
        initial.extend((rng.uniform(-bound, bound, (inputs, units)),
                        rng.uniform(-bound, bound, units)))
    shapes = [(array.shape, array.size) for array in initial]
    initial = np.concatenate([array.ravel() for array in initial])

    def unpack(flat):
        parts, _ = unpack_weights(flat, shapes)
        count = len(blocks)
        shared = parts[count + 1:-2]
        layers = tuple(zip(shared[::2], shared[1::2], strict=True))
        return SplitMLP(parts[:count], parts[count], parts[-2], parts[-1], layers)

    def objective(flat):
        model = unpack(flat)
        logits, activations = model.logits(blocks)
        if outputs == 1:
            loss = np.logaddexp(0, logits[:, 0]) - target * logits[:, 0]
            residual = expit(logits) - target[:, None]
        else:
            loss = logsumexp(logits, axis=1) - logits[rows, target]
            residual = softmax(logits, axis=1)
            residual[rows, target] -= 1
        residual /= len(target)
        weights = [w for w, _ in model.hidden_layers] + [model.output_weights]
        loss = loss.mean() + penalty / 2 * sum(
            np.square(w).sum() for w in (*model.input_weights, *weights))
        # Backpropagate through shared layers, then distribute the first gradient.
        dense_gradients = []
        for hidden, weight in zip(reversed(activations), reversed(weights), strict=True):
            dense_gradients.append(((hidden.T @ residual + penalty * weight).ravel(),
                                    residual.sum(axis=0)))
            residual = (residual @ weight.T) * (hidden > 0)
        gradients = [(block.T @ residual + penalty * weight).ravel()
                     for block, weight in zip(blocks, model.input_weights, strict=True)]
        gradients.append(residual.sum(axis=0))
        for pair in reversed(dense_gradients):
            gradients.extend(pair)
        return loss, np.concatenate(gradients)

    return unpack(optimize(objective, initial, params["max_iter"], "Vertical MLP"))


@dataclass
class GaussianBlocks:
    means: tuple
    variances: tuple
    log_priors: np.ndarray

    def predict(self, blocks):
        scores = np.broadcast_to(self.log_priors, (len(blocks[0]), len(self.log_priors))).copy()
        for block, means, variances in zip(blocks, self.means, self.variances, strict=True):
            for j, (mean, var) in enumerate(zip(means, variances, strict=True)):
                scores[:, j] -= 0.5 * (np.log(2 * np.pi) + np.log(var) + (block - mean)**2 / var).sum(axis=1)
        return softmax(scores, axis=1)


def fit_gaussian(blocks, target, classes, params, seed, feature_ids):
    class_rows = [np.flatnonzero(target == label) for label in range(classes)]
    eps = params["var_smoothing"] * max(block.var(axis=0).max() for block in blocks)
    if eps == 0:
        eps = np.finfo(float).eps

    def statistics(block):
        means, variances = [], []
        for rows in class_rows:
            values = block[rows]
            means.append(values.mean(axis=0))
            variances.append(values.var(axis=0) + eps)
        return np.stack(means), np.stack(variances)

    means, variances = zip(*(statistics(block) for block in blocks), strict=True)
    priors = np.bincount(target, minlength=classes) / len(target)
    return GaussianBlocks(means, variances, np.log(priors))


@dataclass
class Neighbors:
    reference: tuple
    target: np.ndarray
    k: int
    p: int
    classes: int

    def predict(self, blocks):
        output = np.empty((len(blocks[0]), self.classes))
        # Bound the temporary query-by-reference matrices.
        batch = max(1, min(256, 1_000_000 // len(self.target)))
        for start in range(0, len(output), batch):
            stop = min(start + batch, len(output))
            distances = np.zeros((stop - start, len(self.target)))
            for block, reference in zip(blocks, self.reference, strict=True):
                query = block[start:stop]
                if self.p == 1:
                    distances += cdist(query, reference, "cityblock")
                elif self.p == 2:
                    distances += cdist(query, reference, "sqeuclidean")
                else:
                    distances += cdist(query, reference, "minkowski", p=self.p)**self.p
            if not np.isfinite(distances).all():
                raise ValueError("Nonfinite blockwise distances")
            nearest = np.argsort(distances, axis=1, kind="stable")[:, :self.k]
            for i, labels in enumerate(self.target[nearest], start):
                output[i] = np.bincount(labels, minlength=self.classes) / self.k
        return output


def fit_neighbors(blocks, target, classes, params, seed, feature_ids):
    k = params["n_neighbors"]
    if k > len(target):
        raise ValueError("n_neighbors exceeds the number of fit rows")
    return Neighbors(blocks, target, k, params["p"], classes)


@dataclass
class Node:
    label: int
    party: int = -1
    column: int = -1
    threshold: float = 0.0
    left: object = None
    right: object = None

    def vote(self, blocks, rows, out):
        if not len(rows):
            return
        if self.left is None:
            out[rows] = self.label
        else:
            left = blocks[self.party][rows, self.column] <= self.threshold
            self.left.vote(blocks, rows[left], out)
            self.right.vote(blocks, rows[~left], out)


@dataclass
class BlockForest:
    trees: list
    classes: int

    def predict(self, blocks):
        rows = np.arange(len(blocks[0]))
        counts = np.zeros((len(rows), self.classes))
        votes = np.empty(len(rows), dtype=int)
        for tree in self.trees:
            tree.vote(blocks, rows, votes)
            counts[rows, votes] += 1
        return counts / len(self.trees)


def split_proposal(values, rows, target, totals, classes):
    order = np.argsort(values[rows], kind="stable")
    ordered = rows[order]
    sorted_values = values[ordered]
    positions = np.flatnonzero(sorted_values[:-1] < sorted_values[1:])
    if not len(positions):
        return None
    left_counts = np.cumsum(target[ordered, None] == np.arange(classes), axis=0)[positions]
    right_counts = totals - left_counts
    size = positions + 1
    purity = ((left_counts**2).sum(axis=1) / size +
              (right_counts**2).sum(axis=1) / (len(rows) - size))
    best = purity.argmax()
    split = positions[best]
    a, b = sorted_values[split:split + 2]
    threshold = a / 2 + b / 2
    return float(purity[best]), float(threshold if threshold < b else a)


def fit_forest(blocks, target, classes, params, seed, feature_ids):
    references = sorted((index, p, j) for p, ids in enumerate(feature_ids)
                        for j, index in enumerate(ids))
    count = len(references)
    max_features = max(1, int(np.sqrt(count)))
    rng = np.random.default_rng(seed)

    def grow(rows, depth):
        totals = np.bincount(target[rows], minlength=classes)
        node = Node(int(totals.argmax()))
        if depth == params["max_depth"] or np.count_nonzero(totals) == 1:
            return node
        best = None
        for order, candidate in enumerate(rng.permutation(count)):
            if order >= max_features and best is not None:
                break
            _, p, j = references[candidate]
            proposal = split_proposal(blocks[p][:, j], rows, target, totals, classes)
            if proposal is not None and (best is None or proposal[0] > best[0]):
                best = (*proposal, p, j)
        if best is not None:
            _, node.threshold, node.party, node.column = best
            left = blocks[node.party][rows, node.column] <= node.threshold
            node.left = grow(rows[left], depth + 1)
            node.right = grow(rows[~left], depth + 1)
        return node

    trees = [grow(rng.integers(len(target), size=len(target)), 0)
             for _ in range(params["n_estimators"])]
    return BlockForest(trees, classes)


FITTERS = {
    "linear_svm": fit_margin,
    "neural_network": fit_mlp,
    "naive_bayes": fit_gaussian,
    "knn": fit_neighbors,
    "random_forest": fit_forest,
}
