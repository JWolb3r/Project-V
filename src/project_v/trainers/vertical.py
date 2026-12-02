"""Dispatch common plaintext fits and implement blockwise binary LR."""

from dataclasses import dataclass

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit

from ..views import align_party_blocks, raw_party_blocks
from .sklearn import local_preparation


@dataclass
class VerticalModel:
    mapping: object
    scalers: dict
    weights: dict
    intercept: float
    classes: tuple

    def predict_raw(self, features):
        return self.predict_blocks(raw_party_blocks(features, self.mapping))

    def predict_blocks(self, raw_blocks):
        ids = next(iter(raw_blocks.values())).index if raw_blocks else []
        if not len(ids) or pd.Index(ids).hasnans:
            raise ValueError("Expected nonempty sample IDs")
        aligned = align_party_blocks(raw_blocks, self.mapping, ids, raw=True)
        score = np.full(len(ids), self.intercept)
        for party, frame in aligned.items():
            values = self.scalers[party].transform(frame).to_numpy()
            if not np.isfinite(values).all():
                raise ValueError("Expected finite raw features")
            score += values @ self.weights[party]
        return pd.DataFrame({self.classes[0]: expit(-score), self.classes[1]: expit(score)}, index=ids)


def fit_vertical(spec, blocks, labels, classes, mapping, scaler, seed=None):
    if spec.family != "logistic":
        from .blockwise import fit_block_model

        return fit_block_model(spec, blocks, labels, classes, mapping, scaler, seed)
    aligned = align_party_blocks(blocks, mapping, labels.index)
    if labels.index.hasnans or len(classes) != 2 or set(labels) != set(classes):
        raise ValueError("Vertical LR requires two observed classes and valid fit IDs")
    arrays = [aligned[p].to_numpy() for p in range(mapping.spec.parties)]
    offsets = np.cumsum([0] + [block.shape[1] for block in arrays])
    slices = [slice(start, end) for start, end in zip(offsets, offsets[1:])]
    target = (labels == classes[1]).to_numpy(dtype=float)
    penalty = 1 / (spec.C * len(labels))

    def objective(params):
        weights = params[:-1]
        score = params[-1] + sum(block @ weights[s] for block, s in zip(arrays, slices))
        residual = expit(score) - target
        loss = np.logaddexp(0, (1 - 2 * target) * score).mean()
        gradient = np.concatenate([block.T @ residual / len(target) for block in arrays])
        return (loss + penalty * (weights @ weights) / 2,
                np.append(gradient + penalty * weights, residual.mean()))

    result = minimize(objective, np.zeros(offsets[-1] + 1), jac=True, method="L-BFGS-B",
                      options={"maxiter": spec.max_iter, "gtol": 1e-4, "ftol": 64 * np.finfo(float).eps,
                               "maxls": 50})
    if not result.success:
        raise ValueError(f"Vertical logistic regression did not converge: {result.message}")
    return VerticalModel(mapping, {p: local_preparation(scaler, frame.columns) for p, frame in aligned.items()},
                         {p: result.x[s].copy() for p, s in enumerate(slices)}, float(result.x[-1]), classes)
