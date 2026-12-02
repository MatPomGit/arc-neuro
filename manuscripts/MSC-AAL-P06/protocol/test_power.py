import unittest
import numpy as np
from power import calibrate, h1, h2, summary
from scipy.special import expit

class PowerTests(unittest.TestCase):
    def test_calibration(self):
        self.assertAlmostEqual(expit(calibrate(.75,0)),.75)
    def test_summary(self):
        self.assertEqual(summary(0,100,2)['invalid'],2)
        self.assertEqual(summary(100,100,0)['power'],1)
    def test_reproducibility(self):
        self.assertEqual(h1(np.random.default_rng(1),40,.75,.1,10),h1(np.random.default_rng(1),40,.75,.1,10))
    def test_invalid(self):
        with self.assertRaises(ValueError): h1(np.random.default_rng(1),41,.75,.1,10)
        with self.assertRaises(ValueError): h2(np.random.default_rng(1),40,2,10)
    def test_all_missing(self):
        self.assertEqual(h1(np.random.default_rng(1),40,.75,.1,10,missing=1)['invalid'],10)

if __name__=='__main__': unittest.main()
