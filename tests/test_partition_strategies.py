import unittest

import numpy as np
import pandas as pd

from project_v.config import parse_partitions
from project_v.partition_strategies import INFORMATION_TARGETS, STRATEGIES
from project_v.partitions import fit_partition


class StrategyTests(unittest.TestCase):
    def test_all_strategies_preserve_owners_and_repeat(self):
        rng = np.random.default_rng(42)
        frame = pd.DataFrame(rng.normal(size=(256, 12)), columns=[f"x{i}" for i in range(12)])
        labels = (frame.x0 > 0).astype(int)
        origins = {column: column for column in frame}
        for strategy in STRATEGIES:
            options = {"strategy": strategy, "parties": 3, "label_holder": 0,
                       "information_distribution": "UNCONTROLLED"}
            if strategy == "SEMANTIC":
                options["semantic_groups"] = {column: f"group{i // 2}" for i, column in enumerate(frame)}
            with self.subTest(strategy=strategy):
                spec, = parse_partitions(options, len(frame.columns))
                first = fit_partition(frame, origins, spec, 42, labels, diagnose=True)
                again = fit_partition(frame, origins, spec, 42, labels)
                self.assertEqual(first.owners, again.owners)
                self.assertEqual(first.manifest()["column_counts"], [4, 4, 4])
                if strategy == "SEMANTIC":
                    self.assertEqual(first.owners[::2], first.owners[1::2])

    def test_correlation_and_xor_objectives(self):
        states = np.tile(np.array([[0, 0], [0, 1], [1, 0], [1, 1]]), (32, 1))
        labels = pd.Series(states[:, 0] ^ states[:, 1])
        frame = pd.DataFrame({"a": states[:, 0], "b": states[:, 1], "a2": states[:, 0], "zero": 0})
        origins = {column: column for column in frame}
        for strategy, pair, equal in (
            ("CORRELATION_GROUPING", (0, 2), True), ("CORRELATION_DISPERSION", (0, 2), False),
            ("INTERACTION_GROUPING", (0, 1), False), ("INTERACTION_DISPERSION", (0, 1), False),
        ):
            spec, = parse_partitions({"strategy": strategy, "parties": 2, "label_holder": 0,
                                      "information_distribution": "UNCONTROLLED"}, 4)
            mapping = fit_partition(frame, origins, spec, 42, labels)
            metric = mapping.manifest()["metrics"]["cross_party_interaction_ratio"]
            if strategy.startswith("INTERACTION"):
                self.assertEqual(metric, 0.5 if strategy.endswith("GROUPING") else 1)
            else:
                self.assertEqual(mapping.owners[pair[0]] == mapping.owners[pair[1]], equal)

    def test_party_counts_and_information_targets(self):
        frame = pd.DataFrame(np.random.default_rng(42).normal(size=(64, 10)),
                             columns=[str(i) for i in range(10)])
        origins = {column: column for column in frame}
        labels = (frame["0"] > 0).astype(int)
        for parties in (1, 2, 3, 5, 10):
            for target in INFORMATION_TARGETS:
                spec, = parse_partitions({"strategy": "HYBRID_OPTIMIZATION", "parties": parties,
                                          "label_holder": 0, "information_distribution": target}, 10)
                result = fit_partition(frame, origins, spec, 42, labels).manifest()
                shares = result["requested_information_shares"]
                if target != "UNCONTROLLED":
                    self.assertAlmostEqual(sum(shares), 1.0)
                self.assertEqual(set(result["owners"].values()), set(range(parties)))
