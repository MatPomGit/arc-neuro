"""Continuous-profile tests: optimizer, bounds, and structural control."""
import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"analysis"))
import profile_recovery as p


class TestProfileRecovery(unittest.TestCase):
    def test_continuous_nuisance_optimizer(self):
        val, point = p.profile(lambda q: (q[0]-.38)**2+(q[1]+1.234567)**2, 0, .6)
        self.assertAlmostEqual(point[1], -1.234567, places=5)
        self.assertAlmostEqual(val, (.6-.38)**2, places=8)

    def test_boundary_and_flat_optimum(self):
        val, arg = p.optimum_1d(lambda x: (x+1)**2,(0,2))
        self.assertEqual(arg, 0)
        self.assertEqual(val, 1)
        self.assertEqual(p.optimum_1d(lambda x: 2., (0.,2.))[0], 2.)

    def test_degenerate_zero_noise_and_amplitude(self):
        model = p.load(1)
        obs = p.synthetic(model,210,2202,0,p.TRUTHS[0])
        b,m=model.B[0],model.M[0]
        rates = (.005,.05,.3,1.)
        null = [model.free_loglik(obs,b,m,0,k,sigma=0) for k in rates]
        np.testing.assert_array_equal(null, np.repeat(null[0],4))
        noisy = [model.free_loglik(obs,b,m,0,k) for k in rates]
        self.assertGreater(np.ptp(noisy),1.e-6)

    def test_seed_replay(self):
        model=p.load(1)
        obs=p.synthetic(model,200,3303,0,p.TRUTHS[0])
        for a,b in zip(obs,p.synthetic(model,200,3303,0,p.TRUTHS[0])):
            np.testing.assert_array_equal(a,b)


if __name__=="__main__":
    unittest.main()
