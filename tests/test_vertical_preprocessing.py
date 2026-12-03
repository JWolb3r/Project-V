import tempfile
import unittest
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import SelectKBest, f_classif

from project_v.vertical_preprocessing import (VerticalReduction, allocate_budget,
                                               concatenate_for_benchmark)


class VerticalReductionTest(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(42)
        index = pd.Index([f"id{i}" for i in range(60)])
        self.y = pd.Series(np.tile([0, 1], 30), index=index)
        X = rng.normal(size=(60, 10))
        X[:, 0] += 5 * self.y.to_numpy()
        X[:, 3] += 4 * self.y.to_numpy()
        X[:, 5] += 3 * self.y.to_numpy()
        frame = pd.DataFrame(X, index=index, columns=[f"F{i}" for i in range(10)])
        self.fit = {0: frame.iloc[:40, :3], 1: frame.iloc[:40, 3:5], 2: frame.iloc[:40, 5:]}
        self.test = {0: frame.iloc[40:, :3], 1: frame.iloc[40:, 3:5], 2: frame.iloc[40:, 5:]}
        self.labels = self.y.iloc[:40]

    def test_budget(self):
        self.assertEqual(allocate_budget((3, 2, 5), 6), (2, 1, 3))
        self.assertEqual(allocate_budget((1, 2), 3), (1, 2))
        for total in (2, 11, 6.0):
            with self.assertRaises(ValueError):
                allocate_budget((3, 2, 5), total)

    def test_local_selection_matches_sklearn(self):
        model = VerticalReduction(feature_selection_k=6, label_access="shared_fit_labels")
        output = model.fit_transform(self.fit, self.labels)
        for (party, frame), k in zip(self.fit.items(), (2, 1, 3)):
            selector = SelectKBest(f_classif, k=k).fit(frame, self.labels)
            np.testing.assert_allclose(output[party], selector.transform(frame))
            self.assertEqual(output[party].index.tolist(), frame.index.tolist())
        self.assertEqual(concatenate_for_benchmark(output).shape, (40, 6))

    def test_local_pca_matches_independent_reference(self):
        model = VerticalReduction(pca_components=6).fit(self.fit)
        output = model.transform(self.test)
        for (party, frame), k in zip(self.fit.items(), (2, 1, 3)):
            reference = PCA(n_components=k, svd_solver="full").fit(frame)
            np.testing.assert_allclose(output[party], reference.transform(self.test[party]), atol=1e-10)
        self.assertEqual(concatenate_for_benchmark(output).shape, (20, 6))

    def test_combined_random_forest_and_persistence(self):
        model = VerticalReduction(6, 3, label_access="shared_fit_labels")
        fit = concatenate_for_benchmark(model.fit_transform(self.fit, self.labels))
        test = concatenate_for_benchmark(model.transform(self.test))
        rf = RandomForestClassifier(n_estimators=20, random_state=42, n_jobs=1).fit(fit, self.labels)
        expected = rf.predict_proba(test)
        self.assertEqual(expected.shape, (20, 2))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "model.joblib"
            joblib.dump((model, rf), path)
            restored, forest = joblib.load(path)
            np.testing.assert_allclose(forest.predict_proba(concatenate_for_benchmark(restored.transform(self.test))), expected)

    def test_parallel_matches_sequential(self):
        options = dict(feature_selection_k=6, pca_components=3, label_access="shared_fit_labels")
        a = VerticalReduction(**options).fit(self.fit, self.labels)
        b = VerticalReduction(**options, execution="parallel", workers=2).fit(self.fit, self.labels)
        self.assertEqual(a.selected_columns_, b.selected_columns_)
        for party in self.fit:
            np.testing.assert_allclose(a.transform(self.test)[party], b.transform(self.test)[party], atol=1e-10)

    def test_fit_state_unchanged_on_transform(self):
        model = VerticalReduction(pca_components=0.9).fit(self.fit)
        means = {p: pc.mean_.copy() for p, pc in model.pcas_.items()}
        result = model.transform({p: frame * 10000 for p, frame in self.test.items()})
        for party, pc in model.pcas_.items():
            np.testing.assert_array_equal(pc.mean_, means[party])
            self.assertGreaterEqual(pc.explained_variance_ratio_.sum(), 0.9 - 1e-12)
            self.assertEqual(result[party].index.tolist(), self.test[party].index.tolist())

    def test_reject_bad_blocks_and_labels(self):
        for broken in ({**self.fit, 1: self.fit[1].iloc[::-1]},
                       {**self.fit, 1: self.fit[0]},
                       {**self.fit, 1: self.fit[1].assign(bad=np.nan)}):
            with self.assertRaises(ValueError):
                VerticalReduction().fit(broken)
        with self.assertRaisesRegex(ValueError, "shared_fit_labels"):
            VerticalReduction(feature_selection_k=6).fit(self.fit, self.labels)
        with self.assertRaisesRegex(ValueError, "aligned"):
            VerticalReduction(feature_selection_k=6, label_access="shared_fit_labels").fit(self.fit, self.labels.iloc[::-1])
        model = VerticalReduction().fit(self.fit)
        with self.assertRaisesRegex(ValueError, "schema"):
            model.transform({**self.test, 1: self.test[1].iloc[:, ::-1]})


if __name__ == "__main__":
    unittest.main()
