import warnings

import joblib
import pandas as pd
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def make_logistic_pipeline(spec, seed):
    return make_pipeline(
        StandardScaler(),
        LogisticRegression(C=spec.C, solver="lbfgs", fit_intercept=True,
                           max_iter=spec.max_iter, tol=1e-4, random_state=seed),
    )


def fit_model(spec, seed, features, labels):
    model = make_logistic_pipeline(spec, seed)
    with warnings.catch_warnings():
        warnings.simplefilter("error", ConvergenceWarning)
        try:
            model.fit(features, labels)
        except ConvergenceWarning as exc:
            raise ValueError(f"Logistic regression did not converge: {exc}") from exc
    return model


def predict_scores(model, features, classes):
    if set(model.classes_) != set(classes):
        raise ValueError("Model classes differ from dataset classes")
    probabilities = pd.DataFrame(
        model.predict_proba(features), index=features.index, columns=model.classes_,
    )
    return probabilities.loc[:, list(classes)]


def save_model(model, classes, path):
    joblib.dump({"version": 1, "classes": list(classes), "pipeline": model}, path, compress=3)


def load_model(path):
    bundle = joblib.load(path)
    if bundle["version"] != 1:
        raise ValueError("Unsupported logistic model bundle")
    return bundle["pipeline"], bundle["classes"]
