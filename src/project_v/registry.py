"""Capabilities of the fixed-parameter classification trainers."""

from importlib import import_module


PLAINTEXT_PAIRED_ARMS = ("vertical_transfer", "vertical_hpo")
SECUREBOOST_PAIRED_ARMS = ("secureboost_transfer", "secureboost_hpo")
TRANSFER_ARMS = (PLAINTEXT_PAIRED_ARMS[0], SECUREBOOST_PAIRED_ARMS[0])
PAIRED_ARMS = (*PLAINTEXT_PAIRED_ARMS, *SECUREBOOST_PAIRED_ARMS)
VERTICAL_ARMS = ("vertical_plaintext", *PLAINTEXT_PAIRED_ARMS)
SECUREBOOST_ARM = "secureboost"
SECUREBOOST_ARMS = (SECUREBOOST_ARM, *SECUREBOOST_PAIRED_ARMS)
BLOCKWISE_FAMILIES = ("linear_svm", "random_forest", "neural_network", "naive_bayes", "knn")

CENTRAL_DEFAULTS = {
    "linear_svm": {"C": 1.0, "max_iter": 2000},
    "random_forest": {"n_estimators": 100, "max_depth": 12},
    "xgboost": {"n_estimators": 100, "max_depth": 6, "learning_rate": 0.1},
    "neural_network": {"hidden_width": [32, 16, 8, 4, 2], "max_iter": 500, "alpha": 0.0001},
    "naive_bayes": {"var_smoothing": 1e-9},
    "knn": {"n_neighbors": 5, "p": 2},
}

SEARCH_DEFAULTS = {
    "linear_svm": ("C", (0.1, 1.0, 10.0)),
    "random_forest": ("max_depth", (4, 8, 12)),
    "xgboost": ("max_depth", (3, 6, 9)),
    "neural_network": ("alpha", (0.0001, 0.001, 0.01)),
    "naive_bayes": ("var_smoothing", (1e-9, 1e-7, 1e-5)),
    "knn": ("n_neighbors", (3, 5, 11)),
}
TRAINERS = {
    "logistic": ("project_v.trainers.sklearn", ("central", "label_holder_local", "party_local", *VERTICAL_ARMS)),
    **{family: ("project_v.trainers.sklearn",
                ("central", "label_holder_local", "party_local") +
                (VERTICAL_ARMS if family in BLOCKWISE_FAMILIES else SECUREBOOST_ARMS))
       for family in CENTRAL_DEFAULTS},
}


def hidden_layer_sizes(width):
    # Older profiles and manifests specify a single integer.
    sizes = [width] if type(width) is int else width
    if not isinstance(sizes, list) or not sizes or any(type(n) is not int or n < 1 for n in sizes):
        raise ValueError("hidden_width: expected a positive integer or a nonempty list of positive integers")
    return tuple(sizes)


def validate_arms(family, arms):
    if not isinstance(family, str) or family not in TRAINERS:
        raise ValueError(f"Unsupported trainer family: {family}")
    for arm in arms:
        if arm not in TRAINERS[family][1]:
            raise ValueError(f"Unsupported {family} trainer arm: {arm}")


def adapter_for(family):
    return import_module(TRAINERS[family][0])
