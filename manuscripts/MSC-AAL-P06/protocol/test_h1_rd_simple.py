import unittest
import numpy as np
from scipy.stats import t
from h1_glmm import design
from h1_rd_simple import estimate
from h1_compare import replicate, metrics
from h1_glmm_sim import sample, replication_key, replicate as glmm_replicate


class SimpleTests(unittest.TestCase):
    def test_equal_bank_weights(self):
        a, _, _ = design(8)
        y = np.zeros_like(a, dtype=float)
        y[(a==1) & (np.arange(a.shape[1]) < 4)] = 1.
        y[0, 1] = np.nan
        result = estimate(y, a)
        self.assertAlmostEqual(result['p1'], .5)
        self.assertAlmostEqual(result['p0'], 0.)
        self.assertAlmostEqual(result['rd'], .5)
        self.assertIsNone(result['ci'])  # all observed outcomes constant within cells

    def test_cluster_variance_complete(self):
        a, _, _ = design(12)
        y = np.random.default_rng(42).integers(0, 2, a.shape).astype(float)
        contrasts = (y*(2*a-1)).mean(axis=1)*2
        groups = [contrasts[::2], contrasts[1::2]]
        se = np.sqrt(sum(len(z)*np.var(z, ddof=1) for z in groups))/len(a)
        r = estimate(y,a)
        self.assertAlmostEqual(r['rd'], contrasts.mean())
        self.assertAlmostEqual(r['se'], se)
        np.testing.assert_allclose(r['ci'], r['rd']+np.array([-1,1])*t.ppf(.975,10)*se)
        self.assertEqual(r, estimate(y[::-1],a[::-1]))

    def test_empty_cell(self):
        a, _, _ = design(8)
        y = np.ones_like(a,dtype=float)
        y[a[:,0]==1,0] = np.nan
        self.assertIsNone(estimate(y,a)['rd'])
        with self.assertRaises(ValueError):
            estimate(y, a+2)

    def test_paired_runner(self):
        key = replication_key(40,'MAR',1,20000)
        _, y, a, _, _ = sample(key,.1,40,'MAR')
        paired = replicate((40,'MAR',1,20000,2))
        self.assertEqual(paired['simple']['rd'],estimate(y,a)['rd'])
        self.assertEqual(paired['glmm'],glmm_replicate((key,.1,40,2),'MAR'))
        simple = metrics([paired['simple']],.1,True)
        self.assertIsNone(simple['bias_mcse'])
        self.assertNotIn('scenario_boundary',simple)

    def test_mcse(self):
        rows = [dict(rd=r,ci=[r-.1,r+.1],missing=.1) for r in (.0,.2)]
        result = metrics(rows,.1,True)
        self.assertAlmostEqual(result['bias'],0.)
        self.assertAlmostEqual(result['bias_mcse'],.1)
        self.assertAlmostEqual(result['rmse'],.1)
        self.assertAlmostEqual(result['rmse_mcse'],0.)


if __name__ == '__main__':
    unittest.main()
