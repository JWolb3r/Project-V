import tempfile
import tomllib
import unittest
from pathlib import Path

from project_v.artifacts import read_json
from project_v.config import parse_profile
from project_v.planning import read_manifest, write_manifest


DATA = Path(__file__).resolve().parents[1] / "examples" / "development"


class PartitionMatrix(unittest.TestCase):
    def test_manifest_filters_partition_and_arm_constraints(self):
        with (DATA / "comparison.toml").open("rb") as stream:
            raw = tomllib.load(stream)
        del raw["partition"]
        raw["trainer"]["arms"] = ["central", "label_holder_local", "vertical_plaintext"]
        raw["repeats"] = [42, 123]
        raw["partition_matrix"] = {
            "party_counts": [1, 2, 3],
            "strategies": ["RANDOM", "CORRELATION_GROUPING"],
            "information_distributions": ["UNCONTROLLED", "BALANCED"],
            "partition_units": ["encoded_column", "raw_feature_group"],
        }
        profile = parse_profile(raw)
        with tempfile.TemporaryDirectory() as tmp:
            first, second = Path(tmp) / "first.json", Path(tmp) / "second.json"
            write_manifest(first, profile)
            write_manifest(second, profile)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            runs, _ = read_manifest(first)
            self.assertEqual(sum(run.trainer.arm == "central" for run in runs.values()), 2)
            vertical = [run for run in runs.values() if run.trainer.arm == "vertical_plaintext"]
            self.assertEqual(len(vertical), 12)
            self.assertTrue(all(run.partition.parties == 2 for run in vertical))
            local = [run for run in runs.values() if run.trainer.arm == "label_holder_local"]
            self.assertEqual(len(local), 24)
            self.assertEqual({run.partition.parties for run in local}, {1, 2})
            reasons = read_json(first)["excluded_partitions"]
            self.assertTrue(any("requires UNCONTROLLED" in reason for reason in reasons))
            self.assertTrue(any("Not enough assignment units" in reason for reason in reasons))
            self.assertTrue(any("common vertical arms require two parties" in reason for reason in reasons))
