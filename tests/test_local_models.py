import subprocess
import sys
import tempfile
import tomllib
import unittest
from dataclasses import replace
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from project_v.artifacts import file_hash, read_json
from project_v.config import load_profile, parse_profile
from project_v.datasets import load_dataset
from project_v.partitions import fit_partition
from project_v.planning import expand, read_manifest
from project_v.specs import RandomPartitionSpec
from project_v.trainers.sklearn import fit_model, load_model, predict_scores
from project_v.views import align_party_blocks, party_blocks


DATA = Path(__file__).resolve().parents[1] / "examples" / "development"
PROFILE = DATA / "comparison.toml"


class LocalModels(unittest.TestCase):
    def test_planning_defaults_and_eligibility(self):
        raw = tomllib.loads(PROFILE.read_text(encoding="utf-8"))
        del raw["partition"]["partition_units"]
        raw["partition"]["label_holder"] = 1
        runs = expand(parse_profile(raw))
        self.assertEqual([r.trainer.arm for r in runs], ["central", "party_local", "label_holder_local"])
        self.assertEqual([r.partition.unit for r in runs[1:]], ["encoded_column"] * 2)
        raw["trainer"]["arms"] = ["label_holder_local"]
        local, = expand(parse_profile(raw))
        self.assertEqual(local.trainer.party, 1)
        for field, value in (("label_holder", 2), ("parties", 3), ("partition_units", ["wrong"]),
                             ("information_distribution", "BALANCED")):
            with self.subTest(field=field), self.assertRaises(ValueError):
                parse_profile({**raw, "partition": {**raw["partition"], field: value}})

    def test_assignment_lineage_fit_scope_and_id_binding(self):
        # A fixture emulates fold-local output received from preprocessing.
        fit = pd.DataFrame({"contract": ["month", "year"], "value": [0., 2.]}, index=["b", "a"])
        valid = pd.DataFrame({"contract": ["new", "month"], "value": [101., 0.]}, index=["d", "c"])
        encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=False).set_output(transform="pandas")
        scaler = StandardScaler().set_output(transform="pandas")
        prepared = pd.concat([encoder.fit_transform(fit[["contract"]]), scaler.fit_transform(fit[["value"]])], axis=1)
        evaluation = pd.concat([encoder.transform(valid[["contract"]]), scaler.transform(valid[["value"]])], axis=1)
        columns = ["contract_month", "contract_year", "value"]
        origins = dict(zip(columns, ["contract", "contract", "value"]))
        expected_fit = pd.DataFrame([[1., 0., -1.], [0., 1., 1.]], index=["b", "a"], columns=columns)
        expected_valid = pd.DataFrame([[0., 0., 100.], [1., 0., -1.]], index=["d", "c"], columns=columns)
        spec = RandomPartitionSpec(2, 0, "encoded_column")
        for unit in ("encoded_column", "raw_feature_group"):
            mapping = fit_partition(prepared, origins, replace(spec, unit=unit), 0)
            self.assertEqual(mapping.owners[0] == mapping.owners[1], unit == "raw_feature_group")
            for rows, expected in ((prepared, expected_fit), (evaluation, expected_valid)):
                blocks = party_blocks(rows, mapping)
                shuffled = {0: blocks[0].iloc[::-1], 1: blocks[1]}
                aligned = align_party_blocks(shuffled, mapping, expected.index)
                actual = pd.concat(aligned.values(), axis=1)[columns]
                pd.testing.assert_frame_equal(actual, expected)
                for invalid in (blocks[0].iloc[:1], blocks[0].iloc[[0, 0]],
                                blocks[0].rename(columns={blocks[0].columns[0]: "foreign"})):
                    with self.assertRaises(ValueError):
                        align_party_blocks({0: invalid, 1: blocks[1]}, mapping, rows.index)
            # Swapping values under valid IDs can only be caught with an independent oracle.
            blocks = party_blocks(evaluation, mapping)
            owner = mapping.owners[2]
            blocks[owner] = blocks[owner].copy()
            blocks[owner]["value"] = blocks[owner]["value"].values[::-1]
            actual = pd.concat(align_party_blocks(blocks, mapping, valid.index).values(), axis=1)[columns]
            self.assertFalse(actual.equals(expected_valid))
        with self.assertRaisesRegex(ValueError, "Not enough"):
            fit_partition(prepared, origins, RandomPartitionSpec(3, 0, "raw_feature_group"), 0)
        with self.assertRaisesRegex(ValueError, "origin"):
            fit_partition(prepared, {"value": "value"}, spec, 0)

    def test_normal_cli_reuses_fits_and_replays_local_models(self):
        with tempfile.TemporaryDirectory() as folder:
            work = Path(folder)
            manifest = work / "manifest.json"

            def cli(*args):
                return subprocess.check_output([sys.executable, "-m", "project_v", *map(str, args)],
                                               cwd=work, text=True).strip()

            cli("plan", "--profile", PROFILE, "--out", manifest)
            runs, _ = read_manifest(manifest)
            self.assertEqual(len(runs), 5)
            holder = cli("list", "--manifest", manifest, "--arm", "label_holder_local",
                         "--party", 0, "--partition-unit", "encoded_column")
            self.assertEqual(len(holder.splitlines()), 1)
            self.assertEqual(runs[holder.split()[0]].trainer.party, 0)
            data = load_dataset(load_profile(PROFILE).dataset, DATA)
            first_fits = {}
            reference_split = None
            for run_id, run in runs.items():
                attempt = Path(cli("run", "--manifest", manifest, "--run-id", run_id,
                                   "--data-root", DATA, "--output", work))
                split = read_json(attempt / "split.json")
                if reference_split is None:
                    reference_split = split
                self.assertEqual(reference_split, split)
                for name, checksum in read_json(attempt / "complete.json")["sha256"].items():
                    self.assertEqual(file_hash(attempt / name), checksum)
                if run.trainer.arm == "central":
                    continue
                parts = split["parts"]
                party = run.trainer.party
                partition = read_json(attempt / "partition.json")
                columns = [c for c in data.X if partition["owners"][c] == party]
                self.assertEqual(len(columns), 1)
                record = read_json(attempt / "fit.json")
                self.assertEqual(record["spec"]["features"], columns)
                self.assertEqual(record["reused"], party in first_fits)
                if party in first_fits:
                    self.assertEqual(first_fits[party], record["fit_id"])
                first_fits[party] = record["fit_id"]
                # The training process has exited. Both replay and a direct independent
                # local pipeline use only the raw column owned by this party.
                model, classes = load_model(attempt / "model.joblib")
                self.assertEqual(list(model.feature_names_in_), columns)
                seed = read_json(attempt / "run.json")["seeds"]["model"]
                baseline = fit_model(run.trainer, seed, data.X.loc[parts["fit"], columns], data.y.loc[parts["fit"]])
                X = data.X.loc[parts["test"], columns]
                replay = predict_scores(model, X, classes)
                saved = pd.read_csv(attempt / "predictions.csv", dtype={"sample_id": str}).set_index("sample_id")
                self.assertEqual(list(saved.index), parts["test"])
                self.assertEqual(list(saved.predicted_label), list(replay.idxmax(axis=1)))
                np.testing.assert_allclose(replay, saved[["score_" + c for c in classes]], rtol=0, atol=1e-12)
                np.testing.assert_allclose(replay, predict_scores(baseline, X, classes), rtol=0, atol=1e-12)
            self.assertEqual(len(set(first_fits.values())), 2)
