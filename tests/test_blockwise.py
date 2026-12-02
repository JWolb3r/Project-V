import tempfile
import tomllib
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from project_v.artifacts import read_json
from project_v.config import parse_profile
from project_v.planning import read_manifest, write_manifest
from project_v.registry import BLOCKWISE_FAMILIES
from project_v.runner import execute
from project_v.trainers.sklearn import load_model
from project_v.views import raw_party_blocks


DATA = Path(__file__).resolve().parents[1] / "examples" / "development"


class BlockwiseTraining(unittest.TestCase):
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
                        "neural_network": {"hidden_width": 8, "max_iter": 500},
                    }.get(family, {})
                    raw["trainer"] = {"family": family, "arms": ["central", "vertical_plaintext"],
                                      "parameters": settings}
                    write_manifest(manifest, parse_profile(raw))
                    runs, identity = read_manifest(manifest)
                    attempts = {run.trainer.arm: execute(key, run, identity, DATA, output)
                                for key, run in runs.items()}
                    vertical = attempts["vertical_plaintext"]
                    model, _ = load_model(vertical / "model.joblib")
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
