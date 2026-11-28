import unittest

import numpy as np
import pandas as pd

from project_v.fusion import fit_fusion, predict_fusion


class FusionRules(unittest.TestCase):
    def setUp(self):
        self.classes = ["benign", "malignant"]
        self.ids = pd.Index(["01", "02", "03", "04"])
        self.labels = pd.Series(["benign", "malignant", "benign", "malignant"], index=self.ids)
        # A is right once, B three times. The log-loss optimum is w_A = 1/4.
        a = pd.DataFrame([[1, 0], [1, 0], [0, 1], [1, 0]], index=self.ids, columns=self.classes)
        b = 1 - a
        self.tables = {1: b.iloc[::-1, ::-1], 0: a}
        self.models = {0: "model-a", 1: "model-b"}

    def test_selection_optimum_and_hand_calculation(self):
        best, equal, learned = fit_fusion(self.tables, self.models, self.labels, self.classes)
        self.assertEqual(best["members"], [{"party": 1, "model_id": "model-b", "weight": 1.0}])
        weights = [m["weight"] for m in learned["members"]]
        np.testing.assert_allclose(weights, [0.25, 0.75], atol=1e-6, rtol=0)
        self.assertAlmostEqual(sum(weights), 1)
        self.assertLessEqual(learned["optimization"]["selection_log_loss"], np.log(2) + 1e-10)

        case = {
            0: pd.DataFrame([[0.20, 0.80]], columns=self.classes),
            1: pd.DataFrame([[0.30, 0.70]], columns=self.classes[::-1]),
        }
        for state, expected in zip((best, equal, learned), (0.30, 0.55, 0.425), strict=True):
            active = {m["party"]: case[m["party"]] for m in state["members"]}
            scores = predict_fusion(state, active)
            self.assertAlmostEqual(scores.loc[0, "malignant"], expected, places=6)
            self.assertEqual(scores.idxmax(axis=1)[0], self.classes[int(expected > 0.5)])

    def test_multiclass_tie_and_alignment(self):
        classes = ["c", "a", "b"]
        labels = pd.Series(classes, index=self.ids[:3])
        table = pd.DataFrame(np.eye(3), index=labels.index, columns=classes)
        scores = {1: table.iloc[::-1, ::-1], 0: table}
        best, equal, learned = fit_fusion(scores, self.models, labels, classes)
        self.assertEqual(best["members"][0]["party"], 0)
        for state in (equal, learned):
            pd.testing.assert_frame_equal(predict_fusion(state, scores), table)

    def test_invalid_score_tables(self):
        table = self.tables[0]
        for invalid in (table.iloc[:-1], table.iloc[[0, 0, 2, 3]],
                        table.rename(columns={"benign": "other"}), table * 2):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                fit_fusion({0: invalid, 1: self.tables[1]}, self.models, self.labels, self.classes)
