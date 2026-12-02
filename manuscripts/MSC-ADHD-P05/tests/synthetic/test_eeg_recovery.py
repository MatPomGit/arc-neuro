import unittest
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "analysis"))
from eeg_recovery import fit_clock, window_quality, neural_distance, recovery

class TestEEG(unittest.TestCase):
    def test_clock_exact(self):
        a=np.arange(0,120,2.); e=.08+1.0001*a
        s,o=fit_clock(a[::2],e[::2]); np.testing.assert_allclose(s*e[1::2]+o,a[1::2],atol=1e-10)
    def test_clock_jitter(self):
        rng=np.random.default_rng(20261202)
        a=np.arange(0,120,2.); e=.08+1.0001*a+rng.normal(0,.002,len(a))
        s,o=fit_clock(a[::2],e[::2]); self.assertLess(np.quantile(abs(s*e[1::2]+o-a[1::2]),.95),.01)
    def test_clock_reboot(self):
        with self.assertRaises(ValueError): fit_clock([0,1,2],[0,1,0])
    def test_clock_duplicate(self):
        with self.assertRaises(ValueError): fit_clock([0,1,1],[0,1,2])
    def test_missing(self):
        ids=np.delete(np.arange(100),np.arange(6)); self.assertFalse(window_quality(ids,np.zeros((94,1)),0,100)[0])
    def test_artifact_boundary(self):
        x=np.tile(np.arange(100.)[:,None],(1,2)); x[:6,0]=200; x[:5,1]=200
        np.testing.assert_array_equal(window_quality(np.arange(100),x,0,100),[False,True])
    def test_nan_quality(self):
        x=np.zeros((100,1)); x[:6]=np.nan; self.assertFalse(window_quality(np.arange(100),x,0,100)[0])
    def test_duplicate_samples(self):
        with self.assertRaises(ValueError): window_quality([0,0],[[0],[0]],0,2)
    def test_end_excluded(self):
        self.assertTrue(window_quality([0,1,2],[[0],[1],[999]],0,2)[0])
    def test_distance(self):
        ref=[[-1,-1],[0,0],[1,1]]; self.assertAlmostEqual(neural_distance([1,1],ref,[True,True],epsilon=.1,min_features=2),1/1.5826)
    def test_insufficient_features(self):
        self.assertTrue(np.isnan(neural_distance([0,0],[[0,0]]*3,[True,False],epsilon=.1,min_features=2)))
    def test_zero_mad(self):
        self.assertAlmostEqual(neural_distance([.2],[[0]]*3,[True],epsilon=.1,min_features=1),2.)
    def r(self,t,d,**kw):
        return recovery(t,d,monitoring_ms=1000,duration_ms=2000,stride_ms=1000,horizon_ms=6000,threshold=1.,consecutive=2,**kw)
    def test_confirmation(self):
        r=self.r([3000,4000,5000],[2.,1.,.5]); self.assertEqual((r.status,r.onset_ms,r.confirmation_ms),('observed',3000,4000))
    def test_gap(self):
        self.assertEqual(self.r([3000,5000,6000],[.5,.5,.5]).status,'invalid_earlier_gap')
    def test_nan_gap(self):
        self.assertEqual(self.r([3000,4000,5000,6000,7000],[.5,np.nan,.5,2.,2.]).status,'invalid_incomplete')
    def test_censor(self):
        r=self.r([3000,4000,5000,6000,7000],[2]*5); self.assertEqual((r.status,r.censor_ms),('right_censored',6000))
    def test_no_data(self):
        for t in ([], (), np.array([],dtype=int), np.array([],dtype=float)):
            with self.subTest(t=t):
                r=self.r(t,[])
                self.assertEqual(r.status,'invalid_incomplete')
                self.assertIsNone(r.onset_ms)
                self.assertIsNone(r.confirmation_ms)
                self.assertIsNone(r.censor_ms)
                self.assertIsNone(r.onset_censor_ms)
    def test_empty_telemetry_precedence(self):
        self.assertEqual(self.r([],[],telemetry_complete=False).status,'invalid_telemetry')
    def test_nonempty_float_end_rejected(self):
        with self.assertRaises(ValueError): self.r([3000.,4000.],[.5,.5])
    def test_empty_mismatched_shapes_rejected(self):
        with self.assertRaises(ValueError): self.r([], [1.])
        with self.assertRaises(ValueError): self.r(np.empty((0,1)), [])
    def test_pre_monitoring(self):
        with self.assertRaises(ValueError): self.r([2000,3000],[.5,.5])
    def test_irregular_grid(self):
        with self.assertRaises(ValueError): self.r([3000,4100],[.5,.5])
    def test_duplicate_end(self):
        with self.assertRaises(ValueError): self.r([3000,3000],[.5,.5])
    def test_incomplete_telemetry(self):
        self.assertEqual(self.r([3000,4000],[.5,.5],telemetry_complete=False).status,'invalid_telemetry')

if __name__=='__main__': unittest.main(verbosity=2)
