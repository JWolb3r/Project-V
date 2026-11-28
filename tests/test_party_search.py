import tempfile
import unittest
from pathlib import Path
from statistics import mean
from unittest.mock import patch

import numpy as np
import pandas as pd

from project_v.artifacts import digest, file_hash, read_json
from project_v.config import load_profile
from project_v.datasets import load_dataset
from project_v.planning import read_manifest, write_manifest
from project_v.runner import execute
from project_v.trainers import sklearn as adapter
from project_v.views import labels_for


DATA = Path(__file__).resolve().parents[1] / "examples" / "development"


class PartySearch(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.output = Path(tmp.name)
        manifest = self.output / "manifest.json"
        write_manifest(manifest, load_profile(DATA / "party-search.toml"))
        runs, self.identity = read_manifest(manifest)
        (self.run_id, self.spec), = runs.items()

    def execute_run(self):
        return execute(self.run_id, self.spec, self.identity, DATA, self.output)

    def test_shared_winner_fit_scope_and_selection_replay(self):
        with patch.object(adapter, "fit_local_model", wraps=adapter.fit_local_model) as fits, \
             patch("project_v.runner.labels_for", wraps=labels_for) as accessed_labels:
            attempt = self.execute_run()
        parts = read_json(attempt / "split.json")["parts"]
        self.assertEqual([call.args[1] for call in accessed_labels.call_args_list], [parts["selection"]])
        rows = read_json(attempt / "candidates.json")["candidates"]
        owners = read_json(attempt / "partition.json")["owners"]
        expected = [(party, row["C"], fold["fit"])
                    for row in rows for fold in parts["folds"] for party in range(2)]
        for row in rows:
            for fold in row["folds"]:
                self.assertEqual([p["party"] for p in fold["parties"]], [0, 1])
                self.assertEqual(fold["macro_f1"], mean(p["macro_f1"] for p in fold["parties"]))
            self.assertEqual(row["mean_macro_f1"], mean(f["macro_f1"] for f in row["folds"]))
        best = max(rows, key=lambda row: row["mean_macro_f1"])
        winner = read_json(attempt / "winner.json")
        self.assertEqual(winner["candidate_index"], best["index"])
        expected.extend((party, best["C"], parts["fit"]) for party in range(2))
        observed = []
        for call in fits.call_args_list:
            trainer, _, features, labels, _ = call.args
            self.assertEqual(features.index.tolist(), labels.index.tolist())
            self.assertEqual(set(features.columns), {c for c in owners if owners[c] == trainer.party})
            observed.append((trainer.party, trainer.C, features.index.tolist()))
        self.assertEqual(observed, expected)

        data = load_dataset(self.spec.dataset, DATA)
        checksums = read_json(attempt / "complete.json")["sha256"]
        for party in range(2):
            folder = attempt / "parties" / str(party)
            for name in ("fit.json", "scores.csv", "model.joblib"):
                self.assertEqual(checksums[f"parties/{party}/{name}"], file_hash(folder / name))
            record = read_json(folder / "fit.json")
            self.assertEqual(record["label_access"], "holder" if party == 0 else "released_fit_labels")
            model, classes = adapter.load_model(folder / "model.joblib")
            features = record["spec"]["features"]
            self.assertEqual(model.feature_names_in_.tolist(), features)
            self.assertEqual(model.steps[-1][1].C, best["C"])
            replay = adapter.predict_scores(model, data.X.loc[parts["selection"], features], classes)
            saved = pd.read_csv(folder / "scores.csv", dtype={"sample_id": str})
            self.assertEqual(saved.sample_id.tolist(), parts["selection"])
            self.assertEqual(saved.model_id.unique().tolist(), [record["fit_id"]])
            self.assertEqual(saved.party.unique().tolist(), [party])
            score_columns = ["score_" + c for c in self.spec.dataset.classes]
            self.assertEqual(saved.columns.tolist(), ["sample_id", "party", "model_id", *score_columns])
            np.testing.assert_allclose(saved[score_columns], replay, rtol=0, atol=1e-12)

        self.assertEqual(checksums["fusion.json"], file_hash(attempt / "fusion.json"))
        fusion = read_json(attempt / "fusion.json")
        self.assertEqual(fusion["selection_ids_sha256"], digest(parts["selection"]))
        self.assertEqual(fusion["run_id"], self.run_id)
        for rule in ("best_party", "equal_weights", "learned_weights"):
            state = fusion["rules"][rule]
            self.assertEqual(state["classes"], list(self.spec.dataset.classes))
            self.assertEqual(len(state["members"]), 1 if rule == "best_party" else 2)
            for member in state["members"]:
                fit = read_json(attempt / "parties" / str(member["party"]) / "fit.json")
                self.assertEqual(member["model_id"], fit["fit_id"])

    def test_failure_of_one_party_excludes_candidate(self):
        original = adapter.fit_local_model

        def fail_first_candidate(spec, *args):
            if spec.party == 1 and spec.C == self.spec.trainer.C[0]:
                raise ValueError("party fit failed")
            return original(spec, *args)

        with patch.object(adapter, "fit_local_model", side_effect=fail_first_candidate):
            attempt = self.execute_run()
        first = read_json(attempt / "candidates.json")["candidates"][0]
        self.assertIsNone(first["mean_macro_f1"])
        for fold in first["folds"]:
            self.assertEqual([p["status"] for p in fold["parties"]], ["ok", "failed"])
        self.assertNotEqual(read_json(attempt / "winner.json")["candidate_index"], 0)
