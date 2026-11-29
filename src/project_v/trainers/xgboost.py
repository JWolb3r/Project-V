"""A tree-booster adapter that preserves the dataset's class labels."""

import numpy as np
from sklearn.base import BaseEstimator, ClassifierMixin
from sklearn.preprocessing import LabelEncoder


class EncodedXGBoost(ClassifierMixin, BaseEstimator):
    def __init__(self, parameters, seed):
        self.parameters = parameters
        self.seed = seed

    def fit(self, features, labels):
        try:
            from xgboost import XGBClassifier
        except ImportError as exc:
            raise ImportError("XGBoost requires the optional project-v[xgboost] dependency") from exc
        labels_encoder = LabelEncoder().fit(labels)
        self.classes_ = labels_encoder.classes_
        self.estimator_ = XGBClassifier(**self.parameters, booster="gbtree", tree_method="hist",
                                       n_jobs=1, random_state=self.seed)
        self.estimator_.fit(features, labels_encoder.transform(labels))
        return self

    def predict_proba(self, features):
        probabilities = np.asarray(self.estimator_.predict_proba(features), dtype=np.float64)
        # XGBoost returns float32; normalize in float64 before evaluation and CSV export.
        return probabilities / probabilities.sum(axis=1, keepdims=True)
