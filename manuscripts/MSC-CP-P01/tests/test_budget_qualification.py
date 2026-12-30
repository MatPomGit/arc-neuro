"""Tests for E1.2.8 matched scheduling and score diagnostics."""
import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"analysis"))
import budget_qualification as bq


class TestBudgetQualification(unittest.TestCase):
    def test_exact_budget_and_coupling(self):
        obs=bq.generate(bq.TRUTHS[0],450,0)
        for k,episodes in obs.items():
            self.assertEqual(sum(len(t) for t,_,_ in episodes),33)
            self.assertEqual(len(episodes),bq.DESIGNS[k][0])
        t,y,rt=obs["single_wide"][0]
        u,v,w=obs["single_short"][0]
        common=np.intersect1d(t,u)
        np.testing.assert_array_equal(y[np.searchsorted(t,common)],v[np.searchsorted(u,common)])
        np.testing.assert_array_equal(rt[np.searchsorted(t,common)],w[np.searchsorted(u,common)])
        other=bq.generate(bq.TRUTHS[0],450,0)
        for name in obs:
            for a,b in zip(obs[name],other[name]):
                for x,z in zip(a,b):
                    np.testing.assert_array_equal(x,z)

    def test_nominal_likelihood_equivalence(self):
        obs=bq.generate(bq.TRUTHS[2],452,1)["single_wide"]
        _,y,rt=obs[0]
        a,k=bq.TRUTHS[2]
        q=bq.coordinates(a,k)
        np.testing.assert_allclose(bq.parameters(q),[a,k],rtol=1e-12)
        for nodes in (81,161):
            reference=bq.model.free_loglik((y,rt,np.ones_like(y)),bq.model.B[0],bq.model.M[0],a,k,nodes)
            actual=bq.likelihood(obs,bq.model.B[0],bq.model.M[0],q,nodes)
            self.assertAlmostEqual(reference,actual,places=10)

    def test_score_dimensions_and_convergence(self):
        x=np.array([.25,.4])
        loss=lambda q: q[0]**2+3*q[1]
        np.testing.assert_allclose(bq.score(loss,x,bq.H),[.5,3],atol=1e-9)
        with self.assertRaises(ValueError):
            bq.score(loss,np.array([0.,.4]),bq.H)
        obs=bq.generate(bq.TRUTHS[3],453,2)["three_short"]
        r=bq.diagnostic(obs,bq.model.B[0],bq.model.M[0],bq.TRUTHS[3])
        self.assertEqual(len(r["gaps"]),3)
        self.assertTrue(np.all(np.isfinite(r["score"])))

    def test_summary_retains_failure_denominators(self):
        valid={"score":[1,2],"gaps":[0,0,0],"ll_gap_per_observation":0,"qualified":True}
        fit={"estimate":[.3,.05],"boundary":False}
        r=bq.summarize([{"oracle":valid,"plugin":valid,"fit":fit},
                        {"oracle":None,"plugin":None,"fit":None}], (.3,.05))
        self.assertEqual(r["oracle"]["n"],2)
        self.assertEqual(r["oracle"]["qualified"],1)
        self.assertEqual(r["estimate"]["n"],2)
        self.assertIsNone(r["oracle"]["condition"])
        np.testing.assert_allclose(r["oracle"]["opg"],[[1,2],[2,4]])


if __name__=="__main__":
    unittest.main()
