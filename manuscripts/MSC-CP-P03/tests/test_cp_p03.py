"""Local unit controls for the four E1.2 nominal simulation kernels."""
import sys
import unittest
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import expit
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"scripts"))
from cp_pilot import load,rng

class TestCP(unittest.TestCase):
    def test_dyad(self):
        m=load(3)
        u=np.zeros((30,2)); x=np.array([0.,1.])
        for delay in (0,1,3,6):
            r=np.log(4)
            matrix=m.matrix(r,delay)
            state=np.r_[x,np.zeros(2*delay)]
            seq=m.rollout(r,delay,x,u)
            for t in range(31):
                np.testing.assert_allclose((np.linalg.matrix_power(matrix,t)@state)[:2],seq[t],atol=1e-12)
            self.assertLess(np.max(np.abs(np.linalg.eigvals(matrix))),1)
        self.assertGreater(m.gain(np.log(4),0),1)
        self.assertAlmostEqual(m.gain(0,0),1)
        self.assertTrue(np.isfinite(m.rollout(np.log(4),1,x,u,True,.2)).all())


if __name__=="__main__":
    unittest.main()
