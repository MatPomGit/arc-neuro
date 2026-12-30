"""E1.2.4 off-prototype and channel controls."""
import sys
import unittest
from pathlib import Path
import numpy as np
from scipy.special import expit

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"analysis"))
import recovery_sensitivity as rs


class TestRecoverySensitivity(unittest.TestCase):
    def test_grid_off_prototypes_and_independent_calibration(self):
        model=rs.load(1)
        for truth in rs.TRUTHS:
            self.assertEqual(np.isclose(rs.GRID,truth,rtol=0,atol=1e-14).all(axis=1).sum(),1)
        self.assertGreater(len(rs.GRID),64)
        self.assertEqual(rs.fresh_calibration(model,0,0,0),rs.fresh_calibration(model,0,0,0))
        self.assertNotEqual(rs.fresh_calibration(model,0,0,0),rs.fresh_calibration(model,1,0,0))
        self.assertNotEqual(rs.fresh_calibration(model,0,0,0),rs.fresh_calibration(model,0,0,1))

    def test_generator_replay_and_off_prototype(self):
        model=rs.load(1)
        a=rs.synthetic(model,0,2202,0,rs.TRUTHS[0])
        b=rs.synthetic(model,0,2202,0,rs.TRUTHS[0])
        for x,y in zip(a,b):
            np.testing.assert_array_equal(x,y)
        self.assertTrue(np.all(np.isnan(a[1][~a[0]])))
        self.assertTrue(a[2].all())

    def test_accuracy_likelihood_excludes_rt_and_missing(self):
        model=rs.load(1);b=model.B[0]
        mod=model.model(0,81)
        obs=model.episode(0,2202,120000,rs.rng)
        self.assertEqual(rs.accuracy_likelihood(obs,b,mod),
                         rs.accuracy_likelihood((obs[0],np.full_like(obs[1],999.),obs[2]),b,mod))
        y=np.array([True,False]);rt=np.array([np.nan,np.nan])
        self.assertAlmostEqual(rs.accuracy_likelihood((y,rt,np.array([True,False])),b,mod),
                               np.log(expit(b-mod[0])))
        self.assertEqual(rs.accuracy_likelihood((y,rt,np.zeros_like(y)),b,mod),0.)

    def test_failed_rows_remain_denominator(self):
        row={"truth":[.3,.05],"fit":None}
        result=rs.recovery_summary([row])
        self.assertEqual(result["n"],1)
        self.assertEqual(result["failures"],1)
        self.assertEqual(result["calibrated_covered"],0)


if __name__=="__main__":
    unittest.main()
