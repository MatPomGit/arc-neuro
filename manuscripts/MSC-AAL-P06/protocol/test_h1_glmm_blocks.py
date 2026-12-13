import unittest
import numpy as np
from h1_glmm import design, problem, simulate
from h1_glmm_sim import missingness
from h1_glmm_missing import report


class BlockTests(unittest.TestCase):
    def test_dense_reference(self):
        a, p, c = design(40)
        rng = np.random.default_rng(20261253)
        beta, sd = np.array([.8,.5,.4,-.3]), np.array([.8,.5,.3])
        y = simulate(rng, a, p, c, beta, sd, np.linspace(-.7,.7,8))
        y[rng.random(y.shape)<.1] = np.nan
        fixtures = [(True,166.11202515602218,[2.278920260750769,.8826249724284978,-4.366341841910917,-2.4123768206950036,-5.22898104249753,-1.8080791398360745,-.2391507412508429]),
                    (False,166.25075395769272,[2.413996022795782,1.2067559774588623,-4.277029381651724,-2.329152056065359,-5.694755848400547,-1.80546520901059])]
        for slope, expected, gradient in fixtures:
            value, actual = problem(y,a,p,c,slope)(np.r_[beta,np.log(sd if slope else sd[:2])])
            self.assertAlmostEqual(value, expected, places=8)
            np.testing.assert_allclose(actual, gradient, atol=1e-8, rtol=0)

    def test_missing_mechanisms(self):
        a, _, c = design(10000)
        y = np.random.default_rng(42).integers(0,2,a.shape).astype(float)
        for mechanism in ('MCAR','MAR','MNAR'):
            observed = missingness(np.random.default_rng(43),y,a,c,mechanism)
            mask = np.isnan(observed)
            self.assertLess(abs(mask.mean()-.1),.01)
            np.testing.assert_array_equal(observed[~mask],y[~mask])
            if mechanism != 'MCAR':
                self.assertGreater(mask[a==1].mean(),mask[a==0].mean())
            if mechanism == 'MNAR':
                self.assertGreater(mask[y==0].mean(),mask[y==1].mean())
        with self.assertRaises(ValueError):
            missingness(np.random.default_rng(43),y,a,c,'unknown')

    def test_wilson_boundary(self):
        row = dict(rd=0.,ci=[-.1,.1],missing=.1,sd=[1.,.01,0.])
        result = report([row],0.)
        self.assertEqual(result['rejection_given_ci_mcse'],0.)
        self.assertGreater(result['rejection_given_ci_wilson95'][1],0.)
        self.assertEqual(result['scenario_boundary'],1)


if __name__ == '__main__':
    unittest.main()
