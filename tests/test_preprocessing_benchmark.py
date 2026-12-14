import unittest
import json

import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

from project_v.preprocessing_benchmark import FoldCache, canonical, run_benchmark
from project_v.vertical_preprocessing import VerticalReduction, concatenate_for_benchmark


class BenchmarkTest(unittest.TestCase):
    def setUp(self):
        self.X, self.y = make_classification(n_samples=120, n_features=10, n_informative=5, random_state=42)

    def test_cache_equivalence_and_reuse(self):
        cached = FoldCache(self.X[:80], self.X[80:], self.y[:80], True, 100000)
        plain = FoldCache(self.X[:80], self.X[80:], self.y[:80], False, 0)
        groups = ((0, 1, 2), (3, 4), (5, 6, 7, 8, 9))
        for _ in range(2):
            for a, b in zip(cached.reduce(groups, 6, 3), plain.reduce(groups, 6, 3)):
                np.testing.assert_allclose(a, b)
        self.assertEqual(cached.hits, 3)
        self.assertEqual(cached.anova_fits, 1)
        self.assertEqual(plain.pca_fits, 6)
        self.assertEqual(cached.pca_fits, 3)

    def test_reference_and_fit_only(self):
        groups = ((0, 1, 2), (3, 4), (5, 6, 7, 8, 9))
        context = FoldCache(self.X[:80], self.X[80:] * 100, self.y[:80], True, 0)
        actual = context.reduce(groups, 6, 3)
        scaler = StandardScaler().fit(self.X[:80])
        frames = [pd.DataFrame(scaler.transform(X), columns=[str(i) for i in range(10)]) for X in (self.X[:80], self.X[80:] * 100)]
        blocks = [{i: f.iloc[:, list(g)] for i, g in enumerate(groups)} for f in frames]
        ref = VerticalReduction(6, 3, label_access="shared_fit_labels").fit(blocks[0], pd.Series(self.y[:80]))
        for a, b in zip(actual, blocks):
            np.testing.assert_allclose(a, concatenate_for_benchmark(ref.transform(b)), atol=1e-10)
        self.assertEqual(context.bytes, 0)

    def test_search_reproducibility_and_final_test(self):
        options = dict(candidates=5, folds=2, trees=5)
        a = run_benchmark(self.X, self.y, **options)
        json.dumps(a)
        b = run_benchmark(self.X, self.y, cache=False, **options)
        self.assertEqual(a["winner"]["groups"], b["winner"]["groups"])
        self.assertEqual([x["cv_macro_f1"] for x in a["candidates"]], [x["cv_macro_f1"] for x in b["candidates"]])
        self.assertEqual(len({canonical(x["groups"]) for x in a["candidates"]}), 5)
        self.assertEqual(a["test"]["central"]["features"], a["test"]["vertical"]["features"])
        for key in a["test"]:
            self.assertEqual(a["test"][key]["macro_f1"], b["test"][key]["macro_f1"])

    def test_greedy_and_budget(self):
        result = run_benchmark(self.X, self.y, candidates=4, folds=2, trees=5, strategy="greedy")
        self.assertEqual(result["evaluated_candidates"], 4)
        self.assertEqual(result["winner"]["cv_macro_f1"], max(x["cv_macro_f1"] for x in result["candidates"]))
        with self.assertRaises(ValueError):
            run_benchmark(self.X, self.y, k=2)

    def test_adapter_and_global_candidate_cap(self):
        estimator = LogisticRegression(max_iter=1000, random_state=42)
        options = [(6, None), (None, 3), (6, 3), (6, 3)]
        result = run_benchmark(self.X, self.y, candidates=7, folds=2,
                               estimator=estimator, budget_options=options)
        self.assertFalse(hasattr(estimator, "classes_"))
        self.assertEqual(result["estimator"], "LogisticRegression")
        self.assertEqual(result["evaluated_candidates"], 7)
        self.assertEqual(result["search_model_fits"], 14)
        self.assertEqual(result["search_model_fit_limit"], 14)
        self.assertEqual(result["final_model_fits"], 3)
        self.assertEqual(result["winner"]["cv_macro_f1"],
                         max(row["cv_macro_f1"] for row in result["candidates"]))
        keys = {(canonical(row["groups"]), row["k"], row["components"])
                for row in result["candidates"]}
        self.assertEqual(len(keys), 7)
        for row in result["candidates"]:
            self.assertIn((row["k"], row["components"]), options)
        self.assertEqual((result["k"], result["components"]),
                         (result["winner"]["k"], result["winner"]["components"]))
        self.assertEqual(result["test"]["central"]["features"], result["test"]["vertical"]["features"])
        self.assertIn("model_fit_seconds", result["test"]["vertical"])
        self.assertNotIn("rf_fit_seconds", result["test"]["vertical"])
        json.dumps(result)

    def test_isolated_reductions_and_soft_time_limit(self):
        for k, components in ((6, None), (None, 3)):
            result = run_benchmark(self.X, self.y, k=k, components=components,
                                   candidates=100, folds=2, trees=3, max_seconds=1e-12)
            self.assertEqual(result["evaluated_candidates"], 1)
            self.assertEqual(result["test"]["vertical"]["features"], components or k)
            self.assertIn("rf_fit_seconds", result["test"]["vertical"])
        with self.assertRaises(ValueError):
            run_benchmark(self.X, self.y, budget_options=[(3, 6)])
        with self.assertRaises(ValueError):
            run_benchmark(self.X, self.y, budget_options=[])


if __name__ == "__main__":
    unittest.main()
