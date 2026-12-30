"""E1.2.8 controls for a complete but non-factorial ITT grid."""
import sys
import unittest
from pathlib import Path
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"analysis"))
import itt_grid_qualification as q


class TestITTGrid(unittest.TestCase):
    def test_grid_and_seeds(self):
        rows=list(q.scenarios(q.load(4)))
        self.assertEqual(len(rows),139)
        for family in q.load(4).FAMILIES:
            expected={(p["eta_s"],p["omega"]) for f,_,p in rows if f==family}
            self.assertEqual(expected,set(q.product(q.RANGES["eta_s"],q.RANGES["omega"])))
        expected={(p["tau"],p["kappa"]) for f,_,p in rows if f=="mixture"}
        self.assertEqual(expected,set(q.product(q.RANGES["tau"],q.RANGES["kappa"])))
        self.assertEqual(len({(f,tuple(sorted(p.items()))) for f,_,p in rows}),139)

    def test_mcse_and_degenerate_gate(self):
        d=np.tile([-.1,.1],100)
        result=q.summarize(d)
        self.assertAlmostEqual(result["mcse_pp"],100*np.std(d,ddof=1)/np.sqrt(200))
        self.assertEqual(result["candidate_R"],1000)
        self.assertIsNone(q.summarize(np.zeros(200))["candidate_R"])
        self.assertEqual(q.summarize(np.zeros(200),True)["candidate_R"],1000)
        with self.assertRaises(AssertionError):
            q.summarize(d,True)
        with self.assertRaises(FloatingPointError):
            q.summarize(np.ones(199))

    def test_parameter_aliases_and_structural_null(self):
        m=q.load(4)
        x=m.batch_exog(5,40,2202,4500,q.rng)
        params=dict(q.DEFAULTS,tau=.16,kappa=0.)
        a=m.batch_rollout("mixture","always",x,return_observed=True,**params)
        b=m.batch_rollout("transfer","always",x,return_observed=True,**params)
        for key in a:
            np.testing.assert_array_equal(a[key],b[key])
        a=m.batch_rollout("selection","always",x,**params)
        b=m.batch_rollout("selection","never",x,**params)
        np.testing.assert_array_equal(a["p"],b["p"])
        np.testing.assert_array_equal(a["delayed"],b["delayed"])
        zero=dict(q.DEFAULTS,alpha=0.,tau=0.,kappa=0.)
        a=m.batch_rollout("lost_practice","always",x,**zero)
        b=m.batch_rollout("lost_practice","never",x,**zero)
        np.testing.assert_array_equal(a["state"],b["state"])
        np.testing.assert_array_equal(a["delayed"],b["delayed"])


if __name__=="__main__":
    unittest.main()

