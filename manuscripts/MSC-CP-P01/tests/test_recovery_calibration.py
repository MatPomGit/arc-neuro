"""Finite-grid calibration diagnostic controls."""
import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"analysis"))
import calibrate_recovery as rc


class TestRecoveryCalibration(unittest.TestCase):
    def test_rank_cutoff_and_minimum(self):
        self.assertEqual(rc.cutoff(np.arange(20)),19.)
        with self.assertRaises(ValueError):
            rc.cutoff(np.arange(18))
        with self.assertRaises(ValueError):
            rc.cutoff(np.r_[np.arange(19),np.nan])

    def test_grid_contains_both_prototypes(self):
        model=rc.load(1)
        for a in model.AMPLITUDES:
            truth=[a,np.log(a/.2)/model.T]
            self.assertEqual(np.isclose(rc.GRID,truth,rtol=0,atol=1e-14).all(axis=1).sum(),1)
        self.assertEqual(len(rc.GRID),len(np.unique(rc.GRID,axis=0)))

    def test_joint_support_and_coverage(self):
        fit=dict(estimate=rc.GRID[0].tolist(),boundary=True,truth_lr=4.,
                 grid_lr=[0.,4.]+[10.]*(len(rc.GRID)-2),quadrature_error_per_observation=0.)
        rows=[dict(fit=fit,truth=rc.GRID[1].tolist()),dict(fit=None,truth=rc.GRID[1].tolist())]
        summary=rc.summarize(rows,threshold=4.,nominal=3.)
        self.assertEqual(summary["n"],2)
        self.assertEqual(summary["failures"],1)
        self.assertEqual(summary["calibrated_joint_covered"],1)
        self.assertEqual(summary["nominal_joint_covered"],0)
        self.assertEqual(summary["average_set_size"],2.)


if __name__=="__main__":
    unittest.main()
