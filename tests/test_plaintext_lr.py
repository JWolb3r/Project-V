import unittest

import numpy as np
from sklearn.metrics import log_loss
from scipy.special import expit

from project_v.trainers.plaintext_lr import mail_example, update


class PlaintextLogisticControl(unittest.TestCase):
    def test_mail_example(self):
        controls = mail_example()
        central, vertical = controls["central"], controls["vertical_plaintext"]
        np.testing.assert_allclose(vertical["contributions"], [0.4, 0.3], rtol=0, atol=1e-12)
        for key in central.keys() - {"contributions"}:
            np.testing.assert_allclose(vertical[key], central[key], rtol=0, atol=1e-12)
        probability = expit(0.7)
        gradient = (probability - 1) * np.array([2, 1])
        expected = [0.2, 0.3] - 0.1 * gradient
        np.testing.assert_allclose(
            [vertical["score"], vertical["probability"], vertical["residual"]],
            [0.7, probability, probability - 1], rtol=0, atol=1e-12,
        )
        np.testing.assert_allclose(vertical["gradient"], gradient, rtol=0, atol=1e-12)
        np.testing.assert_allclose(vertical["weights_after"], expected, rtol=0, atol=1e-12)
        self.assertAlmostEqual(vertical["probability_after"], expit(2 * expected[0] + expected[1]))

    def test_batch_gradient_matches_independent_loss_difference(self):
        x = np.array([[2., 1., -1.], [1., 0., 2.], [-1., 0., 1.]])
        w = np.array([0.2, 0.3, -0.4])
        y = np.array([1, 0, 1])
        *_, grads, _ = update([x[:, :1], x[:, 1:]], [w[:1], w[1:]], y, 0.1)
        delta = 1e-5
        numeric = [(log_loss(y, expit(x @ (w + step))) - log_loss(y, expit(x @ (w - step))))
                   / (2 * delta) for step in np.eye(3) * delta]
        np.testing.assert_allclose(np.concatenate(grads), numeric, rtol=0, atol=1e-9)
