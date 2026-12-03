"""Regression tests for raw-column rules and configuration inheritance."""

import copy
import tomllib
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from project_v.advanced_preprocessing import advanced_enabled
from project_v.config import parse_preprocessing, parse_profile
from project_v.preprocessing import ColumnPreparation
from project_v.preprocessing_settings import column_settings
from project_v.planning import build_manifest, read_manifest
from project_v.artifacts import write_json
from tempfile import TemporaryDirectory


class ColumnSettingsTest(unittest.TestCase):
    def setUp(self):
        self.features = pd.DataFrame({"Amount": [0., 1., 2., 3., 100.],
                                      "Time": [0., 1., 2., 3., 100.],
                                      "V1": [0., 1., 2., 3., 100.],
                                      "contract": ["monthly", "annual", "annual", "annual", None],
                                      "tier": ["low", "high", "low", None, "high"]})

    def test_numeric_overrides_and_fit_only(self):
        settings = parse_preprocessing({"scaling": "none", "outlier_iqr_factor": 1.5,
            "categorical": ["contract", "tier"], "columns": {
                "Amount": {"scaling": "robust", "outlier_method": "none"},
                "Time": {"scaling": "minmax", "outlier_method": "none"},
                "V1": {"outlier_iqr_factor": 3.0}}}, self.features.columns)
        original = copy.deepcopy(settings)
        fitted = ColumnPreparation(settings).fit(self.features)
        self.assertEqual(settings, original)
        self.assertEqual(fitted.transforms_["Amount"][0].steps[-1][0], "robustscaler")
        self.assertEqual(fitted.transforms_["Time"][0].steps[-1][0], "minmaxscaler")
        self.assertNotIn("iqrclipper", fitted.transforms_["Amount"][0].named_steps)
        clipper = fitted.transforms_["V1"][0].named_steps["iqrclipper"]
        self.assertEqual(clipper.upper_[0], 9.)
        evaluation = self.features.iloc[:1].copy()
        evaluation.loc[:, "V1"] = 10000.
        self.assertEqual(fitted.transform(evaluation)["V1"].iloc[0], 9.)
        self.assertEqual(clipper.upper_[0], 9.)
        self.assertEqual(fitted.transform(evaluation).index.tolist(), evaluation.index.tolist())

    def test_mixed_encoding_and_local_projection(self):
        settings = parse_preprocessing({"categorical": ["contract", "tier"],
            "onehot_min_frequency": 2, "columns": {"tier": {"encoding": "ordinal",
            "category_order": ["low", "high"], "categorical_imputation": "constant",
            "categorical_fill": "low"}}}, self.features.columns)
        fitted = ColumnPreparation(settings).fit(self.features)
        self.assertIn("tier", fitted.origins_)
        self.assertEqual(fitted.transform(self.features)["tier"].tolist(), [0., 1., 0., 0., 1.])
        local = fitted.select(["tier"])
        pd.testing.assert_frame_equal(local.transform(self.features[["tier"]]),
                                      fitted.transform(self.features)[["tier"]])
        self.assertTrue(any(name.startswith("contract=") for name in fitted.origins_))

    def test_invalid_options(self):
        base = {"categorical": ["contract", "tier"]}
        for overrides in ({"missing": {"scaling": "none"}},
                          {"tier": "ordinal"},
                          {"contract": {"scaling": "none"}},
                          {"Amount": {"encoding": "onehot"}},
                          {"Amount": {"outlier_method": "none", "outlier_iqr_factor": 2}},
                          {"tier": {"encoding": "ordinal"}},
                          {"tier": {"category_order": ["low", "high"]}},
                          {"tier": {"onehot_min_frequency": 1}}):
            with self.subTest(overrides=overrides), self.assertRaises(ValueError):
                parse_preprocessing({**base, "columns": overrides}, self.features.columns)

    def test_global_ordinal_malformed_override(self):
        with self.assertRaises(ValueError):
            parse_preprocessing({"categorical": ["tier"], "encoding": "ordinal",
                                 "onehot_min_frequency": 2, "columns": {"tier": "onehot"}},
                                self.features.columns)

    def test_activation_and_default_factor(self):
        settings = parse_preprocessing({"outlier_method": "none", "columns": {
            "Amount": {"outlier_method": "iqr"}}}, self.features.columns)
        self.assertTrue(advanced_enabled(settings))
        self.assertEqual(column_settings(settings, "Amount")["outlier_iqr_factor"], 1.5)
        self.assertNotIn("outlier_iqr_factor", column_settings(settings, "Time"))
        self.assertFalse(advanced_enabled(parse_preprocessing({"columns": {
            "Time": {"scaling": "none"}}}, self.features.columns)))

    def test_manifest_roundtrip_and_identity(self):
        path = Path(__file__).resolve().parents[1] / "examples/development/profile.toml"
        with path.open("rb") as stream:
            raw = tomllib.load(stream)
        raw["dataset"]["preprocessing"] = {"columns": {"signal": {"scaling": "robust"}}}
        manifest = build_manifest(parse_profile(raw))
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "manifest.json"
            write_json(path, manifest)
            runs, _ = read_manifest(path)
            run, = runs.values()
            self.assertEqual(run.dataset.preprocessing["columns"]["signal"]["scaling"], "robust")
        raw["dataset"]["preprocessing"]["columns"]["signal"]["scaling"] = "minmax"
        other = build_manifest(parse_profile(raw))
        self.assertNotEqual(set(manifest["runs"]), set(other["runs"]))


if __name__ == "__main__":
    unittest.main()
