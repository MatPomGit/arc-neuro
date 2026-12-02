import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'analysis'))
import heterogeneity as h
import numpy as np

class HeterogeneityTests(unittest.TestCase):
    def test_seed_and_dropout(self):
        s=dict(h.scenarios()['reference'],dropout=1)
        a=h.generate(12,s,42)
        self.assertEqual(a,h.generate(12,s,42))
        self.assertTrue(all(r[1]<20 for p in a for r in p))
    def test_balanced_blocks(self):
        # Among realized opportunities no block can contain >2 of either C.
        for p in h.generate(20,h.scenarios()['reference'],42):
            for t in range(10):
                for c in (0,1):self.assertLessEqual(sum(r[1]//4==t and r[3]==c for r in p),2)
    def test_posterior_prior_and_no_leakage(self):
        z,lw=h.quadrature(5);b=np.r_[np.zeros(7),np.log([.4,.5])]
        np.testing.assert_allclose(h.posterior([],b,z,lw),np.exp(lw))
        p=h.generate(1,h.scenarios()['reference'],23)[0]
        early=[r for r in p if r[1]<20]
        changed=[r if r[1]<20 else r[:8]+(1-r[8],r[9]) for r in p]
        np.testing.assert_allclose(h.posterior(early,b,z,lw),h.posterior([r for r in changed if r[1]<20],b,z,lw))
    def test_fit_and_value(self):
        s=dict(h.scenarios()['reference'],n=40)
        b,ok,obj=h.fit(h.generate(40,s,1),5)
        self.assertTrue(ok);self.assertTrue(np.all(np.isfinite(b)));self.assertTrue(np.isfinite(obj))
        r=h.experiment(s,3,5);self.assertEqual(r['converged'],1)
        self.assertAlmostEqual(r['gain_action_reference_value'],r['hier_within_reference_value']-r['action_reference_value'])
    def test_summary(self):
        self.assertEqual(h.summary([None])['n'],0)
        self.assertAlmostEqual(h.summary([1.,3.])['mcse'],1.)

if __name__=='__main__':unittest.main()
