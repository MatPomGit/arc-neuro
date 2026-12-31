"""Fixed-prototype qualification controls."""
import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"analysis"))
import prototype_qualification as p


class TestPrototypes(unittest.TestCase):
    def test_cells_and_threshold_contract(self):
        self.assertEqual(len(list(p.cells())),14)
        t,y,rt,keep=p.generate(p.BASE,0,2202,12000,5)
        b,m=p.calibration(p.BASE,6000)
        got=p.categories((t,y,rt,keep),b)
        np.testing.assert_array_equal(got,[p.model.category((a,r,k),b)
                                           for a,r,k in zip(y,rt,keep)])

    def test_filter_matches_nominal(self):
        obs=p.generate(p.BASE,0,2202,12000,5)
        b,m=p.calibration(p.BASE,6000)
        got=p.loglik(obs,p.BASE,0,b,m,161)
        ref=[p.model.free_loglik((y,r,k),b,m,.4,np.log(2)/8,161)
             for y,r,k in zip(*obs[1:])]
        np.testing.assert_allclose(got,ref,rtol=0,atol=.001)

    def test_zero_noise_and_missing_observations(self):
        cfg=dict(p.BASE,sigma=0.)
        obs=p.generate(cfg,1,2202,12001,5)
        b,m=p.calibration(cfg,6000)
        a=p.loglik(obs,cfg,1,b,m,81)
        z=p.loglik(obs,cfg,1,b,m,241)
        np.testing.assert_array_equal(a,z)
        t,y,rt,keep=obs
        hidden=np.zeros_like(keep)
        np.testing.assert_array_equal(p.loglik((t,y,rt,hidden),cfg,1,b,m,81),0.)

    def test_no_hidden_record_leakage(self):
        cfg=dict(p.BASE,mnar=True)
        t,y,rt,keep=p.generate(cfg,0,2202,12000,5)
        b,m=p.calibration(cfg,6000)
        before=p.loglik((t,y,rt,keep),cfg,0,b,m,81)
        y=y.copy();rt=rt.copy();y[~keep]=~y[~keep];rt[~keep]=123.
        after=p.loglik((t,y,rt,keep),cfg,0,b,m,81)
        np.testing.assert_array_equal(before,after)


if __name__=="__main__":
    unittest.main()

