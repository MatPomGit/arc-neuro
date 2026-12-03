import unittest
import numpy as np
from scipy.special import expit
from power_sensitivity import design,calibrate,counts,h1,h2
class Tests(unittest.TestCase):
    def test_balance(self):
        a,p,c=design(80); self.assertTrue(np.all(a.sum(0)==40)); self.assertTrue(np.all(a.sum(1)==4))
        for x in (0,1):
            for y in (0,1): self.assertTrue(np.all(a[:,(p==x)&(c==y)].sum(1)==1))
    def test_calibration(self): self.assertAlmostEqual(expit(calibrate(.75,0,[0])),.75)
    def test_counts(self): self.assertEqual(counts(np.array([-3,0,3,np.nan]),np.ones(4)*2)['two_sided'],.5)
    def test_repro(self): self.assertEqual(h1(np.random.default_rng(1),40,.75,.1,reps=10),h1(np.random.default_rng(1),40,.75,.1,reps=10))
    def test_h2(self): self.assertEqual(h2(np.random.default_rng(1),40,.4,.3,reps=10)['reps'],10)
    def test_bad(self):
        with self.assertRaises(ValueError): design(5)
        with self.assertRaises(ValueError): h2(np.random.default_rng(1),40,1,.3,4.2)
if __name__=='__main__': unittest.main()
