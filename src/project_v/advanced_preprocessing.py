"""Optional central, fit-only preprocessing stages for classification."""

import math

import numpy as np
from sklearn.base import BaseEstimator, ClassifierMixin, TransformerMixin, clone
from sklearn.decomposition import PCA
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.utils.validation import check_array, check_is_fitted


ADVANCED_KEYS = ("outlier_iqr_factor", "feature_selection_k", "pca_components", "class_imbalance")


def advanced_enabled(settings):
    settings = settings or {}
    return (any(key in settings for key in ADVANCED_KEYS[:3])
            or settings.get("class_imbalance", "none") != "none"
            or settings.get("outlier_method") == "iqr"
            or any(rule.get("outlier_method") == "iqr" or "outlier_iqr_factor" in rule
                   for rule in settings.get("columns", {}).values()))


def validate_advanced(settings):
    if "outlier_iqr_factor" in settings:
        value = settings["outlier_iqr_factor"]
        if type(value) not in (int, float) or not math.isfinite(value) or value <= 0:
            raise ValueError("outlier_iqr_factor must be a positive finite number")
    if "feature_selection_k" in settings:
        value = settings["feature_selection_k"]
        if type(value) is not int or value < 1:
            raise ValueError("feature_selection_k must be a positive integer")
    if "pca_components" in settings:
        value = settings["pca_components"]
        if not ((type(value) is int and value >= 1) or
                (type(value) is float and 0 < value < 1)):
            raise ValueError("pca_components must be a positive integer or a variance fraction in (0, 1)")
    if settings.get("class_imbalance", "none") not in ("none", "random_over", "random_under"):
        raise ValueError("class_imbalance must be none, random_over or random_under")


class IQRClipper(TransformerMixin, BaseEstimator):
    """Learn Tukey fences on fit data, clip values without dropping rows."""

    def __init__(self, factor=1.5):
        self.factor = factor

    def fit(self, X, y=None):
        X = check_array(X, dtype=float)
        q1, q3 = np.quantile(X, [0.25, 0.75], axis=0)
        iqr = q3 - q1
        # A zero IQR supplies no useful bound (e.g. rare binary events).
        self.lower_ = np.where(iqr > 0, q1 - self.factor * iqr, -np.inf)
        self.upper_ = np.where(iqr > 0, q3 + self.factor * iqr, np.inf)
        self.n_features_in_ = X.shape[1]
        return self

    def transform(self, X):
        check_is_fitted(self, "lower_")
        X = check_array(X, dtype=float)
        if X.shape[1] != self.n_features_in_:
            raise ValueError("IQR clipper feature count differs from fit")
        return np.clip(X, self.lower_, self.upper_)


class StrictSelectKBest(SelectKBest):
    def fit(self, X, y):
        if self.k != "all" and self.k > X.shape[1]:
            raise ValueError("feature_selection_k exceeds the prepared feature count")
        return super().fit(X, y)


def resample_indices(y, method, seed):
    """Balance observed classes by sampling training-row positions only."""
    y = np.asarray(y)
    if y.ndim != 1 or not y.size:
        raise ValueError("Expected a nonempty one-dimensional label array")
    classes, inverse, counts = np.unique(y, return_inverse=True, return_counts=True)
    if len(classes) < 2:
        raise ValueError("Resampling requires at least two observed classes")
    rng = np.random.default_rng(seed)
    if method == "random_over":
        target = counts.max()
        groups = [np.flatnonzero(inverse == i) for i in range(len(classes))]
        rows = np.concatenate([*groups, *[rng.choice(group, target - len(group), replace=True)
                                           for group in groups]])
    elif method == "random_under":
        target = counts.min()
        rows = np.concatenate([rng.choice(np.flatnonzero(inverse == i), target, replace=False)
                               for i in range(len(classes))])
    else:
        raise ValueError(f"Unsupported resampling method: {method}")
    return rng.permutation(rows)


class ResampledClassifier(ClassifierMixin, BaseEstimator):
    """Resample during fit only; inference preserves every input row."""

    def __init__(self, estimator, method, seed):
        self.estimator = estimator
        self.method = method
        self.seed = seed

    def fit(self, X, y):
        values = check_array(X, dtype=float)
        labels = np.asarray(y)
        if len(values) != len(labels):
            raise ValueError("Features and labels differ in length")
        rows = resample_indices(labels, self.method, self.seed)
        self.estimator_ = clone(self.estimator).fit(values[rows], labels[rows])
        self.classes_ = self.estimator_.classes_
        self.n_features_in_ = values.shape[1]
        self.sample_indices_ = rows
        self.class_counts_before_ = dict(zip(*np.unique(labels, return_counts=True)))
        self.class_counts_after_ = dict(zip(*np.unique(labels[rows], return_counts=True)))
        return self

    def predict(self, X):
        check_is_fitted(self, "estimator_")
        return self.classes_[np.argmax(self.predict_proba(X), axis=1)]

    def predict_proba(self, X):
        check_is_fitted(self, "estimator_")
        return self.estimator_.predict_proba(check_array(X, dtype=float))


def advanced_steps(settings, estimator, seed, family):
    """Steps after column preparation: select, reduce, then resample and fit."""
    settings = settings or {}
    validate_advanced(settings)
    steps = []
    if "feature_selection_k" in settings:
        steps.append(StrictSelectKBest(f_classif, k=settings["feature_selection_k"]))
    if "pca_components" in settings:
        steps.append(PCA(n_components=settings["pca_components"], svd_solver="full"))
    method = settings.get("class_imbalance", "none")
    if method != "none":
        if family == "linear_svm":
            raise ValueError("Resampling with calibrated linear SVM is not supported yet")
        estimator = ResampledClassifier(estimator, method, seed)
    return [*steps, estimator]
