import numpy as np
from sklearn.metrics import accuracy_score, confusion_matrix, precision_recall_fscore_support


def validate_probabilities(scores, classes):
    if tuple(scores.columns) != tuple(classes):
        raise ValueError("Inconsistent evaluation classes")
    values = scores.to_numpy()
    if (not np.isfinite(values).all() or np.any(values < 0)
            or not np.allclose(values.sum(axis=1), 1, rtol=0, atol=1e-10)):
        raise ValueError("Invalid class probabilities")


def evaluate(scores, labels, classes):
    if not scores.index.is_unique or not labels.index.is_unique or set(scores.index) != set(labels.index):
        raise ValueError("Prediction and label IDs must match one-to-one")
    if not set(labels).issubset(classes):
        raise ValueError("Inconsistent evaluation classes")
    validate_probabilities(scores, classes)
    truth = labels.reindex(scores.index)
    predicted = scores.idxmax(axis=1)
    _, recall, f1, support = precision_recall_fscore_support(
        truth, predicted, labels=list(classes), zero_division=0,
    )
    metrics = {
        "classes": list(classes), "n_test": len(truth), "macro_f1": float(f1.mean()),
        "accuracy": float(accuracy_score(truth, predicted)),
        "confusion_matrix": confusion_matrix(truth, predicted, labels=list(classes)).tolist(),
        "per_class": {
            label: {"f1": float(f1[i]), "recall": float(recall[i]), "support": int(support[i])}
            for i, label in enumerate(classes)
        },
        "undefined_metric_value": 0, "decision": "argmax_first_in_declared_class_order",
    }
    predictions = scores.add_prefix("score_")
    predictions.insert(0, "predicted_label", predicted)
    predictions.insert(0, "true_label", truth)
    return metrics, predictions
