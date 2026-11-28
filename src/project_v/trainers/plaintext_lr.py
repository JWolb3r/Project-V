"""One binary LR update on aligned feature blocks (unencrypted control, fixed zero bias)."""

import json

import numpy as np
from scipy.special import expit


def update(blocks, weights, labels, learning_rate):
    """One full-batch gradient step on mean logistic loss, without regularization."""
    if not blocks or len(blocks) != len(weights):
        raise ValueError("Each party needs one feature block and weight vector")
    labels = np.asarray(labels)
    if labels.ndim != 1 or not labels.size or not np.isin(labels, [0, 1]).all():
        raise ValueError("Expected one binary label per observation")
    if not np.isfinite(learning_rate) or learning_rate <= 0:
        raise ValueError("Expected a finite positive learning rate")
    contributions = []
    for block, weight in zip(blocks, weights):
        if block.ndim != 2 or block.shape[0] != labels.size or weight.shape != (block.shape[1],):
            raise ValueError("Feature block and weights must match the aligned observations")
        if not np.isfinite(block).all() or not np.isfinite(weight).all():
            raise ValueError("Expected finite features and weights")
        contributions.append(block @ weight)
    score = np.sum(contributions, axis=0)
    probability = expit(score)
    residual = probability - labels
    gradients = [block.T @ residual / labels.size for block in blocks]
    fitted = [weight - learning_rate * grad for weight, grad in zip(weights, gradients)]
    return contributions, score, probability, residual, gradients, fitted


def mail_example():
    """Party A holds link count and label, party B holds the word count."""
    blocks = [np.array([[2.0]]), np.array([[1.0]])]
    weights = [np.array([0.2]), np.array([0.3])]
    result = {}
    for name, features, initial in (
        ("central", [np.column_stack(blocks)], [np.concatenate(weights)]),
        ("vertical_plaintext", blocks, weights),
    ):
        parts, score, prob, residual, gradients, fitted = update(features, initial, [1], 0.1)
        new_score = sum(block @ weight for block, weight in zip(features, fitted))
        result[name] = {
            "contributions": [part.item() for part in parts], "score": score.item(),
            "probability": prob.item(), "residual": residual.item(),
            "gradient": np.concatenate(gradients).tolist(),
            "weights_after": np.concatenate(fitted).tolist(),
            "score_after": new_score.item(), "probability_after": expit(new_score).item(),
        }
    return result


if __name__ == "__main__":
    print(json.dumps(mail_example(), indent=2))
