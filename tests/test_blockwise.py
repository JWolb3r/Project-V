import tempfile
import tomllib
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd
from sklearn.exceptions import ConvergenceWarning

from project_v.artifacts import read_json
from project_v.config import parse_profile
from project_v.planning import read_manifest, write_manifest
from project_v.registry import BLOCKWISE_FAMILIES
from project_v.runner import execute
from project_v.trainers.blockwise import fit_mlp
from project_v.trainers.sklearn import load_model
from project_v.views import raw_party_blocks


DATA = Path(__file__).resolve().parents[1] / "examples" / "development"


class BlockwiseTraining(unittest.TestCase):
    def test_iteration_limit_keeps_predictions_and_metrics(self):
        raw = tomllib.loads((DATA / "comparison.toml").read_text(encoding="utf-8"))
        raw["partition"]["partition_units"] = ["encoded_column"]
        raw["trainer"] = {"family": "neural_network", "parameters": {"max_iter": 1},
                          "arms": ["central", "label_holder_local", "vertical_plaintext"]}
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            manifest = output / "manifest.json"
            write_manifest(manifest, parse_profile(raw))
            runs, identity = read_manifest(manifest)
            for key, run in runs.items():
                with self.subTest(arm=run.trainer.arm):
                    with self.assertWarns(ConvergenceWarning):
                        attempt = execute(key, run, identity, DATA, output)
                    predictions = pd.read_csv(attempt / "predictions.csv")
                    metrics = read_json(attempt / "metrics.json")
                    self.assertEqual(len(predictions), metrics["n_test"])
                    self.assertTrue(np.isfinite(metrics["macro_f1"]))
                    self.assertEqual(execute(key, run, identity, DATA, output, resume=True), attempt)

    def test_mlp_gradient_through_shared_layers_and_party_blocks(self):
        rng = np.random.default_rng(42)
        blocks = (rng.normal(size=(12, 2)), rng.normal(size=(12, 1)))
        ids = (np.array([0, 2]), np.array([1]))
        params = {"hidden_width": [5, 4, 3, 2, 2], "alpha": 0.01, "max_iter": 200}

        def check_gradient(objective, initial, *args):
            point = rng.uniform(0.05, 0.3, size=initial.size)
            _, gradient = objective(point)
            step = 1e-6
            for direction in np.eye(point.size):
                plus, _ = objective(point + step * direction)
                minus, _ = objective(point - step * direction)
                self.assertAlmostEqual((plus - minus) / (2 * step), gradient @ direction, places=6)
            return point

        with patch("project_v.trainers.blockwise.optimize", side_effect=check_gradient):
            for classes in (2, 3):
                fit_mlp(blocks, np.arange(12) % classes, classes, params, 42, ids)

    def test_common_models_replay_aligned_block_inference(self):
        with (DATA / "comparison.toml").open("rb") as stream:
            raw = tomllib.load(stream)
        raw["partition"]["partition_units"] = ["encoded_column"]
        raw["partition"]["label_holder"] = 1
        features = pd.read_csv(DATA / "synthetic.csv", dtype={"sample_id": str}).set_index("sample_id")
        columns = ["score_" + label for label in raw["dataset"]["classes"]]

        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory)
            manifest = output / "manifest.json"
            for family in BLOCKWISE_FAMILIES:
                with self.subTest(family=family):
                    settings = {
                        "random_forest": {"n_estimators": 7, "max_depth": 4},
                        "neural_network": {"max_iter": 500},
                    }.get(family, {})
                    raw["trainer"] = {"family": family, "arms": ["central", "vertical_plaintext"],
                                      "parameters": settings}
                    write_manifest(manifest, parse_profile(raw))
                    runs, identity = read_manifest(manifest)
                    attempts = {run.trainer.arm: execute(key, run, identity, DATA, output)
                                for key, run in runs.items()}
                    vertical = attempts["vertical_plaintext"]
                    model, _ = load_model(vertical / "model.joblib")
                    if family == "neural_network":
                        central, _ = load_model(attempts["central"] / "model.joblib")
                        self.assertEqual([w.shape[1] for w in central[-1].coefs_], [32, 16, 8, 4, 2, 1])
                        shared = [w.shape[1] for w, _ in model.model.hidden_layers]
                        self.assertEqual([model.model.hidden_bias.size, *shared], [32, 16, 8, 4, 2])
                    ids = read_json(vertical / "split.json")["parts"]["test"]
                    expected = pd.read_csv(vertical / "predictions.csv", dtype={"sample_id": str})
                    self.assertEqual(list(expected.sample_id), ids)
                    blocks = raw_party_blocks(features.loc[ids], model.mapping)
                    blocks[1] = blocks[1].iloc[::-1]
                    replay = model.predict_blocks(blocks)
                    self.assertEqual(list(replay.index), ids)
                    np.testing.assert_allclose(replay, expected[columns], atol=1e-12, rtol=0)
                    if family in {"naive_bayes", "knn"}:
                        reference = pd.read_csv(attempts["central"] / "predictions.csv")
                        np.testing.assert_allclose(replay, reference[columns], atol=1e-10, rtol=0)
