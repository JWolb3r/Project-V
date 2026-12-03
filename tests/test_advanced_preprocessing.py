import tempfile
import unittest
from pathlib import Path

import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from project_v.advanced_preprocessing import (IQRClipper, advanced_enabled, advanced_steps,
                                              resample_indices, validate_advanced)


class AdvancedPreparationTest(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(42)
        self.y = np.array(["no"] * 30 + ["yes"] * 10)
        self.X = rng.normal(size=(40, 4))
        self.X[:, 0] += 4 * (self.y == "yes")
        self.X[:, 1] += 2 * (self.y == "yes")
        self.X[:, 2] += 1 * (self.y == "yes")

    def test_iqr_fit_only_and_zero_iqr(self):
        fit = np.array([[0, 0], [1, 0], [2, 0], [3, 0], [4, 1]])
        clipper = IQRClipper().fit(fit)
        before = clipper.upper_.copy()
        actual = clipper.transform([[1000, 1], [-1000, 0]])
        np.testing.assert_array_equal(actual, [[6, 1], [-2, 0]])
        np.testing.assert_array_equal(clipper.upper_, before)
        self.assertEqual(len(actual), 2)

    def test_selection_pca_and_fit_only_resampling(self):
        settings = {"feature_selection_k": 3, "pca_components": 2,
                    "class_imbalance": "random_over"}
        model = make_pipeline(StandardScaler(), *advanced_steps(settings, LogisticRegression(), 42, "logistic"))
        model.fit(self.X, self.y)
        self.assertIn(0, model.steps[1][1].get_support(indices=True))
        self.assertEqual(model.steps[2][1].n_components_, 2)
        final = model.steps[-1][1]
        self.assertEqual(final.class_counts_before_, {"no": 30, "yes": 10})
        self.assertEqual(final.class_counts_after_, {"no": 30, "yes": 30})
        self.assertEqual(len(np.unique(final.sample_indices_)), len(self.y))
        expected = model.predict_proba(self.X[:5])
        self.assertEqual(expected.shape, (5, 2))
        np.testing.assert_allclose(expected.sum(axis=1), 1)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "model.joblib"
            joblib.dump(model, path)
            np.testing.assert_allclose(joblib.load(path).predict_proba(self.X[:5]), expected)

    def test_multiclass_resampling_reproducible(self):
        y = np.array([0] * 8 + [1] * 4 + [2] * 2)
        for method, count in (("random_over", 8), ("random_under", 2)):
            rows = resample_indices(y, method, 12)
            np.testing.assert_array_equal(rows, resample_indices(y, method, 12))
            np.testing.assert_array_equal(np.unique(y[rows], return_counts=True)[1], [count] * 3)
            if method == "random_under":
                self.assertEqual(len(np.unique(rows)), len(rows))

    def test_validation_and_disabled_defaults(self):
        self.assertFalse(advanced_enabled({}))
        self.assertFalse(advanced_enabled({"class_imbalance": "none"}))
        for options in ({"feature_selection_k": 0}, {"pca_components": 1.0},
                        {"outlier_iqr_factor": True}, {"class_imbalance": "smote"}):
            with self.assertRaises(ValueError):
                validate_advanced(options)
        steps = advanced_steps({"feature_selection_k": 5}, LogisticRegression(), 42, "logistic")
        with self.assertRaisesRegex(ValueError, "exceeds"):
            make_pipeline(*steps).fit(self.X, self.y)
        with self.assertRaisesRegex(ValueError, "SVM"):
            advanced_steps({"class_imbalance": "random_under"}, LogisticRegression(), 42, "linear_svm")

    def test_fractional_pca_and_no_resampling(self):
        model = make_pipeline(StandardScaler(), *advanced_steps(
            {"pca_components": 0.9}, LogisticRegression(), 42, "logistic"))
        model.fit(self.X, self.y)
        self.assertGreaterEqual(model.steps[1][1].explained_variance_ratio_.sum(), 0.9)
        self.assertEqual(len(model.predict(self.X)), len(self.X))


if __name__ == "__main__":
    unittest.main()
