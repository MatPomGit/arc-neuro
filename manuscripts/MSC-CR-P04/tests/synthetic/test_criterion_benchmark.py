import math
from pathlib import Path
import sys
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'analysis'))
from criterion_benchmark import contrast, frame, sdt_grid, count_pmf, variance, simulate_cell, approx_power, recruitment, ALT, NULL


class CriterionTests(unittest.TestCase):
    def test_sdt_exact(self):
        rows=sdt_grid()
        self.assertEqual(len(rows),252)
        self.assertTrue(all(abs(r['marginal_dprime_b']-r['d']/math.sqrt(1+r['tau_b']**2))<1e-10 for r in rows))
        self.assertTrue(all(abs(r['marginal_dprime_k']-r['d']/math.sqrt(1+r['tau_k']**2))<1e-10 for r in rows))
        self.assertTrue(all(abs(r['delta'])<1e-12 for r in rows if r['k_offset']==0 and r['tau_b']==r['tau_k']))
        self.assertTrue(any(abs(r['delta'])>=.15 for r in rows if r['tau_b']==r['tau_k']==0))

    def test_beta_binomial_moments(self):
        for p in (.2,.6,.75):
            for rho in (0,.1,.3,.5,.8,1):
                q=count_pmf(p,rho)
                self.assertAlmostEqual(sum(q),1)
                self.assertAlmostEqual(sum(k/12*v for k,v in enumerate(q)),p)
                self.assertAlmostEqual(sum((k/12-p)**2*v for k,v in enumerate(q)),variance(p,rho))

    def test_exact_contrast_and_power(self):
        self.assertAlmostEqual(contrast(NULL),0)
        self.assertAlmostEqual(contrast(ALT),.15)
        self.assertAlmostEqual(approx_power(NULL,.5,20),.05)
        self.assertGreater(recruitment(ALT,.5)['recruited_total'],recruitment(ALT,0)['recruited_total'])

    def test_replay_small(self):
        self.assertEqual(simulate_cell(ALT,.3,20,30,7),simulate_cell(ALT,.3,20,30,7))
        self.assertEqual(simulate_cell(NULL,.3,20,30,7)['reps'],30)


if __name__=='__main__':
    unittest.main()
