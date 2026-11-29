import copy
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd

from project_v.artifacts import digest, file_hash, read_json, write_json
from project_v.config import load_profile, parse_profile
from project_v.datasets import load_dataset
from project_v.evaluation import evaluate
from project_v.planning import read_manifest
from project_v.splits import derive_seeds, get_or_create_split, make_split, validate_split
from project_v.trainers.sklearn import load_model
from project_v.views import training_rows


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "examples" / "development"
PROFILE = DATA / "profile.toml"


class DevelopmentRun(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.work = Path(self.temp.name)
        self.profile = load_profile(PROFILE)
        self.data = load_dataset(self.profile.dataset, DATA)
        self.seeds = derive_seeds(42)

    def cli(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, "-m", "project_v", *map(str, args)],
            cwd=self.work, text=True, capture_output=True,
        )
        self.assertEqual(result.returncode, 0 if success else 1, result.stderr)
        return result.stdout if success else result.stderr

    def test_plan_train_and_replay_in_fresh_process(self):
        manifest = self.work / "manifest.json"
        second = self.work / "second.json"
        self.cli("plan", "--profile", PROFILE, "--out", manifest)
        self.cli("plan", "--profile", PROFILE, "--out", second)
        self.assertEqual(manifest.read_bytes(), second.read_bytes())
        runs, _ = read_manifest(manifest)
        run_id, = runs
        listing = self.cli("list", "--manifest", manifest, "--family", "logistic", "--repeat", 42)
        self.assertEqual(listing.split()[0], run_id)
        self.assertEqual(self.cli("list", "--manifest", manifest, "--repeat", 123), "")
        args = ("run", "--manifest", manifest, "--run-id", run_id, "--output", self.work)
        first = Path(self.cli(*args, "--data-root", DATA).strip())
        again = Path(self.cli(*args, "--data-root", DATA).strip())
        self.assertNotEqual(first, again)
        self.assertEqual((first / "predictions.csv").read_bytes(), (again / "predictions.csv").read_bytes())
        for name, expected in read_json(first / "complete.json")["sha256"].items():
            self.assertEqual(file_hash(first / name), expected)
        predictions = pd.read_csv(first / "predictions.csv", dtype={"sample_id": str}).set_index("sample_id")
        parts = read_json(first / "split.json")["parts"]
        self.assertEqual(list(predictions.index), parts["test"])
        # The training CLI has exited. Reload the complete pipeline from disk here.
        model, classes = load_model(first / "model.joblib")
        X = self.data.X.loc[parts["test"]]
        replay = pd.DataFrame(model.predict_proba(X), index=X.index, columns=model.classes_)[classes]
        np.testing.assert_allclose(replay, predictions[["score_" + c for c in classes]], rtol=0, atol=1e-12)
        self.assertEqual(list(replay.idxmax(axis=1)), list(predictions["predicted_label"]))
        np.testing.assert_allclose(model.steps[0][1].mean_, self.data.X.loc[parts["fit"]].mean())
        metrics = read_json(first / "metrics.json")
        self.assertEqual(metrics["n_test"], 16)
        truth = self.data.y.loc[parts["test"]]
        self.assertAlmostEqual(metrics["accuracy"], (replay.idxmax(axis=1) == truth).mean())
        self.assertEqual(sum(sum(row) for row in metrics["confusion_matrix"]), 16)

        error = self.cli(*args, "--data-root", self.work, success=False)
        self.assertIn("synthetic.csv", error)
        failures = [p for p in first.parent.iterdir() if not (p / "complete.json").exists()]
        self.assertEqual(len(failures), 1)
        failure = json.loads((failures[0] / "events.jsonl").read_text())
        self.assertEqual((failure["phase"], failure["status"]), ("preparation", "failed"))

    def test_data_contract(self):
        self.assertEqual(self.data.X.index[0], "0001")
        self.assertEqual(list(self.data.X.columns), ["signal", "noise"])
        raw = (DATA / "synthetic.csv").read_bytes()
        path = self.work / "synthetic.csv"
        for old, new, message in (
            (b"0002,", b"0001,", "duplicate"),
            (b"0001,", b",", "Missing"),
            (b"positive", b"unknown", "classes"),
            (b"signal,noise", b"signal,signal", "columns"),
            (b"0001,", b"0001,10,", "fields"),
        ):
            with self.subTest(message=message):
                modified = raw.replace(old, new, 1)
                path.write_bytes(modified)
                spec = replace(self.data.spec, sha256=hashlib.sha256(modified).hexdigest())
                with self.assertRaisesRegex(ValueError, message):
                    load_dataset(spec, self.work)
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            load_dataset(self.data.spec, self.work)

    def test_wisconsin_trailing_header_delimiter(self):
        path = self.work / self.data.spec.filename
        header, rows = (DATA / path.name).read_bytes().split(b"\n", 1)
        raw = header.rstrip(b"\r") + b",\n" + rows
        path.write_bytes(raw)
        spec = replace(self.data.spec, id="breast-cancer-wisconsin",
                       sha256=hashlib.sha256(raw).hexdigest())
        pd.testing.assert_frame_equal(load_dataset(spec, self.work).X, self.data.X)
        with self.assertRaisesRegex(ValueError, "columns"):
            load_dataset(replace(spec, id="synthetic-binary"), self.work)
        extra = raw.replace(b"0001,", b"0001,unexpected,", 1)
        path.write_bytes(extra)
        with self.assertRaisesRegex(ValueError, "fields"):
            load_dataset(replace(spec, sha256=hashlib.sha256(extra).hexdigest()), self.work)

    def test_split_contract_and_reuse(self):
        split = get_or_create_split(self.data, self.profile.split, self.seeds, self.work)
        again = get_or_create_split(self.data, self.profile.split, self.seeds, self.work)
        self.assertEqual(split, again)
        parts = split["parts"]
        self.assertEqual([len(parts[k]) for k in ("fit", "selection", "test")], [48, 16, 16])
        self.assertEqual(set(parts["fit"]) | set(parts["test"]) | set(parts["selection"]), set(self.data.X.index))
        for fold in parts["folds"]:
            self.assertTrue(set(fold["fit"]).isdisjoint(fold["validation"]))
            self.assertEqual(set(fold["fit"]) | set(fold["validation"]), set(parts["fit"]))
        changed = make_split(self.data, self.profile.split, derive_seeds(123))
        self.assertNotEqual(parts["test"], changed["parts"]["test"])
        corrupt = copy.deepcopy(split)
        corrupt["parts"]["folds"][0]["fit"][0] = parts["test"][0]
        corrupt["ids_sha256"] = digest(corrupt["parts"])
        with self.assertRaisesRegex(ValueError, "exactly once"):
            validate_split(corrupt, self.data, self.profile.split, self.seeds)
        path, = (self.work / "splits").glob("*.json")
        split["identity"]["data_sha256"] = "0" * 64
        write_json(path, split)
        with self.assertRaisesRegex(ValueError, "identity"):
            get_or_create_split(self.data, self.profile.split, self.seeds, self.work)

    def test_row_order_and_errors(self):
        ids = ["0003", "0001"]
        features, labels = training_rows(self.data, ids)
        self.assertEqual(list(features.index), ids)
        self.assertEqual(list(labels.index), ids)
        for invalid in (["missing"], ["0001", "0001"]):
            with self.assertRaises(ValueError):
                training_rows(self.data, invalid)

    def test_metric_alignment_class_order_and_ties(self):
        scores = pd.DataFrame([[0.5, 0.5], [0.3, 0.7]], index=["a", "b"], columns=["z", "a"])
        labels = pd.Series(["z", "a"], index=["b", "a"])
        metrics, preds = evaluate(scores, labels, ["z", "a"])
        self.assertEqual(list(preds["predicted_label"]), ["z", "a"])
        self.assertEqual(metrics["confusion_matrix"], [[0, 1], [1, 0]])
        self.assertEqual(metrics["macro_f1"], 0)
        with self.assertRaisesRegex(ValueError, "one-to-one"):
            evaluate(scores, labels.iloc[:1], ["z", "a"])

    def test_profile_and_manifest_rejection(self):
        import tomllib
        raw = tomllib.loads(PROFILE.read_text(encoding="utf-8"))
        raw["trainer"]["unregistered"] = 1
        with self.assertRaisesRegex(ValueError, "unknown"):
            parse_profile(raw)
        manifest = self.work / "manifest.json"
        self.cli("plan", "--profile", PROFILE, "--out", manifest)
        frozen = read_json(manifest)
        next(iter(frozen["runs"].values()))["trainer"]["C"] = 0.5
        write_json(manifest, frozen)
        self.assertIn("digest", self.cli("list", "--manifest", manifest, success=False))
