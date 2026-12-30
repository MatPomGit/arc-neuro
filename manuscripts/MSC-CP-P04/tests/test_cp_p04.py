"""Local unit controls for the four E1.2 nominal simulation kernels."""
import sys
import unittest
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import expit
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"scripts"))
from cp_pilot import load,rng
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"analysis"))
import event_qualification as eq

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

    def test_event_log_and_mask(self):
        m=load(4); exog=m.batch_exog(12,40,2202,2001,rng)
        row=m.batch_rollout("selection","random",exog,return_observed=True)
        uniforms=np.full((12,41),.2)
        observed,test,missing,probe_missing=eq.mask_events(row["events"],row["probe"],uniforms,"none")
        features=eq.extract_features(observed,test,missing,probe_missing)
        np.testing.assert_allclose(features[:,:9],row["features"])
        self.assertEqual(features.shape,(12,11))
        observed,test,missing,probe_missing=eq.mask_events(row["events"],row["probe"],uniforms,"mnar")
        np.testing.assert_array_equal(missing,row["events"][:,:,2]==0)
        np.testing.assert_array_equal(probe_missing,row["probe"][:,1]==0)
        np.testing.assert_array_equal(np.isnan(observed),np.broadcast_to(missing[:,:,None],observed.shape))
        np.testing.assert_array_equal(np.isnan(test),np.broadcast_to(probe_missing[:,None],test.shape))
        np.testing.assert_array_equal(observed[~missing],row["events"][~missing])
        np.testing.assert_array_equal(test[~probe_missing],row["probe"][~probe_missing])
        observed,test,missing,probe_missing=eq.mask_events(row["events"],row["probe"],np.zeros_like(uniforms),"mcar30")
        features=eq.extract_features(observed,test,missing,probe_missing)
        self.assertTrue(np.isnan(features[:,:9]).all())
        np.testing.assert_array_equal(features[:,9:],np.ones((12,2)))

    def test_randomized_cohort_observed_only(self):
        n=3
        log=eq.observed_log(n*2*eq.ARM_SIZE,"transfer",2202,2020,rng,cohorts=n)
        events,probe,uniforms,arms=log
        np.testing.assert_array_equal(arms.reshape(n,-1).sum(axis=1),np.full(n,eq.ARM_SIZE))
        self.assertTrue(np.all(events[arms==0,:,1]==0))
        second=eq.observed_log(n*2*eq.ARM_SIZE,"transfer",2202,2020,rng,cohorts=n)
        for a,b in zip(log,second): np.testing.assert_array_equal(a,b)
        X,miss,testmiss,unknown=eq.features_for(log,"none")
        self.assertEqual(X.shape,(n,33))
        self.assertEqual(miss+testmiss+unknown,0)
        np.testing.assert_allclose(X[:,22:],X[:,11:22]-X[:,:11])

if __name__=="__main__":
    unittest.main()
