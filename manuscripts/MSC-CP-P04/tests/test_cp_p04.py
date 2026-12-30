"""Local unit controls for the four E1.2 nominal simulation kernels."""
import sys
import unittest
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import expit
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"scripts"))
from cp_pilot import load,rng

class TestCP(unittest.TestCase):
    def test_policy(self):
        m=load(4)
        exog=m.draws(4,0,rng)
        baseline=m.rollout("selection","never",exog)
        self.assertEqual(baseline["uptake"],0)
        for family in m.FAMILIES:
            for policy in m.POLICIES:
                row=m.rollout(family,policy,exog)
                self.assertTrue(np.all((row["states"]>=0)&(row["states"]<=1)))
                if family=="selection":
                    np.testing.assert_array_equal(row["states"],baseline["states"])
                    self.assertEqual(row["probability"],baseline["probability"])
                np.testing.assert_array_equal(row["states"],m.rollout(family,policy,exog)["states"])


    def test_batched_structural_null(self):
        m=load(4)
        exog=m.batch_exog(12,40,2202,90,rng)
        a=m.batch_rollout("selection","always",exog,heterogeneity=.5)
        b=m.batch_rollout("selection","never",exog,heterogeneity=.5)
        np.testing.assert_array_equal(a["p"],b["p"])
        np.testing.assert_array_equal(a["delayed"],b["delayed"])
        self.assertEqual(a["features"].shape,(12,9))
        # Never includes no usage by design, even with heterogeneous agents.
        self.assertTrue(np.all(b["features"][:,1]==0))

    def test_observed_only_missingness(self):
        m=load(4);exog=m.batch_exog(12,40,2202,2000,rng)
        row=m.batch_rollout("selection","random",exog)
        x,mask=m.observed_features(row,exog,2202,2000,rng,"mcar30")
        self.assertTrue(np.array_equal(np.isnan(x),mask))
        np.testing.assert_array_equal(x[~mask],row["features"][~mask])
        self.assertEqual(x.shape,(12,9))

if __name__=="__main__":
    unittest.main()
