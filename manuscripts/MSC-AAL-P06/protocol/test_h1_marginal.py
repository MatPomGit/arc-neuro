import unittest

import numpy as np
from scipy.special import expit

from h1_marginal import marginal_probability, standardize


class MarginalTests(unittest.TestCase):
    def test_zero_variance(self):
        offset = np.array([-.3, .7])
        p0, p1, rd = standardize((.8, .5), 0., 0., offset)
        self.assertAlmostEqual(p0, expit(.8+offset).mean())
        self.assertAlmostEqual(p1, expit(1.3+offset).mean())
        self.assertAlmostEqual(rd, p1-p0)

    def test_null_without_slope(self):
        self.assertAlmostEqual(standardize((.8, 0.), 1., 0., [-.7, .5])[2], 0.)

    def test_slope_changes_marginal_target(self):
        self.assertLess(standardize((.8, 0.), 1., .7, [0.])[2], 0.)

    def test_equal_weights(self):
        self.assertAlmostEqual(marginal_probability(.8, 1., [-.7, .5]),
                               marginal_probability(.8, 1., [.5, -.7, .5, -.7]))

    def test_invalid(self):
        for sd, offset in [(-1., [0.]), (1., []), (1., [np.nan])]:
            with self.assertRaises(ValueError):
                marginal_probability(.8, sd, offset)
        with self.assertRaises(ValueError):
            standardize((.8, .5), -1., .3, [0.])


if __name__ == "__main__":
    unittest.main()
