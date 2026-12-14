import warnings
from copy import copy

import joblib
import pandas as pd
from sklearn.exceptions import ConvergenceWarning
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import LinearSVC

from ..preprocessing import ColumnPreparation
from ..registry import hidden_layer_sizes

def make_estimator(spec, seed):
    if spec.family == "linear_svm":
        return CalibratedClassifierCV(LinearSVC(**spec.parameters, random_state=seed), cv=3)
    if spec.family == "random_forest":
        return RandomForestClassifier(**spec.parameters, random_state=seed)
    if spec.family == "neural_network":
        parameters = spec.parameters.copy()
        sizes = hidden_layer_sizes(parameters.pop("hidden_width"))
        return MLPClassifier(hidden_layer_sizes=sizes, random_state=seed, solver="lbfgs", **parameters)
    if spec.family == "naive_bayes":
        return GaussianNB(**spec.parameters)
    if spec.family == "knn":
        return KNeighborsClassifier(**spec.parameters)
    if spec.family == "xgboost":
        from .xgboost import EncodedXGBoost
        return EncodedXGBoost(spec.parameters, seed)
    return LogisticRegression(C=spec.C, solver="lbfgs", fit_intercept=True,
                              max_iter=spec.max_iter, tol=1e-4, random_state=seed)


def make_pipeline_for_model(spec, seed, preprocessing=None):
    transformer = StandardScaler() if preprocessing is None else ColumnPreparation(preprocessing)
    return make_pipeline(transformer, make_estimator(spec, seed))


def _fit(model, features, labels):
    if not features.index.is_unique or not features.index.equals(labels.index):
        raise ValueError("Fit features and labels must have identical, unique IDs in order")
    with warnings.catch_warnings():
        warnings.simplefilter("error", ConvergenceWarning)
        # Raising inside fit would interrupt the assignment of the final weights.
        # L-BFGS status 1 alone can also mean the function evaluation limit.
        warnings.filterwarnings("always", category=ConvergenceWarning,
                                message=r"(?s)lbfgs failed to converge.*?ITERATIONS REACHED LIMIT")
        warnings.filterwarnings("always", category=ConvergenceWarning,
                                message=r"Liblinear failed to converge, increase the number of iterations")
        try:
            model.fit(features, labels)
        except ConvergenceWarning as exc:
            estimator = model.steps[-1][1] if hasattr(model, "steps") else model
            raise ValueError(f"{estimator.__class__.__name__} did not converge: {exc}") from exc
    return model


def fit_model(spec, seed, features, labels, preprocessing=None):
    return _fit(make_pipeline_for_model(spec, seed, preprocessing), features, labels)


def fit_preparation(raw_fit, preprocessing=None):
    if preprocessing is not None:
        transformer = ColumnPreparation(preprocessing)
        prepared = transformer.fit_transform(raw_fit)
        return transformer, prepared, transformer.origins_
    scaler = StandardScaler().set_output(transform="pandas")
    prepared = scaler.fit_transform(raw_fit)
    # Scaling has a one-to-one lineage in this finite numeric development adapter.
    return scaler, prepared, dict(zip(prepared.columns, raw_fit.columns))


def local_preparation(scaler, columns):
    if isinstance(scaler, ColumnPreparation):
        return scaler.select(columns)
    # Dense finite input gives one common n_samples_seen_ and independent column moments.
    indices = pd.Index(scaler.feature_names_in_).get_indexer(columns)
    if (indices < 0).any():
        raise ValueError("Unknown local column in fitted numeric scaler")
    local = copy(scaler)
    for name in ("feature_names_in_", "mean_", "scale_", "var_"):
        setattr(local, name, getattr(scaler, name)[indices].copy())
    local.n_features_in_ = len(indices)
    return local


def fit_local_model(spec, seed, features, labels, local_scaler):
    estimator = _fit(make_estimator(spec, seed), features, labels)
    return make_pipeline(local_scaler, estimator)


def predict_scores(model, features, classes):
    classifier = model.steps[-1][1] if hasattr(model, "steps") else model
    if set(classifier.classes_) != set(classes):
        raise ValueError("Model classes differ from dataset classes")
    probabilities = pd.DataFrame(
        model.predict_proba(features), index=features.index, columns=classifier.classes_,
    )
    return probabilities.loc[:, list(classes)]


def save_model(model, classes, path):
    joblib.dump({"version": 1, "classes": list(classes), "pipeline": model}, path, compress=3)


def load_model(path):
    bundle = joblib.load(path)
    if bundle["version"] != 1:
        raise ValueError("Unsupported scikit-learn model bundle")
    return bundle["pipeline"], bundle["classes"]
