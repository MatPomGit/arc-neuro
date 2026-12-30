"""E1.2.6 checks for MAR, independent calibration and undefined selective risk."""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"analysis"))
import risk_qualification as rq


class TestRiskQualification(unittest.TestCase):
    def test_mar_uses_always_observed_schedule_and_arm(self):
        ep, pp = rq.mar_probabilities(2, np.array([0,1]))
        np.testing.assert_allclose(ep[:, [0,20]], [[0.,.4],[.2,.6]])
        np.testing.assert_allclose(pp,[.1,.5])
        self.assertAlmostEqual(ep.mean(),.3)
        self.assertAlmostEqual(pp.mean(),.3)
        individual, p = rq.mar_probabilities(2,None)
        np.testing.assert_allclose(individual[:,[0,20]],[[.1,.5],[.1,.5]])
        np.testing.assert_allclose(p,[.3,.3])

    def test_hidden_event_values_do_not_change_mar_features(self):
        events=np.ones((2,rq.eq.LENGTH,3))
        probe=np.ones((2,2))
        u=np.full((2,rq.eq.LENGTH+1),.9)
        u[0,30]=.3
        u[0,-1]=.1
        a=rq.masked_features((events,probe,u,None),"mar")
        events[0,30]=999
        probe[0]=999
        b=rq.masked_features((events,probe,u,None),"mar")
        np.testing.assert_array_equal(a[0],b[0])
        self.assertEqual(a[1:],b[1:])
        self.assertEqual(a[1],1/80)
        self.assertEqual(a[2],.5)

    def test_unknown_mix_reproduces_component_features(self):
        events=np.ones((3,rq.eq.LENGTH,3))
        probe=np.ones((3,2))
        u=np.full((3,rq.eq.LENGTH+1),.25)
        scenario=rq.masked_features((events,probe,u,None),"unknown_mix",np.arange(3))
        for i, mechanism in enumerate(("mcar30","mar","mnar")):
            expected=rq.masked_features((events[i:i+1],probe[i:i+1],u[i:i+1],None),mechanism)
            np.testing.assert_array_equal(scenario[0][i],expected[0][0])

    def test_no_acceptance_never_means_zero_error_risk(self):
        r=rq.metrics(np.array([0,1]),np.array([False,False]),np.array([0,1]))
        self.assertEqual(r["accepted"],0)
        self.assertIsNone(r["selective_risk"])
        self.assertIsNone(r["selective_risk_ci95"])
        self.assertGreater(r["coverage_ci95"][1],0)
        self.assertIsNone(rq.error_upper(0,0,.05))
        self.assertGreater(rq.error_upper(0,20,.05),0)
        self.assertEqual(rq.error_upper(20,20,.05),1)

    def test_finite_grid_multiplicity_and_frozen_rule(self):
        y=np.repeat(np.arange(len(rq.FAMILIES)),40)
        x=np.column_stack((10*y+np.tile(np.linspace(-.1,.1,40),len(rq.FAMILIES)),np.zeros(len(y))))
        fit=rq.tq.NominalCentroid(x,y,x)
        a=rq.calibrate(fit,x,y)
        self.assertIsNotNone(a["chosen_margin"])
        chosen=[v for v in a["candidates"] if v["margin"]==a["chosen_margin"]][0]
        self.assertEqual(chosen["accepted"],max(v["accepted"] for v in a["candidates"] if v["eligible"]))
        self.assertAlmostEqual(chosen["upper"],rq.error_upper(chosen["errors"],chosen["accepted"],.05/len(rq.MARGINS)))
        bad=rq.calibrate(fit,x,(y+1)%len(rq.FAMILIES))
        self.assertIsNone(bad["chosen_margin"])
        b=rq.decision(fit,x,a["radius"],a["chosen_margin"])
        self.assertEqual(int(b[1].sum()),chosen["accepted"])
        self.assertEqual(a,rq.calibrate(fit,x,y))

    def test_unlabeled_metrics_do_not_invent_truth(self):
        r=rq.metrics(np.array([0,1]),np.array([True,False]))
        self.assertNotIn("forced_accuracy",r)
        self.assertNotIn("selective_risk",r)


if __name__=="__main__":
    unittest.main()
