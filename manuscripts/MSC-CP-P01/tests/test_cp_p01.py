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
    def test_seed(self):
        self.assertEqual(rng(3303,1,0,0,0).random(),rng(3303,1,0,0,0).random())
        self.assertNotEqual(rng(3303,1,0,0,0).random(),rng(2202,1,0,0,0).random())
        with self.assertRaises(ValueError):
            rng(4404,1,0,0,0)

    def test_ou(self):
        m=load(1)
        self.assertAlmostEqual(m.transition(0,.5,.1)[1],.005)
        for j,a in enumerate(m.AMPLITUDES):
            self.assertAlmostEqual(a*np.exp(-np.log(a/.2)),.2)
            x=m.episode(j,3303,0,rng,mcar=0)
            y=m.episode(j,3303,0,rng,mcar=0)
            for p,q in zip(x,y):
                np.testing.assert_array_equal(p,q)
            self.assertTrue(np.all(x[2]))
            self.assertTrue(np.all(np.isnan(x[1][~x[0]])))
            self.assertEqual(m.category(m.episode(j,3303,0,rng,mcar=1),m.B[0]),10)
        b,mean=m.calibration(rng)
        self.assertTrue(np.isfinite(m.likelihood(x,b[0],mean[0],m.model(1,161))))


    def test_quadrature_and_missing(self):
        m=load(1)
        b,mean=m.calibration(rng)
        for label in (0,1):
            obs=m.episode(label,2202,2050,rng,mnar=True)
            a=m.likelihood(obs,b[0],mean[0],m.model(label,81),mnar=True)
            c=m.likelihood(obs,b[0],mean[0],m.model(label,161),mnar=True)
            self.assertLess(abs(a-c)/len(m.TIMES),.001)
            self.assertTrue(np.isfinite(a))

    def test_free_residual_control(self):
        m=load(1);b,mean=m.calibration(rng)
        obs=m.episode(1,2202,67000,rng)
        k=np.log(.8/.2)/m.T
        a=m.free_loglik(obs,b[0],mean[0],.8,k,161)
        ref=m.likelihood(obs,b[0],mean[0],m.model(1,161))
        self.assertLess(abs(a-ref)/len(m.TIMES),.001)
        self.assertEqual(m.free_loglik(obs,b[0],mean[0],0,.01,sigma=0),
                         m.free_loglik(obs,b[0],mean[0],0,1.,sigma=0))
        self.assertNotEqual(m.free_loglik(obs,b[0],mean[0],0,.01),
                            m.free_loglik(obs,b[0],mean[0],0,1.))

if __name__=="__main__":
    unittest.main()
