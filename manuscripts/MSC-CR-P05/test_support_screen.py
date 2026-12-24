import unittest
import numpy as np
from trial_support import summarize
from support_screen import allocate, generate, diagnostics, logistic, marginal_intercepts, screen


class ScreenTests(unittest.TestCase):
    def test_balanced_allocation(self):
        items, advice = allocate(np.random.default_rng(42), 4, 3, 10)
        self.assertEqual(items.shape, (4, 3, 10, 24))
        self.assertTrue(np.all(advice.sum(axis=-1) == 12))
        self.assertTrue(np.all(advice.reshape(4,3,10,3,8).sum(axis=-1) == 4))
        for block in items.reshape(-1, 24):
            self.assertEqual(len(set(block)), 24)
            for d in range(3):
                self.assertEqual(sum(block // 12 == d), 8)
        for group in items.reshape(-1,10,24):
            for start in range(0,9,3):
                np.testing.assert_array_equal(np.bincount(group[start:start+3].ravel(), minlength=36), 2)
            totals = np.bincount(group.ravel(), minlength=36)
            self.assertLessEqual(totals.max() - totals.min(), 1)

    def test_calibration_independent_quadrature(self):
        targets = (.55, .70, .85)
        for sd in (.4, .8):
            intercepts = marginal_intercepts(targets, sd)
            nodes, weights = np.polynomial.hermite.hermgauss(128)
            risks = logistic(intercepts[:,None] + 2 * sd * nodes) @ weights / np.sqrt(np.pi)
            np.testing.assert_allclose(risks, targets, atol=1e-10, rtol=0)

    def test_vectorized_matches_raw_trial_support(self):
        x = generate(np.random.default_rng(42), 1, 7, (.55,.70,.85), .8, .10)
        items, advice, initial, observed = (v[0] for v in x)
        rows = [(g, (g,p), int(items[g,p,j]), int(initial[g,p,j]),
                 int(advice[g,p,j]), int(initial[g,p,j]) if observed[g,p,j] else None)
                for g in range(3) for p in range(7) for j in range(24)]
        raw, support = summarize(rows, range(3), range(36))
        d = diagnostics(*x)
        self.assertEqual(support, d["min_item_count"][0] > 0)
        for g in range(3):
            for a in range(2):
                c = raw[g,a]
                self.assertEqual(c["denominator"], d["trials"][0,g,a])
                self.assertEqual(c["persons"], d["persons"][0,g,a])
                np.testing.assert_array_equal(c["items"], np.flatnonzero(d["item_counts"][0,g,:,a]))

    def test_all_missing_never_supported(self):
        x = generate(np.random.default_rng(42), 1, 6, (.55,.70,.85), .4, 1.)
        d = diagnostics(*x)
        self.assertEqual(d["min_trials"][0], 0)
        self.assertEqual(d["min_item_count"][0], 0)
        self.assertEqual(d["raw_selectivity_bound_width"][0], 2.)

    def test_replay_and_bounds(self):
        args = (10, (.55,.70,.85), .8, .10, 42, 4)
        one, two = screen(*args), screen(*args)
        self.assertEqual(one, two)
        self.assertLessEqual(one["full_support_count"], 4)
        self.assertGreaterEqual(one["max_raw_selectivity_bound_width_p95"], 0.)
        self.assertLessEqual(one["max_raw_selectivity_bound_width_p95"], 2.)


if __name__ == "__main__":
    unittest.main()
