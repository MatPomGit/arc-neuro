"""Fixed nominal transport checks; development/pilot streams only."""
import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"analysis"))
import transport_qualification as tq


class TestTransport(unittest.TestCase):
    def test_fixed_fit_and_abstention(self):
        y=np.repeat(np.arange(len(tq.FAMILIES)),4)
        x=np.column_stack((10*y+np.tile([-.1,0.,.1,.2],len(tq.FAMILIES)),np.zeros(len(y))))
        fit=tq.NominalCentroid(x,y,x.copy())
        before=[v.copy() for v in (fit.mean,fit.scale,fit.centroids)]
        fixed_thresholds=(fit.radius,fit.margin_floor)
        np.testing.assert_array_equal(fit.active,[True,False])
        forced,accepted,far,close,informative=fit.predict(np.array([[1000,0],[np.nan,1],[0.05,999]]))
        self.assertTrue(far[0])
        self.assertFalse(accepted[0])
        self.assertFalse(informative[1])
        self.assertFalse(accepted[1])
        self.assertEqual(forced[2],0)
        self.assertTrue(accepted[2])
        for a,b in zip(before,(fit.mean,fit.scale,fit.centroids)):
            np.testing.assert_array_equal(a,b)
        self.assertEqual(fixed_thresholds,(fit.radius,fit.margin_floor))
        unlabeled=tq.report(fit,np.array([[1000,0],[0.05,0]]))
        self.assertNotIn("forced_accuracy",unlabeled)
        self.assertNotIn("compatible_labels",unlabeled)
        alias=tq.report(fit,np.array([[1000,0],[0.05,0]]),compatible=(tq.FAMILIES[0],tq.FAMILIES[1]))
        self.assertEqual(alias["compatible_accepted"],1)
        self.assertNotIn("forced_accuracy",alias)

    def test_late_dropout_masks_entire_suffix_and_probe(self):
        events=np.ones((2,tq.eq.LENGTH,3))
        events[0,tq.eq.LENGTH//2:]=100. # hidden values must not enter observed features
        probe=np.array([[100.,1.],[2.,0.]])
        uniforms=np.full((2,tq.eq.LENGTH+1),.9); uniforms[0,-1]=.1
        x,event_missing,probe_missing,unknown=tq.features((events,probe,uniforms,None),"late_dropout")
        self.assertEqual(event_missing,.25)
        self.assertEqual(probe_missing,.5)
        np.testing.assert_array_equal(x[0,:4],np.ones(4))
        np.testing.assert_array_equal(np.isnan(x[0]),[False,False,False,False,True,False,True,True,True,False,False])
        np.testing.assert_array_equal(x[:,9:],[[.5,1.],[0,0]])
        self.assertEqual(unknown,4/22)
        self.assertEqual(events[0,-1,0],100.)
        self.assertEqual(probe[0,0],100.)

    def test_boundary_aliases_and_randomized_observed_arms(self):
        rng=tq.eq.cp_pilot.rng
        for carrier,params,compatible,alias in tq.UNLABELED.values():
            if alias is None: continue
            with self.subTest(carrier=carrier):
                a=tq.observed_log(80,carrier,2202,1780,rng,cohorts=2,params=params)
                b=tq.observed_log(80,alias,2202,1780,rng,cohorts=2)
                for u,v in zip(a,b):
                    np.testing.assert_array_equal(u,v)
                np.testing.assert_array_equal(a[3].reshape(2,40).sum(1),[20,20])
                self.assertTrue(np.all(a[0][a[3]==0,:,1]==0))


if __name__=="__main__":
    unittest.main()
