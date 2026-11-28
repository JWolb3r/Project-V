import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from project_v.artifacts import digest, file_hash, read_json
from project_v.config import load_profile
from project_v.planning import read_manifest, write_manifest
from project_v.runner import execute
from project_v.trainers.vertical import fit_vertical


DATA = Path(__file__).resolve().parents[1] / "examples" / "development"


class VerticalSearch(unittest.TestCase):
    def test_transfer_and_independent_vertical_selection(self):
        profile = load_profile(DATA / "vertical-search.toml")
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)
            manifest = output / "manifest.json"
            write_manifest(manifest, profile)
            runs, identity = read_manifest(manifest)
            by_arm = {spec.trainer.arm: (key, spec) for key, spec in runs.items()}

            def start(arm):
                key, spec = by_arm[arm]
                return execute(key, spec, identity, DATA, output)

            with self.assertRaisesRegex(ValueError, by_arm["central"][0]):
                start("vertical_transfer")
            central = start("central")
            transfer = start("vertical_transfer")
            with patch("project_v.search.fit_vertical", wraps=fit_vertical) as fits:
                hpo = start("vertical_hpo")
            folds = read_json(central / "split.json")["parts"]["folds"]
            grid = profile.trainer.C
            self.assertEqual(fits.call_count, len(grid) * len(folds))
            for i, call in enumerate(fits.call_args_list):
                trainer, blocks, labels, *_ = call.args
                self.assertEqual(trainer.C, grid[i // len(folds)])
                self.assertEqual(labels.index.tolist(), folds[i % len(folds)]["fit"])
                for frame in blocks.values():
                    self.assertTrue(frame.index.equals(labels.index))
            winner = read_json(central / "winner.json")
            table = read_json(hpo / "candidates.json")["candidates"]
            self.assertEqual([row["C"] for row in table], list(grid))
            for row in table:
                for record, fold in zip(row["folds"], folds, strict=True):
                    self.assertEqual(record["validation_ids_sha256"], digest(fold["validation"]))
                    self.assertEqual(record["fit_ids_sha256"], digest(fold["fit"]))
            pairs = [read_json(p / "pairing.json") for p in (transfer, hpo)]
            for entry, path in zip(pairs, (transfer, hpo)):
                self.assertEqual(entry["central_winner_sha256"], file_hash(central / "winner.json"))
                self.assertEqual(entry["central_run_id"], by_arm["central"][0])
                self.assertEqual(output / entry["central_selection_table"], central / "candidates.json")
                self.assertEqual(entry["central_model_parameters"], winner["model_parameters"])
                self.assertEqual(entry["transfer_candidate_index"], winner["candidate_index"])
                self.assertEqual(entry["folds_sha256"], digest(folds))
                self.assertEqual(entry["assignment_sha256"], read_json(path / "partition.json")["assignment_sha256"])
            for field in ("pair_id", "assignment_sha256", "protocol", "protocol_parameters"):
                self.assertEqual(pairs[0][field], pairs[1][field])
            self.assertEqual(pairs[0]["evaluated_candidates"], 0)
            self.assertEqual(pairs[0]["model_parameters"], winner["model_parameters"])
            self.assertEqual(pairs[1]["evaluated_candidates"], len(grid))
            self.assertEqual(pairs[1]["model_parameters"], read_json(hpo / "winner.json")["model_parameters"])
            (central / "winner.json").write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "checksum mismatch"):
                start("vertical_transfer")
