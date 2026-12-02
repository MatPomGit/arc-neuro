import unittest
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "analysis"))
from eeg_recovery import fit_clock,window_quality,neural_distance,recovery,log_band_power

class Regression(unittest.TestCase):
    def test_r01_nonfinite_epsilon(self):
        for v in [np.inf,np.nan,0,-1]:
            with self.subTest(v=v), self.assertRaises(ValueError):
                neural_distance([1],[[0]]*3,[True],epsilon=v,min_features=1)
    def test_r02_zero_coverage(self):
        with self.assertRaises(ValueError): window_quality([0,1],[[0],[1]],0,2,min_coverage=0)
    def test_r03_flatline(self):
        self.assertFalse(window_quality(np.arange(100),np.zeros((100,1)),0,100)[0])
    def test_r04_bad_anchor(self):
        with self.assertRaises(ValueError): fit_clock([0,1,2,3],[0,1,2.1,3])
    def test_r05_impossible_run(self):
        with self.assertRaises(ValueError): self.r([2,3,4],[2,2,2],consecutive=4)
    def test_r06_fixed_mask(self):
        ref=[[-1,-1],[0,0],[1,1]]
        self.assertTrue(np.isnan(neural_distance([1,1],ref,[True,False],epsilon=.1,min_features=1)))
        self.assertTrue(np.isfinite(neural_distance([1,1],ref,[True,False],epsilon=.1,min_features=1,feature_mask=[True,False])))
    def r(self,t,d,consecutive=2,**kw):
        return recovery(t,d,monitoring_ms=0,duration_ms=2,stride_ms=1,horizon_ms=4,threshold=1,consecutive=consecutive,**kw)
    def test_r07_censor_both(self):
        r=self.r([2,3,4],[2,2,.5]); self.assertEqual((r.status,r.censor_ms,r.onset_censor_ms),('right_censored',4,3))
    def test_r09_parameter_type(self):
        with self.assertRaises(ValueError): self.r([2,3],[1,1],consecutive=1.5)
        with self.assertRaises(ValueError): self.r([2,3],[1,1],telemetry_complete='false')
        with self.assertRaises(ValueError): window_quality([0,1],[[0],[1]],0,2,amplitude_uv=np.nan)
        with self.assertRaises(ValueError): neural_distance([1],[[0]]*3,[1],epsilon=.1,min_features=1)
    def spectral(self,ids,x,flags=(True,),bands=((8,13),(15,30))):
        return log_band_power(ids,x,0,512,fs_hz=256,bands_hz=bands,artifact_free=flags,power_floor=1e-12)
    def test_r08_psd_known_tone(self):
        ids=np.arange(512); x=(10*np.sin(2*np.pi*10*ids/256))[:,None]
        p,q=self.spectral(ids,x); self.assertTrue(q[0]); self.assertAlmostEqual(np.exp(p[0,0]),50,delta=.05); self.assertLess(np.exp(p[0,1]),.01)
    def test_r08_gap_no_interpolation(self):
        ids=np.delete(np.arange(512),100); x=np.sin(2*np.pi*10*ids/256)[:,None]
        p,q=self.spectral(ids,x); self.assertFalse(q[0]); self.assertTrue(np.isnan(p).all())
    def test_r08_external_artifact(self):
        ids=np.arange(512); x=np.sin(2*np.pi*10*ids/256)[:,None]
        p,q=self.spectral(ids,x,(False,)); self.assertFalse(q[0]); self.assertTrue(np.isnan(p).all())
    def test_r08_order_invariance(self):
        ids=np.arange(512); x=np.sin(2*np.pi*10*ids/256)[:,None]
        a,_=self.spectral(ids,x); b,_=self.spectral(ids[::-1],x[::-1]); np.testing.assert_array_equal(a,b)
    def test_r08_invalid_bands(self):
        ids=np.arange(512); x=np.sin(2*np.pi*10*ids/256)[:,None]
        for band in [(30,15),(0,129),(10.01,10.02)]:
            with self.subTest(band=band),self.assertRaises(ValueError): self.spectral(ids,x,bands=(band,))
