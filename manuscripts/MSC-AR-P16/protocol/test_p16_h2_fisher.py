"""Synthetic tests; no human outcomes or sample qualification."""
import unittest

import numpy as np
from p16_h2_fisher import conditional_rejection, run


class ConditionalFisherTests(unittest.TestCase):
    def test_exact_small_table(self):
        # Given 4 successes among 8 people, all 4 in W has mass 1/70.
        c = conditional_rejection(4, 4)
        self.assertAlmostEqual(c[4], 1 / 70)
        self.assertEqual(c[0], 0)
        self.assertEqual(c[-1], 0)

    def test_grid_size_and_level(self):
        rows = run()
        self.assertEqual(len(rows), 50)
        self.assertEqual(len({(r["n_r"], r["n_w"], r["p_equal"]) for r in rows}), 50)
        self.assertTrue(all(0 <= r["rejection"] <= .05 + 1e-12 for r in rows))
        self.assertTrue(all(r["conditional_max"] <= .05 + 1e-12 for r in rows))
        # Independent combinatorial recursion using log-factorials and binomial weights.
        self.assertAlmostEqual(min(r["rejection"] for r in rows), .006262894928280908, places=10)
        self.assertAlmostEqual(max(r["rejection"] for r in rows), .04066594511081988, places=10)

    def test_complement_arm_swap(self):
        np.testing.assert_allclose(conditional_rejection(18, 22),
                                   conditional_rejection(22, 18)[::-1], atol=1e-12)

    def test_bad_arguments(self):
        for args in ((0, 4), (4.5, 6), (5, 5, 0), (5, 5, 1)):
            with self.assertRaises(ValueError):
                conditional_rejection(*args)


if __name__ == "__main__":
    unittest.main()
