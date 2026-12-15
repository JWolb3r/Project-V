"""Batch orchestration tests without downloading datasets or fitting models."""
import importlib.util
import os
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

PATH = Path(__file__).resolve().parents[1] / "profiles" / "pipelines" / "study.py"
SPEC = importlib.util.spec_from_file_location("pipeline_study", PATH)
study = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(study)


class StudyBatchTests(unittest.TestCase):
    def test_schedule_bounds_and_exactly_once(self):
        lock = threading.Lock()
        active = peak = 0

        def execute(value):
            nonlocal active, peak
            with lock:
                active += 1
                peak = max(peak, active)
            try:
                time.sleep(0.01)
                return value
            finally:
                with lock:
                    active -= 1

        self.assertEqual(sorted(study.schedule(range(12), 3, execute)), list(range(12)))
        self.assertLessEqual(peak, 3)
        self.assertGreater(peak, 1)
        self.assertEqual(list(study.schedule([], 2, execute)), [])

    def test_child_threads_limited_without_mutating_parent(self):
        with patch.dict(os.environ, {"OMP_NUM_THREADS": "8"}):
            env = study.child_environment()
            self.assertEqual(os.environ["OMP_NUM_THREADS"], "8")
            self.assertTrue(all(env[key] == "1" for key in study.THREAD_VARS))

    def test_average_by_arm_party_and_rule(self):
        def run(seed, score, arm="central", party=None, rule=None):
            return {"status": "complete", "arm": arm, "seed": seed,
                    "trainer": {"party": party}, "results": [
                        {"rule": rule, "metrics": {"macro_f1": score, "accuracy": score}}]}

        report = {"runs": {
            "a": run(42, .8), "b": run(123, .9), "c": run(456, 1.0),
            "d": run(42, .4, "party_local", 1),
            "e": run(42, .6, "party_local", None, "stacking"),
        }}
        summaries = study.summarize_metrics({"pipeline": "p001"}, report, [42, 123, 456])
        central = next(row for row in summaries if row["arm"] == "central")
        self.assertAlmostEqual(central["macro_f1_mean"], .9)
        self.assertAlmostEqual(central["macro_f1_sd"], .1)
        self.assertTrue(central["complete"])
        self.assertEqual(len(summaries), 3)
        self.assertTrue(all(not row["complete"] for row in summaries if row is not central))
        report["runs"]["f"] = run(42, .5)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            study.summarize_metrics({}, report, [42, 123, 456])

    def test_incomplete_report_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "incomplete"):
            study.summarize_metrics({}, {"runs": {"a": {"status": "missing"}}}, [42])

    def test_range_and_person_filter(self):
        with patch.object(study, "records", return_value=[
            {"dataset": "example", "pipeline": f"p{i:03d}", "person": (i - 1) % 3 + 1}
            for i in range(1, 211)
        ]), patch.object(study, "run_batch", return_value=0) as batch:
            with patch.object(study.sys, "argv", ["study.py", "run", "--all", "--from", "1",
                                                 "--to", "70", "--workers", "4"]):
                self.assertEqual(study.main(), 0)
            rows, args = batch.call_args.args
            self.assertEqual(len(rows), 70)
            self.assertEqual(args.workers, 4)
            self.assertEqual(rows[-1]["pipeline"], "p070")
            with patch.object(study.sys, "argv", ["study.py", "run", "--all", "--person", "1"]):
                self.assertEqual(study.main(), 0)
            rows, _ = batch.call_args.args
            self.assertEqual(len(rows), 70)
            self.assertEqual(rows[-1]["pipeline"], "p208")


if __name__ == "__main__":
    unittest.main()
