"""Late fusion of named class probabilities from independently fitted parties."""

import numpy as np
import pandas as pd
from scipy.optimize import minimize

from .evaluation import evaluate, validate_probabilities


def align_scores(scores, ids, classes):
    if not ids.is_unique or len(ids) == 0:
        raise ValueError("Fusion requires nonempty, unique sample IDs")
    if not scores.index.is_unique or set(scores.index) != set(ids):
        raise ValueError("Party score IDs differ from the requested observations")
    if not scores.columns.is_unique or set(scores.columns) != set(classes):
        raise ValueError("Party score columns differ from the declared classes")
    aligned = scores.loc[ids, list(classes)]
    validate_probabilities(aligned, classes)
    return aligned


def predict_fusion(state, party_scores):
    members = state["members"]
    classes = state["classes"]
    weights = np.array([member["weight"] for member in members])
    if not len(weights) or np.any(weights < 0) or not np.isclose(weights.sum(), 1, rtol=0, atol=1e-10):
        raise ValueError("Fusion weights must be nonnegative and sum to one")
    ids = party_scores[members[0]["party"]].index
    tables = [align_scores(party_scores[m["party"]], ids, classes).to_numpy() for m in members]
    return pd.DataFrame(np.average(tables, axis=0, weights=weights), index=ids, columns=classes)


def optimize_weights(true_probabilities, equal):
    # Rows are observations. Only each party's probability of the true class
    # enters categorical log-loss. Clip zero probabilities for finite loss.
    floor = np.finfo(float).eps

    def objective(weights):
        mixed = true_probabilities @ weights
        clipped = np.maximum(mixed, floor)
        loss = -np.log(clipped).mean()
        gradient = -(true_probabilities.T @ ((mixed > floor) / clipped)) / len(mixed)
        return loss, gradient

    result = minimize(
        objective, equal, method="SLSQP", jac=True, bounds=[(0, 1)] * len(equal),
        constraints=[{"type": "eq", "fun": lambda w: w.sum() - 1, "jac": lambda w: np.ones_like(w)}],
        options={"ftol": 1e-12, "maxiter": 500},
    )
    weights = result.x
    if (not result.success or not np.isfinite(weights).all() or weights.min() < -1e-10
            or abs(weights.sum() - 1) > 1e-10):
        raise ValueError(f"Fusion weight optimization failed: {result.message}")
    weights = weights.clip(min=0)
    weights /= weights.sum()
    loss = float(objective(weights)[0])
    baseline = float(objective(equal)[0])
    if loss > baseline + 1e-10:
        raise ValueError("Optimized selection log-loss exceeds equal weighting")
    return weights, {
        "solver": "SLSQP", "converged": True, "message": str(result.message),
        "iterations": int(result.nit), "selection_log_loss": loss,
        "equal_selection_log_loss": baseline, "probability_floor": float(floor),
    }


def fit_fusion(party_scores, model_ids, labels, classes):
    if not party_scores or party_scores.keys() != model_ids.keys():
        raise ValueError("Each party score table requires a corresponding model ID")
    parties = sorted(party_scores)
    tables = [align_scores(party_scores[p], labels.index, classes) for p in parties]
    macro_f1 = [evaluate(table, labels, classes)[0]["macro_f1"] for table in tables]
    best = int(np.argmax(macro_f1))  # Sorted party IDs break exact ties.
    equal = np.full(len(parties), 1 / len(parties))
    target = pd.Index(classes).get_indexer(labels)
    true_probabilities = np.column_stack([
        table.to_numpy()[np.arange(len(labels)), target] for table in tables
    ])
    optimized, diagnostics = optimize_weights(true_probabilities, equal)

    def state(rule, active, weights):
        return {
            "rule": rule, "classes": list(classes), "members": [
                {"party": p, "model_id": model_ids[p], "weight": float(w)}
                for p, w in zip(active, weights, strict=True)
            ],
        }

    best_state = state("best_party", [parties[best]], [1.0])
    best_state["selection_macro_f1"] = [
        {"party": p, "macro_f1": score} for p, score in zip(parties, macro_f1, strict=True)
    ]
    learned_state = state("learned_weights", parties, optimized)
    learned_state["optimization"] = diagnostics
    return [best_state, state("equal_weights", parties, equal), learned_state]
