import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from project_v.config import load_profile
from project_v.planning import read_manifest, write_manifest
from project_v.runner import execute
from project_v.trainers.sklearn import load_model
from project_v.views import party_blocks


DATA = Path(__file__).resolve().parents[1] / "examples" / "development"


class VerticalRun(unittest.TestCase):
    def test_paired_run_and_replay(self):
        profile = load_profile(DATA / "plaintext.toml")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            manifest = out / "manifest.json"
            write_manifest(manifest, profile)
            runs, identity = read_manifest(manifest)
            attempts = {run.trainer.arm: execute(key, run, identity, DATA, out)
                        for key, run in runs.items()}
            self.assertEqual(set(attempts), {"central", "vertical_plaintext"})
            def predictions(arm):
                return pd.read_csv(attempts[arm] / "predictions.csv", index_col="sample_id", dtype={"sample_id": str})
            central = predictions("central")
            vertical = predictions("vertical_plaintext")
            pd.testing.assert_index_equal(central.index, vertical.index)
            pd.testing.assert_series_equal(central.predicted_label, vertical.predicted_label)
            cols = ["score_" + c for c in profile.dataset.classes]
            np.testing.assert_allclose(central[cols], vertical[cols], atol=1e-8, rtol=0)
            model, classes = load_model(attempts["vertical_plaintext"] / "model.joblib")
            raw = pd.read_csv(DATA / "synthetic.csv", index_col="sample_id", dtype={"sample_id": str})
            blocks = party_blocks(raw.loc[vertical.index, list(profile.dataset.features)], model.mapping)
            blocks[1] = blocks[1].iloc[::-1]
            scores = model.predict_blocks(blocks)
            self.assertEqual(list(scores.columns), classes)
            pd.testing.assert_index_equal(scores.index, vertical.index)
            np.testing.assert_allclose(scores, vertical[cols], atol=1e-12, rtol=0)
            with self.assertRaises(ValueError):
                model.predict_blocks({**blocks, 1: blocks[1].iloc[1:]})
