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
    def test_ddm(self):
        m=load(2)
        for v in (-1.,0.,1.):
            self.assertAlmostEqual(float(m.eventual_lower(v,1.6,.5)),float(expit(-1.6*v)))
            for z in (.25,.5,.75):
                p=m.categories(v,1.6,z)
                self.assertAlmostEqual(p.sum(),1)
                # Independent numerical integration of densities (not an independent generator).
                integral=quad(lambda t: float(m.lower(v,1.6,z,t,density=True)),1e-7,7.7,epsabs=1e-8)[0]
                self.assertAlmostEqual(integral,p[0],places=7)
        x,c=m.design(512,rng(3303,2,0,0,0))
        self.assertLessEqual(c,30)
        v,L,z=m.parameters(x,"both")
        a=m.generate(v,L,z,rng(3303,2,0,0,1))
        b=m.generate(v,L,z,rng(3303,2,0,0,1))
        for p,q in zip(a,b):
            np.testing.assert_array_equal(p,q)
        self.assertTrue(np.all((a[1]>=.3)&(a[1]<=8)))
        self.assertTrue(np.isfinite(m.log_likelihood(*a,v,L,z)))


    def test_reference_and_log_density(self):
        m=load(2)
        for v,L,z,t in ((0.,1.6,.5,.5),(2.,4.,.25,7.7),(-2.,1.2,.75,.25)):
            np.testing.assert_allclose(m.categories(v,L,z,t),m.reference_cdf(v,L,z,t,400),atol=.005)
            self.assertAlmostEqual(float(np.exp(m.log_density(v,L,z,t))),
                                   float(m.lower(v,L,z,t,density=True)),places=12)
        # Direct density underflows here; the log density remains finite.
        self.assertTrue(np.isfinite(m.log_density(1.,40.,.5,.01)))

if __name__=="__main__":
    unittest.main()
