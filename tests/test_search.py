import tempfile
import tomllib
import unittest
from dataclasses import replace
from pathlib import Path
from statistics import mean
from unittest.mock import patch

import numpy as np

from project_v.artifacts import digest, file_hash, read_json
from project_v.config import load_profile, parse_profile
from project_v.datasets import load_dataset
from project_v.evaluation import evaluate
from project_v.planning import expand, read_manifest, write_manifest
from project_v.runner import execute
from project_v.search import select_candidate
from project_v.trainers import sklearn as adapter


DATA = Path(__file__).resolve().parents[1] / "examples" / "development"
PROFILE = DATA / "search.toml"


class ReferenceSearch(unittest.TestCase):
    def test_profile_requires_ordered_distinct_positive_candidates(self):
        raw = tomllib.loads(PROFILE.read_text(encoding="utf-8"))
        for values in ([], [1, 1.0], [True], [0], [float("inf")], ["1"]):
            with self.subTest(values=values), self.assertRaises(ValueError):
                parse_profile({**raw, "trainer": {**raw["trainer"], "C": values}})
        raw["trainer"]["arms"].append("party_local")
        runs = expand(parse_profile(raw))
        self.assertCountEqual([run.trainer.arm for run in runs],
                              ["central", "label_holder_local", "party_local",
                               "label_holder_local", "party_local"])

    def test_ordering_uses_full_precision_then_profile_order(self):
        first = {"mean_macro_f1": 0.50001}
        second = {"mean_macro_f1": 0.50002}
        self.assertIs(select_candidate([first, second]), second)
        self.assertIs(select_candidate([first, first.copy()]), first)
        self.assertIsNone(select_candidate([{"mean_macro_f1": None}]))

    def test_reference_runs_use_only_fold_rows_and_replay_winner(self):
        profile = load_profile(PROFILE)
        data = load_dataset(profile.dataset, DATA)
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder)
            path = output / "manifest.json"
            write_manifest(path, profile)
            runs, identity = read_manifest(path)
            self.assertEqual(len(runs), 3)
            split_digest = None
            for run_id, run in runs.items():
                local = run.trainer.arm == "label_holder_local"
                fit_name = "fit_local_model" if local else "fit_model"
                with patch.object(adapter, fit_name, wraps=getattr(adapter, fit_name)) as fits, \
                     patch.object(adapter, "fit_preparation", wraps=adapter.fit_preparation) as preparations:
                    attempt = execute(run_id, run, identity, DATA, output)
                split = read_json(attempt / "split.json")
                split_digest = split_digest or split["ids_sha256"]
                self.assertEqual(split_digest, split["ids_sha256"])
                parts = split["parts"]
                rows = read_json(attempt / "candidates.json")["candidates"]
                self.assertEqual([row["C"] for row in rows], list(run.trainer.C))
                observed_ids = [list(call.args[2].index) for call in fits.call_args_list]
                expected = [fold["fit"] for _ in rows for fold in parts["folds"]]
                expected_new = [fold["fit"] for row in rows
                                for result, fold in zip(row["folds"], parts["folds"], strict=True)
                                if not result.get("reused", False)]
                reused = local and read_json(attempt / "fit.json")["reused"]
                self.assertEqual(observed_ids, expected_new if reused else expected_new + [parts["fit"]])
                if local:
                    self.assertEqual([list(c.args[0].index) for c in preparations.call_args_list],
                                     expected + [parts["fit"]])
                columns = read_json(attempt / "fit.json")["spec"]["features"] if local else list(data.X)
                for row in rows:
                    spec = replace(run.trainer, C=row["C"])
                    self.assertEqual(len(row["folds"]), len(parts["folds"]))
                    for result, fold in zip(row["folds"], parts["folds"]):
                        train, valid = fold["fit"], fold["validation"]
                        self.assertEqual(result["features"], columns)
                        self.assertEqual(result["fit_ids_sha256"], digest(train))
                        self.assertEqual(result["validation_ids_sha256"], digest(valid))
                        direct = adapter.fit_model(spec, split["identity"]["seeds"]["model"],
                                                   data.X.loc[train, columns], data.y.loc[train])
                        scores = adapter.predict_scores(direct, data.X.loc[valid, columns], run.dataset.classes)
                        metrics, _ = evaluate(scores, data.y.loc[valid], run.dataset.classes)
                        self.assertEqual(result["macro_f1"], metrics["macro_f1"])
                    self.assertEqual(row["mean_macro_f1"], mean(f["macro_f1"] for f in row["folds"]))
                winner = read_json(attempt / "winner.json")
                best = max(rows, key=lambda row: row["mean_macro_f1"])
                self.assertEqual(winner["candidate_index"], best["index"])
                model, _ = adapter.load_model(attempt / "model.joblib")
                self.assertEqual(model.steps[-1][1].C, best["C"])
                np.testing.assert_allclose(model.steps[0][1].mean_, data.X.loc[parts["fit"], columns].mean())
                checksums = read_json(attempt / "complete.json")["sha256"]
                for name in ("candidates.json", "winner.json"):
                    self.assertEqual(checksums[name], file_hash(attempt / name))

    def test_model_failure_excludes_candidate_and_no_valid_fit_has_no_winner(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder)
            path = output / "manifest.json"
            write_manifest(path, load_profile(PROFILE))
            runs, identity = read_manifest(path)
            run_id, run = next((key, r) for key, r in runs.items() if r.trainer.arm == "central")
            original_fit = adapter.fit_model
            with patch.object(adapter, "fit_model") as fits:
                # Fail only the first fold, then let all remaining fits execute normally.
                def fail_first(*args):
                    if fits.call_count == 1:
                        raise ValueError("failed fold")
                    return original_fit(*args)

                fits.side_effect = fail_first
                attempt = execute(run_id, run, identity, DATA, output)
            rows = read_json(attempt / "candidates.json")["candidates"]
            self.assertIsNone(rows[0]["mean_macro_f1"])
            self.assertEqual([f["status"] for f in rows[0]["folds"]], ["failed", "ok", "ok"])
            self.assertIn("failed fold", rows[0]["folds"][0]["error"])
            self.assertGreater(read_json(attempt / "winner.json")["candidate_index"], 0)
            with patch.object(adapter, "fit_model", side_effect=ValueError("failed fit")):
                with self.assertRaisesRegex(ValueError, "No candidate"):
                    execute(run_id, run, identity, DATA, output)
            failed, = (p for p in attempt.parent.iterdir() if p != attempt)
            self.assertTrue(all(row["mean_macro_f1"] is None
                                for row in read_json(failed / "candidates.json")["candidates"]))
            for name in ("winner.json", "model.joblib", "predictions.csv", "complete.json"):
                self.assertFalse((failed / name).exists())
