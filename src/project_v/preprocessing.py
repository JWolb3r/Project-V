"""Fit independent raw-column transforms and retain each output column's origin."""

from copy import copy

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder, OrdinalEncoder, RobustScaler, StandardScaler


from .advanced_preprocessing import IQRClipper
from .preprocessing_settings import column_settings


SCALERS = {"standard": StandardScaler, "minmax": MinMaxScaler, "robust": RobustScaler}


class ColumnPreparation(TransformerMixin, BaseEstimator):
    def __init__(self, settings):
        self.settings = settings

    def fit(self, frame, y=None):
        self.feature_names_in_ = frame.columns.to_numpy()
        self.transforms_ = {}
        self.origins_ = {}
        for column in frame:
            categorical = column in self.settings["categorical"]
            values = self.column_values(frame, column, categorical)
            pipeline = self.column_pipeline(column, categorical, frame[column].isna().all())
            pipeline.fit(values)
            if categorical and column_settings(self.settings, column)["encoding"] == "onehot":
                encoder = pipeline.steps[-1][1]
                names = [f"{column}={name[len(column) + 1:]}"
                         for name in encoder.get_feature_names_out([column])]
            else:
                names = [column]
            if len(names) != len(set(names)) or set(names).intersection(self.origins_):
                raise ValueError("Preprocessing produced a duplicate feature name")
            self.origins_.update(dict.fromkeys(names, column))
            self.transforms_[column] = (pipeline, categorical, names)
        return self

    def column_pipeline(self, column, categorical, all_missing):
        settings = column_settings(self.settings, column)
        if not categorical:
            strategy = "constant" if all_missing else settings["numeric_imputation"]
            imputation = SimpleImputer(strategy=strategy, fill_value=settings["numeric_fill"])
            scaler = SCALERS.get(settings["scaling"])
            steps = [imputation]
            if "outlier_iqr_factor" in settings:
                steps.append(IQRClipper(settings["outlier_iqr_factor"]))
            if scaler:
                steps.append(scaler())
            return make_pipeline(*steps)
        strategy = "constant" if all_missing else settings["categorical_imputation"]
        imputation = SimpleImputer(strategy=strategy, fill_value=settings["categorical_fill"])
        if settings["encoding"] == "onehot":
            minimum = settings.get("onehot_min_frequency")
            encoder = OneHotEncoder(handle_unknown="infrequent_if_exist" if minimum else "ignore",
                                    min_frequency=minimum, sparse_output=False)
        else:
            order = settings["category_order"]
            encoder = OrdinalEncoder(categories=[order], handle_unknown="use_encoded_value",
                                     unknown_value=-1)
        return make_pipeline(imputation, encoder)

    def column_values(self, frame, column, categorical):
        values = frame[column]
        if categorical:
            values = values.astype(object).where(values.notna(), np.nan)
            return values.to_numpy().reshape(-1, 1)
        return values.to_numpy(dtype=float, na_value=np.nan).reshape(-1, 1)

    def transform(self, frame):
        pieces = []
        for column, (pipeline, categorical, names) in self.transforms_.items():
            values = pipeline.transform(self.column_values(frame, column, categorical))
            pieces.append(pd.DataFrame(values, index=frame.index, columns=names))
        return pd.concat(pieces, axis=1).loc[:, list(self.origins_)]

    def select(self, columns):
        """Project a fitted transform to selected outputs, keeping only required raw inputs."""
        local = copy(self)
        local.origins_ = {column: self.origins_[column] for column in columns}
        sources = list(dict.fromkeys(local.origins_.values()))
        local.feature_names_in_ = np.asarray(sources, dtype=object)
        local.transforms_ = {column: self.transforms_[column] for column in sources}
        return local
