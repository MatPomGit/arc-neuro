import unittest
from unittest.mock import patch
import numpy as np
from scipy.optimize import approx_fprime, OptimizeResult
from h1_glmm import bootstrap, calibrate, design, fit, problem, simulate, projected_gradient
from h1_marginal import standardize
from h1_glmm_sim import replicate, summarize


class GLMMTests(unittest.TestCase):
    def setUp(self):
        self.rng = np.random.default_rng(42)
        self.a, self.p, self.c = design(40)
        self.v = np.linspace(-.7, .7, 8)
        self.sd = np.array([.8, .5, .3])
        self.beta = np.array([.8, .5, .4, -.3])
        self.offset = .4*self.p-.3*self.c+self.v
        self.y = simulate(self.rng, self.a, self.p, self.c, self.beta, self.sd, self.v)

    def test_calibration(self):
        for rd in (0., .1, -.1):
            b = calibrate(.8, .8, .3, self.offset, rd)
            self.assertAlmostEqual(standardize((.8, b), .8, .3, self.offset)[2], rd, places=10)

    def test_gradient(self):
        for slope in (True, False):
            obj = problem(self.y, self.a, self.p, self.c, slope)
            theta = np.r_[self.beta, np.log(self.sd if slope else self.sd[:2])]
            np.testing.assert_allclose(obj(theta)[1], approx_fprime(theta, lambda t: obj(t)[0], 1e-6), atol=1e-4, rtol=1e-4)

    def test_fit_and_missing(self):
        self.y[0, 0] = np.nan
        f = fit(self.y, self.a, self.p, self.c)
        self.assertTrue(np.isfinite(f.rd))
        self.assertEqual(len(f.v), 8)
        self.assertAlmostEqual(f.rd, standardize(f.beta[:2], f.sd[0], f.sd[2], f.beta[2]*self.p+f.beta[3]*self.c+f.v)[2])

    def test_bootstrap(self):
        f = fit(self.y, self.a, self.p, self.c)
        r = bootstrap(self.rng, f, self.y, self.a, self.p, self.c, reps=3)
        self.assertEqual(r['valid']+r['failed'], 3)
        self.assertLessEqual(r['reduced'], r['valid'])
        if r['ci'] is not None:
            self.assertLessEqual(*r['ci'])

    def test_simulation_report(self):
        row = replicate((20261213, 0., 40, 3))
        self.assertIsNotNone(row["rd"])
        self.assertEqual(row["valid"]+row["failed"], 3)
        report = summarize([row], 0.)
        self.assertEqual(report["converged"], 1)
        self.assertEqual(report["bootstrap_valid"]+report["bootstrap_failed"], 3)

    def test_projected_gradient(self):
        bounds = [(0., 1.), (0., 1.)]
        self.assertEqual(projected_gradient([0., 1.], [2., -2.], bounds), 0.)
        self.assertEqual(projected_gradient([0., 1.], [-2., 2.], bounds), 1.)
        self.assertEqual(projected_gradient([0., 1.], [np.nan, 0.], bounds), np.inf)

    def test_false_optimizer_success(self):
        def false_success(objective, start, **kwargs):
            return OptimizeResult(x=start, success=True, fun=objective(start)[0], message='mock')
        with patch('h1_glmm.minimize', side_effect=false_success):
            with self.assertRaisesRegex(RuntimeError, 'projected_gradient'):
                fit(self.y, self.a, self.p, self.c)

    def test_summary_failures(self):
        rows = [dict(rd=None, ci=None), dict(rd=.2, ci=None, bootstrap_error='mock'),
                dict(rd=.3, ci=[.1,.5], valid=5, failed=0)]
        r = summarize(rows, 0.)
        self.assertEqual((r['fit_failed'], r['ci_failed_after_fit'], r['bootstrap_errors']), (1,1,1))
        self.assertEqual(r['rejection_given_ci'], 1.)
        self.assertEqual(r['rejection_per_attempt'], 1/3)
        self.assertEqual(r['covered_per_attempt'], 0.)
        self.assertIsNone(summarize(rows[:2], 0.)['coverage_given_ci'])

    def test_preserve_fit_on_bootstrap_error(self):
        with patch('h1_glmm_sim.bootstrap', side_effect=RuntimeError('mock')):
            row = replicate((20261213, 0., 40, 3))
        self.assertIsNotNone(row['rd'])
        self.assertIsNone(row['ci'])
        self.assertIn('bootstrap_error', row)

    def test_invalid(self):
        self.y[0, 0] = 2
        with self.assertRaises(ValueError):
            fit(self.y, self.a, self.p, self.c)
        with self.assertRaises(ValueError):
            fit(np.ones_like(self.y), self.a, self.p, self.c)


if __name__ == '__main__':
    unittest.main()
