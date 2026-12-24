import math
import unittest

from scipy.stats import norm
from p16_h2_boundary import boundary, run


class BoundaryTests(unittest.TestCase):
    def test_degenerate_risks(self):
        for p in (0, 1):
            values = boundary(5, 6, p)
            for key in ("score_rejection", "welch_rejection", "discordance"):
                self.assertEqual(values[key], 0)
            for key in ("score_unavailable", "welch_unavailable"):
                self.assertEqual(values[key], 1)

    def test_small_exact_score_sum(self):
        n = 5
        p = .3
        expected = 0
        for r in range(n + 1):
            for w in range(n + 1):
                pool = (r + w) / (2 * n)
                variance = pool * (1 - pool) * 2 / n
                if variance > 0 and (w - r) / n > norm.isf(.05) * math.sqrt(variance):
                    expected += (math.comb(n, r) * math.comb(n, w)
                                 * p ** (r + w) * (1 - p) ** (2*n-r-w))
        self.assertAlmostEqual(boundary(n, n, p)["score_rejection"], expected)

    def test_complement_and_arm_swap(self):
        a, b = boundary(18, 22, .2), boundary(22, 18, .8)
        for key in ("score_rejection", "welch_rejection", "discordance"):
            self.assertAlmostEqual(a[key], b[key])

    def test_probability_bounds(self):
        rows = run()["scenarios"]
        self.assertEqual(len(rows), 50)
        self.assertEqual(len({(r["n_r"], r["n_w"], r["p_equal"]) for r in rows}), 50)
        for row in rows:
            for field in ("score_rejection", "welch_rejection", "score_unavailable",
                          "welch_unavailable", "discordance"):
                self.assertGreaterEqual(row[field], 0)
                self.assertLessEqual(row[field], 1)
            for method in ("score", "welch"):
                self.assertLessEqual(row[f"{method}_rejection"] + row[f"{method}_unavailable"], 1 + 1e-12)

    def test_invalid_args(self):
        for inputs in ((1, 2, .5), (2, 2, -1), (2, 2, 1.5), (2, 2, .5, 0)):
            with self.assertRaises(ValueError):
                boundary(*inputs)


if __name__ == "__main__":
    unittest.main()
