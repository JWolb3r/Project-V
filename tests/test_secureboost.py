import tempfile
import tomllib
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd

from project_v.artifacts import read_json, write_json
from project_v.config import parse_profile
from project_v.planning import read_manifest, write_manifest
from project_v.runner import execute
from project_v.trainers.sklearn import load_model


DATA = Path(__file__).resolve().parents[1] / "examples" / "development"


class SecureBoostContract(unittest.TestCase):
    def test_run_and_reload_use_aligned_blocks_and_guest_only_fit_labels(self):
        with (DATA / "comparison.toml").open("rb") as stream:
            raw = tomllib.load(stream)
        raw["trainer"] = {"family": "xgboost", "arm": "secureboost",
                          "parameters": {"n_estimators": 3, "max_depth": 2}}
        raw["partition"]["partition_units"] = ["encoded_column"]
        raw["partition"]["label_holder"] = 1

        def worker(directory, operation, parameters):
            guest = pd.read_csv(directory / "guest.csv")
            host = pd.read_csv(directory / "host.csv")
            self.assertEqual(guest.row_id.tolist(), host.row_id.tolist())
            self.assertEqual(list(host.columns), ["row_id", "x0"])
            self.assertEqual(list(guest.columns), ["row_id", "x0"] +
                             (["target"] if operation == "fit" else []))
            if operation == "fit":
                self.assertEqual(parameters["n_estimators"], 3)
                self.assertEqual(set(guest.target), {0, 1})
                for role in ("guest", "host"):
                    write_json(directory / f"{role}-model.json", {"role": role})
            else:
                for role in ("guest", "host"):
                    self.assertEqual(read_json(directory / f"{role}-model.json"), {"role": role})
                pd.DataFrame({"row_id": guest.row_id[::-1], "predict_score": 0.75}).to_csv(
                    directory / "scores.csv", index=False)

        backend = "project_v.trainers.secureboost"
        with tempfile.TemporaryDirectory() as directory, \
                patch(f"{backend}.require_runtime", return_value="test-double"), \
                patch(f"{backend}.run_worker", side_effect=worker) as calls:
            root = Path(directory)
            manifest = root / "manifest.json"
            write_manifest(manifest, parse_profile(raw))
            runs, identity = read_manifest(manifest)
            key, = runs
            attempt = execute(key, runs[key], identity, DATA, root)
            model, classes = load_model(attempt / "model.joblib")
            features = pd.read_csv(DATA / "synthetic.csv", dtype={"sample_id": str}).set_index("sample_id")
            test_ids = read_json(attempt / "split.json")["parts"]["test"]
            scores = model.predict_raw(features.loc[test_ids, ["signal", "noise"]])
            self.assertEqual(list(scores.index), test_ids)
            self.assertEqual(scores[classes[1]].tolist(), [0.75] * len(test_ids))
            self.assertEqual([call.args[1] for call in calls.call_args_list], ["fit", "predict", "predict"])
            self.assertEqual(execute(key, runs[key], identity, DATA, root, resume=True), attempt)
