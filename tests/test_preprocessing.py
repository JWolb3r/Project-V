import unittest

import numpy as np
import pandas as pd

from project_v.config import parse_preprocessing
from project_v.partitions import prepare_partition
from project_v.preprocessing import ColumnPreparation
from project_v.specs import RandomPartitionSpec
from project_v.trainers import sklearn
from project_v.views import raw_party_blocks


class PreparationTest(unittest.TestCase):
    def test_fold_fit_unknown_category_and_party_projection(self):
        fit = pd.DataFrame({"amount": [1., np.nan, 3., 8.],
                            "contract": ["annual", "monthly", "annual", "monthly"]})
        evaluation = pd.DataFrame({"amount": [np.nan, 1000.],
                                   "contract": ["new", "annual"]}, index=["n", "a"])
        settings = parse_preprocessing(
            {"categorical": ["contract"], "numeric_imputation": "median", "scaling": "none"},
            fit.columns,
        )
        seed = next(seed for seed in range(20)
                    if abs(np.random.default_rng(seed).permutation(3).tolist().index(1)
                           - np.random.default_rng(seed).permutation(3).tolist().index(2)) == 1)
        for unit, split_categories in (("encoded_column", True), ("raw_feature_group", False)):
            mapping, _, preparation = prepare_partition(
                sklearn, fit, RandomPartitionSpec(2, 0, unit), seed, settings,
            )
            expected = preparation.transform(evaluation)
            self.assertEqual(expected.loc["n"].tolist(), [3., 0., 0.])
            self.assertEqual(expected.loc["a"].tolist(), [1000., 1., 0.])
            owners = mapping.manifest()["owners"]
            self.assertEqual(owners["contract=annual"] != owners["contract=monthly"], split_categories)
            projected = []
            for party, block in raw_party_blocks(evaluation, mapping).items():
                transform = preparation.select(mapping.party_columns(party))
                projected.append(transform.transform(block))
            pd.testing.assert_frame_equal(pd.concat(projected, axis=1).loc[:, expected.columns], expected)

    def test_numeric_and_ordinal_options(self):
        fit = pd.DataFrame({"x": [1., 3., np.nan], "ordered": ["low", None, "high"]})
        test = pd.DataFrame({"x": [np.nan, 3.], "ordered": [None, "unknown"]})
        for scaling in ("standard", "minmax", "robust", "none"):
            for imputation in ("mean", "median", "constant"):
                settings = parse_preprocessing({
                    "categorical": ["ordered"], "encoding": "ordinal",
                    "categories": {"ordered": ["low", "high"]},
                    "categorical_imputation": "constant", "categorical_fill": "low",
                    "numeric_imputation": imputation, "numeric_fill": 1,
                    "scaling": scaling,
                }, fit.columns)
                actual = ColumnPreparation(settings).fit(fit).transform(test)
                self.assertEqual(actual["ordered"].tolist(), [0., -1.])
                self.assertTrue(np.isfinite(actual["x"]).all())
