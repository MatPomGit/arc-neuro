import unittest
import numpy as np
from h1_glmm import design
from h1_rd_simple import estimate
from h1_mnar import sensitivity
from h1_rd_extended import parameters, replicate, PROFILES, EFFECTS
from h1_marginal import standardize


class SensitivityTests(unittest.TestCase):
    def test_bounds_and_anchor(self):
        a, _, _ = design(40)
        y = np.random.default_rng(42).integers(0,2,a.shape).astype(float)
        complete = estimate(y,a)['rd']
        y[np.random.default_rng(43).random(y.shape)<.2] = np.nan
        s = sensitivity(y,a)
        self.assertLessEqual(s['bounds'][0],complete)
        self.assertGreaterEqual(s['bounds'][1],complete)
        self.assertAlmostEqual(s['rd_path'][0],estimate(y,a)['rd'])
        self.assertTrue(np.all(np.diff(s['rd_path'])<=1e-14))
        self.assertGreaterEqual(s['rd_path'][-1],s['bounds'][0]-1e-14)

    def test_known_tipping(self):
        a = np.array([[0]]*10+[[1]]*10)
        y = np.array([1]*2+[0]*3+[np.nan]*5+[1]*3+[0]*2+[np.nan]*5)[:,None]
        s = sensitivity(y,a)
        self.assertEqual(s['status'],'crossing')
        self.assertGreater(s['tipping'],0)
        from scipy.special import expit, logit
        d = s['tipping']
        self.assertAlmostEqual(.1+.5*(expit(logit(.6)-d)-expit(logit(.4)+d)),0.)

    def test_empty_and_endpoints(self):
        a = np.array([[0],[0],[1],[1]])
        y = np.array([[0.],[np.nan],[1.],[np.nan]])
        s = sensitivity(y,a)
        self.assertEqual(s['rd_path'],[1.]*len(s['shifts']))
        self.assertEqual(s['bounds'],[0.,1.])
        self.assertEqual(s['status'],'no_crossing_in_range')
        y[0]=np.nan
        self.assertEqual(sensitivity(y,a)['status'],'empty_observed_cell')
        self.assertIsNone(sensitivity(y,a)['rd_path'])

    def test_numerical_zero(self):
        a = np.array([[0]]*3+[[1]]*7)
        y = np.array([1,0,0,1,1,0,0,0,0,np.nan])[:,None]
        s = sensitivity(y,a)
        self.assertEqual(s['rd_path'][0],0.)
        self.assertEqual(s['status'],'nonpositive_at_zero')
        self.assertEqual(s['tipping'],0.)
        a = np.vstack((np.tile([0,1,0,1],(7,1)),np.tile([1,0,1,0],(3,1))))
        rng = np.random.default_rng(42)
        for _ in range(476):
            y = rng.integers(0,2,a.shape).astype(float)
            y[rng.random(y.shape)<.1] = np.nan
        self.assertEqual(sensitivity(y,a)['bounds'][0],0.)

    def test_short_shift_range(self):
        a = np.array([[0]]*10+[[1]]*10)
        y = np.array([1]*2+[0]*3+[np.nan]*5+[1]*3+[0]*2+[np.nan]*5)[:,None]
        s = sensitivity(y,a,max_shift=.1)
        self.assertEqual(s['shifts'],[0.,.1])
        self.assertEqual(s['status'],'no_crossing_in_range')
        self.assertTrue(all(x>0 for x in s['rd_path']))
        endpoint = sensitivity(y,a)['tipping']
        s = sensitivity(y,a,max_shift=endpoint)
        self.assertEqual(s['status'],'crossing')
        self.assertAlmostEqual(s['tipping'],endpoint)
        self.assertEqual(s['rd_path'][-1],0.)

    def test_calibration(self):
        _, p, c = design(4)
        offset = .4*p-.3*c+np.linspace(-.7,.7,8)
        for i, profile in enumerate(PROFILES):
            for j, rd in enumerate(EFFECTS):
                base, _, actual = standardize(parameters(i,j)[:2],.8,.3,offset)
                self.assertAlmostEqual(base,profile[0],places=10)
                self.assertAlmostEqual(actual,rd,places=10)
        self.assertEqual(replicate((40,3,1,7)),replicate((40,3,1,7)))


if __name__ == '__main__':
    unittest.main()
