import unittest
from dataclasses import FrozenInstanceError
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "analysis"))
from eeg_recovery import window_quality, log_band_power, FrozenDistance, recovery, fit_clock, validate_clock

class E5Findings(unittest.TestCase):
    def test_r10_single_spike(self):
        x=np.zeros((512,1)); x[255]=100
        self.assertFalse(window_quality(np.arange(512),x,0,512)[0])
        p,q=log_band_power(np.arange(512),x,0,512,fs_hz=256,bands_hz=((8,13),),artifact_free=[True],power_floor=1e-12)
        self.assertFalse(q[0]); self.assertTrue(np.isnan(p).all())
    def test_r10_order_and_threshold(self):
        x=np.zeros((100,1)); x[:5]=1
        self.assertTrue(window_quality(np.arange(100),x,0,100)[0])
        self.assertTrue(window_quality(np.arange(100)[::-1],x[::-1],0,100)[0])
        x[4]=0; self.assertFalse(window_quality(np.arange(100),x,0,100)[0])
    def test_r10_invalid_threshold(self):
        for v in (0,1,np.nan,True):
            with self.subTest(v=v), self.assertRaises(ValueError):
                window_quality([0,1],[[0],[1]],0,2,max_repeat_fraction=v)
    def test_r11_fixed_mask_and_copy(self):
        ref=np.array([[-1,-1],[0,0],[1,1]],float); mask=np.array([True,False])
        model=FrozenDistance(ref,epsilon=.1,min_features=1,feature_mask=mask)
        ref[:]=99; mask[:]=False
        np.testing.assert_array_equal(model.series([[0,99],[0,0]],[[True,False],[True,True]]),[0,0])
        with self.assertRaises(FrozenInstanceError): model.feature_mask=(False,True)
        with self.assertRaises(TypeError): model.series([[0,0]],[[True,True]],feature_mask=[False,True])
    def test_r11_invalid_required_feature(self):
        model=FrozenDistance([[-1,-1],[0,0],[1,1]],epsilon=.1,min_features=2)
        d=model.series([[0,0],[0,0]],[[True,False],[True,True]])
        self.assertTrue(np.isnan(d[0])); self.assertEqual(d[1],0)
        r=model.estimate_recovery([2,3],[[0,0],[0,0]],[[True,False],[True,True]],monitoring_ms=0,duration_ms=2,stride_ms=1,horizon_ms=3,threshold=1,consecutive=2)
        self.assertEqual(r.status,'invalid_incomplete')
    def test_r11_invalid_calibration(self):
        with self.assertRaises(ValueError): FrozenDistance([[0],[np.nan],[1]],epsilon=.1,min_features=1)
    def test_r12_disjoint_windows(self):
        with self.assertRaises(ValueError): recovery([2,5],[0,0],monitoring_ms=0,duration_ms=2,stride_ms=3,horizon_ms=5,threshold=1,consecutive=2)
    def test_r12_touching_windows(self):
        r=recovery([2,4],[0,0],monitoring_ms=0,duration_ms=2,stride_ms=2,horizon_ms=4,threshold=1,consecutive=2)
        self.assertEqual((r.status,r.onset_ms,r.confirmation_ms),('observed',2,4))
    def test_r13_independent_offset(self):
        t=np.arange(5,dtype=float); s,o=fit_clock(t+.08,t)
        with self.assertRaises(ValueError): validate_clock(s,o,t+.5,t+.5)
        s,o=fit_clock(t,t); self.assertLess(validate_clock(s,o,t+.5,t+.5),1e-10)
    def test_r13_bad_reference(self):
        with self.assertRaises(ValueError): validate_clock(1,0,[0,0],[0,1])
