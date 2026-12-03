"""Regression against the original scalar risk-set calculation."""
import sys
import unittest
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from recovery import _estimate, ipcw_aj


def scalar(t, e, horizon, net=False, rates=None):
    s, f, maxw, ess = 1., 0., 1., float(len(t))
    for u in np.unique(t[t <= horizon]):
        risk = t >= u
        w = np.ones(len(t)) if rates is None else np.exp(rates*u)
        y = w[risk].sum()
        a = w[(t == u) & (e == 1)].sum()
        b = w[(t == u) & (e == 2)].sum()
        f += s*a/y
        s *= 1-(a+(0 if net else b))/y
        if rates is not None:
            maxw = max(maxw, float(w[risk].max()))
            ess = min(ess, float(y*y/np.sum(w[risk]**2)))
    return float(np.clip(f, 0, 1)), {"max_weight": maxw, "min_risk_set_ess": ess}


class OptimizationTests(unittest.TestCase):
    def test_randomized_equivalence(self):
        rng = np.random.default_rng(20261203)
        for n in (1, 10, 200, 500):
            for _ in range(10):
                t = rng.integers(0, 31, n).astype(float)
                e = rng.integers(0, 3, n)
                rates = rng.choice([.005, .03], n)
                for horizon in (0., 15., 30.):
                    for net, w in ((False, None), (True, None), (False, rates)):
                        actual, diag = _estimate(t, e, horizon, net, w)
                        expected, ref = scalar(t, e, horizon, net, w)
                        np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-12)
                        for k in diag:
                            np.testing.assert_allclose(diag[k], ref[k], rtol=0, atol=1e-12)

    def test_fitted_censoring_model(self):
        t = np.array([1., 2., 3., 4., 5., 6.])
        e = np.array([0, 1, 2, 0, 1, 0])
        x = np.array([0, 0, 0, 1, 1, 1])
        loss = np.array([True, False, False, True, False, False])
        rates = np.where(x == 0, 1/6, 1/15)
        actual, diag = ipcw_aj(t, e, x, loss, 6.)
        expected, ref = scalar(t, e, 6., rates=rates)
        np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-12)
        for k in diag:
            np.testing.assert_allclose(diag[k], ref[k], rtol=0, atol=1e-12)

    def test_empty_horizon(self):
        t, e = np.array([2., 3.]), np.array([1, 2])
        self.assertEqual(_estimate(t, e, 1.)[0], 0.)


if __name__ == "__main__":
    unittest.main()
