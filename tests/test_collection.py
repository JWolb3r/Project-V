import contextlib
import io
import shutil
import tempfile
import tomllib
import unittest
from pathlib import Path

from project_v.artifacts import file_hash, read_json, write_json
from project_v.cli import main
from project_v.config import parse_profile
from project_v.planning import read_manifest, shard_ids, write_manifest


DATA = Path(__file__).resolve().parents[1] / "examples" / "development"


class TowerCollection(unittest.TestCase):
    def cli(self, *args):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(main(list(map(str, args))), 0)

    def test_shard_bounds_and_order(self):
        self.assertEqual(shard_ids(["c", "a", "b"], "1/2"), ["a", "c"])
        self.assertEqual(shard_ids(["a"], "2/2"), [])
        for value in ("0/2", "2/1", "1/0", "x", "1/2/3"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                shard_ids([], value)

    def test_partition_groups_require_matching_fold_assignments(self):
        with (DATA / "comparison.toml").open("rb") as stream:
            raw = tomllib.load(stream)
        del raw["partition"]
        raw["trainer"]["arms"] = ["label_holder_local"]
        raw["trainer"]["C"] = [0.1, 1.0]
        raw["partition_matrix"] = {"party_counts": [1], "strategies": ["RANDOM", "SEQUENTIAL"]}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = root / "matrix.json"
            write_manifest(manifest, parse_profile(raw))
            self.cli("run", "--manifest", manifest, "--data-root", DATA, "--output", root, "--shard", "1/1")

            def groups():
                self.cli("collect", "--manifest", manifest, "--inputs", root, "--out", root / "report")
                return read_json(root / "report" / "collection.json")["equivalent_partitions"]

            group, = groups()
            self.assertEqual(len(group["run_ids"]), 2)
            marker, = (root / "runs" / group["run_ids"][0]).glob("*/complete.json")
            statistics = read_json(marker.parent / "partition.json")["metrics"]
            self.assertIn("partition_memory_rss_peak_bytes", statistics)
            if statistics["partition_memory_source"]:
                self.assertGreaterEqual(statistics["partition_memory_samples"], 2)
                self.assertGreaterEqual(statistics["partition_memory_bytes"], 0)

            candidates_path = marker.parent / "candidates.json"
            candidates = read_json(candidates_path)
            for candidate in candidates["candidates"]:
                candidate["folds"][0]["assignment_sha256"] = "a" * 64
            write_json(candidates_path, candidates)
            record = read_json(marker)
            record["sha256"]["candidates.json"] = file_hash(candidates_path)
            write_json(marker, record)
            self.assertEqual(groups(), [])

    def test_two_towers_duplicates_damage_conflicts_and_delivery(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first, second, delivery = [root / name for name in ("a", "b", "c")]
            manifest = root / "manifest.json"
            self.cli("plan", "--profile", DATA / "vertical-search.toml", "--out", manifest)
            runs, _ = read_manifest(manifest)
            left, right = (set(shard_ids(runs, shard)) for shard in ("1/2", "2/2"))
            self.assertFalse(left & right)
            self.assertEqual(left | right, set(runs))
            for shard, tower, assigned in (("1/2", first, left), ("2/2", second, right)):
                self.cli("run", "--manifest", manifest, "--data-root", DATA,
                         "--output", tower, "--shard", shard)
                for key in assigned:
                    self.assertTrue(list((tower / "runs" / key).glob("*/complete.json")))

            # Withhold one vertical target. Central dependencies stay on each tower.
            key = next(k for k, run in runs.items() if run.trainer.arm == "vertical_transfer")
            tower = first if key in left else second
            withheld = root / "held"
            (tower / "runs" / key).rename(withheld)
            central = next(k for k, run in runs.items() if run.trainer.arm == "central")
            source = next((first / "runs" / central).iterdir())
            copy = delivery / "runs" / central / source.name
            shutil.copytree(source, copy)
            def collect():
                self.cli("collect", "--manifest", manifest, "--inputs", first, second, delivery,
                         "--out", root / "report")
                report = read_json(root / "report" / "collection.json")
                return {r["run_id"]: r for r in report["runs"]}, report

            results, report = collect()
            self.assertEqual(results[key]["status"], "missing")
            self.assertEqual(results[central]["distinct_results"], 1)
            self.assertGreaterEqual(results[central]["verified_copies"], 2)
            costs = [(e["attempt_id"], e["phase"]) for e in report["costs"]]
            self.assertEqual(len(costs), len(set(costs)))

            table = copy / "predictions.csv"
            original = table.read_text()
            table.write_text(original.replace("negative", "positive", 1))
            results, report = collect()
            self.assertEqual(results[central]["status"], "complete")
            damaged, = [r for r in report["attempts"] if r["status"] == "damaged"]
            self.assertEqual(Path(damaged["directory"]), copy.resolve())
            self.assertIn("checksum mismatch", damaged["error"])

            # A checksum-valid alternative prediction must be reported as a conflict.
            lines = original.splitlines()
            fields = lines[1].split(",")
            fields[2] = "negative" if fields[2] == "positive" else "positive"
            lines[1] = ",".join(fields)
            table.write_text("\n".join(lines) + "\n")
            marker = copy / "complete.json"
            record = read_json(marker)
            record["sha256"]["predictions.csv"] = file_hash(table)
            write_json(marker, record)
            results, _ = collect()
            self.assertEqual(results[central]["status"], "conflict")
            self.assertIsNone(results[central]["representative"])

            shutil.copyfile(source / "predictions.csv", table)
            shutil.copyfile(source / "complete.json", marker)
            withheld.rename(tower / "runs" / key)
            results, _ = collect()
            self.assertEqual({k for k, r in results.items() if r["status"] == "complete"}, set(runs))
