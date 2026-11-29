import tempfile
import unittest
from pathlib import Path

import pandas as pd

from project_v.artifacts import file_hash, read_json, write_json
from project_v.config import load_profile
from project_v.planning import read_manifest, write_manifest
from project_v.report import pilot_report
from project_v.runner import execute


DATA = Path(__file__).resolve().parents[1] / "examples" / "development"


class PilotReport(unittest.TestCase):
    def test_signed_difference_retries_and_missing_pair(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = root / "m.json"
            write_manifest(manifest, load_profile(DATA / "vertical-search.toml"))
            runs, identity = read_manifest(manifest)
            paths = {}
            for key, spec in runs.items():
                paths[spec.trainer.arm] = execute(key, spec, identity, DATA, root, resume=True)
            central = next(k for k in runs if runs[k].trainer.arm == "central")
            execute(central, runs[central], identity, DATA, root)
            out = root / "report"

            def compare():
                pilot_report(runs, identity, manifest, [root], out)
                report = read_json(out / "pilot_report.json")
                self.assertEqual(len(report["pairs"]), 3)
                for run in report["runs"].values():
                    expected = 0
                    if run["arm"] != "vertical_transfer":
                        candidates = read_json(paths[run["arm"]] / "candidates.json")["candidates"]
                        expected = sum(len(row["folds"]) for row in candidates)
                    self.assertEqual(run["selection"]["search_fits"], expected)
                return next(p for p in report["pairs"] if p["reference"] == "vertical_transfer")

            def set_predictions(arm, flip=False):
                directory = paths[arm]
                path = directory / "predictions.csv"
                frame = pd.read_csv(path, dtype=str)
                labels = frame.true_label
                if flip:
                    labels = labels.map({"positive": "negative", "negative": "positive"})
                frame["predicted_label"] = labels
                for label in ("negative", "positive"):
                    frame["score_" + label] = (labels == label).astype(float)
                frame.iloc[::-1 if flip else 1].to_csv(path, index=False)
                marker = directory / "complete.json"
                record = read_json(marker)
                record["sha256"]["predictions.csv"] = file_hash(path)
                write_json(marker, record)

            set_predictions("vertical_transfer")
            set_predictions("vertical_hpo")
            self.assertEqual(compare()["macro_f1"], 0.0)
            set_predictions("vertical_hpo", flip=True)
            self.assertEqual(compare()["macro_f1"], -1.0)
            (paths["vertical_transfer"] / "complete.json").unlink()
            missing = compare()
            self.assertIn("missing", missing["reason"])
            self.assertNotIn("macro_f1", missing)
