"""Capabilities of the fixed-parameter classification trainers."""

from importlib import import_module


PAIRED_ARMS = ("vertical_transfer", "vertical_hpo")
VERTICAL_ARMS = ("vertical_plaintext", *PAIRED_ARMS)

CENTRAL_DEFAULTS = {
    "linear_svm": {"C": 1.0, "max_iter": 2000},
    "random_forest": {"n_estimators": 100, "max_depth": 12},
    "xgboost": {"n_estimators": 100, "max_depth": 6, "learning_rate": 0.1},
    "neural_network": {"hidden_width": 32, "max_iter": 200, "alpha": 0.0001},
    "naive_bayes": {"var_smoothing": 1e-9},
    "knn": {"n_neighbors": 5, "p": 2},
}

TRAINERS = {
    "logistic": ("project_v.trainers.sklearn", ("central", "label_holder_local", "party_local", *VERTICAL_ARMS)),
    **{family: ("project_v.trainers.sklearn",
                ("central", "label_holder_local", "party_local"))
       for family in CENTRAL_DEFAULTS},
}


def validate_arms(family, arms):
    if not isinstance(family, str) or family not in TRAINERS:
        raise ValueError(f"Unsupported trainer family: {family}")
    for arm in arms:
        if arm not in TRAINERS[family][1]:
            raise ValueError(f"Unsupported {family} trainer arm: {arm}")


def adapter_for(family):
    return import_module(TRAINERS[family][0])
