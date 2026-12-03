"""Exercise the new options through Project V's real central adapter and profile."""

import copy
import tomllib
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from project_v.config import parse_preprocessing, parse_profile
from project_v.specs import TrainerSpec
from project_v.trainers.sklearn import fit_model, predict_scores, fit_preparation


class AdvancedIntegrationTest(unittest.TestCase):
    def test_adapter_with_all_stages(self):
        rng = np.random.default_rng(42)
        labels = pd.Series(["no"] * 30 + ["yes"] * 10)
        features = pd.DataFrame({"signal": rng.normal(size=40) + 4 * (labels == "yes"),
                                 "noise": rng.normal(size=40),
                                 "contract": ["monthly", "annual"] * 20})
        features.loc[0, "noise"] = np.nan
        settings = parse_preprocessing(
            {"categorical": ["contract"], "outlier_iqr_factor": 1.5,
             "feature_selection_k": 3, "pca_components": 2, "class_imbalance": "random_over"},
            features.columns)
        model = fit_model(TrainerSpec("logistic", "central", 1.0, 500), 42,
                          features, labels, settings)
        prep = model.steps[0][1]
        self.assertIn("iqrclipper", prep.transforms_["noise"][0].named_steps)
        self.assertNotIn("iqrclipper", prep.transforms_["contract"][0].named_steps)
        self.assertEqual(model.steps[-1][1].class_counts_after_, {"no": 30, "yes": 30})
        test = features.iloc[:3].copy()
        test.loc[0, "contract"] = "unseen"
        test.loc[1, "noise"] = 1000000
        scores = predict_scores(model, test, ("no", "yes"))
        self.assertEqual(scores.index.tolist(), test.index.tolist())
        np.testing.assert_allclose(scores.sum(axis=1), 1)
        with self.assertRaisesRegex(ValueError, "central"):
            fit_preparation(features, settings)

    def test_profile_validation(self):
        path = Path(__file__).resolve().parents[1] / "examples/development/profile.toml"
        with path.open("rb") as stream:
            raw = tomllib.load(stream)
        raw["dataset"]["preprocessing"] = {"feature_selection_k": 1, "pca_components": 1,
                                             "class_imbalance": "random_under"}
        profile = parse_profile(copy.deepcopy(raw))
        self.assertEqual(profile.dataset.preprocessing["feature_selection_k"], 1)
        local = copy.deepcopy(raw)
        local["trainer"].pop("arm", None)
        local["trainer"]["arms"] = ["central", "vertical_plaintext"]
        local["partition"] = {"parties": 2, "label_holder": 0}
        with self.assertRaisesRegex(ValueError, "central training"):
            parse_profile(local)
        invalid = copy.deepcopy(raw)
        invalid["dataset"]["preprocessing"]["pca_components"] = 0
        with self.assertRaisesRegex(ValueError, "pca_components"):
            parse_profile(invalid)
