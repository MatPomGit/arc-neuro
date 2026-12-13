import unittest
import numpy as np
from h1_glmm import design, problem, simulate
from h1_glmm_sim import (missingness, replication_key, replication_rng,
                         replication_indices, SEED_ROOT)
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

    def test_high_variance_empty_participant(self):
        a, p, c = design(40)
        rng = np.random.default_rng(54)
        beta, sd = np.array([.8,.5,.4,-.3]), np.array([1.5,1.,.8])
        y = simulate(rng, a, p, c, beta, sd, np.linspace(-.7,.7,8))
        y[rng.random(y.shape)<.2] = np.nan
        y[0, :] = np.nan
        fixtures = [(True,135.68567830536958,[.462486870790481,-.9478286896415785,-2.340899004563773,.9652326830773873,-7.654543593997101,1.7549380231595464,1.3026956748527905]),
                    (False,135.0861180794501,[.5866716732733618,-.4096023355748447,-2.213184480387599,1.011221830723779,-7.687314330178435,1.7941884254744425])]
        for slope, expected, gradient in fixtures:
            obj = problem(y,a,p,c,slope)
            theta = np.r_[beta,np.log(sd if slope else sd[:2])]
            value, actual = obj(theta)
            self.assertLess(abs(value-expected), 1e-6)
            np.testing.assert_allclose(actual, gradient, atol=1e-6, rtol=0)
            _, mode = obj(theta, details=True)
            self.assertEqual(mode[0], 0.)
            if slope:
                self.assertEqual(mode[len(a)+a.shape[1]], 0.)

    def test_seed_uniqueness(self):
        keys = [replication_key(n, mechanism, effect, i)
                for n in (40,80,160,320) for mechanism in (None,'MCAR','MAR','MNAR')
                for effect in (0,1) for i in range(2000)]
        self.assertEqual(len(keys), len(set(keys)))
        states = {tuple(np.random.SeedSequence(SEED_ROOT, spawn_key=key).generate_state(4))
                  for key in keys}
        self.assertEqual(len(keys), len(states))

    def test_seed_resume_and_legacy(self):
        whole = list(replication_indices(2000,0))
        self.assertEqual(whole, list(replication_indices(1000,0))+list(replication_indices(1000,1000)))
        key = replication_key(80,'MAR',1,1000)
        np.testing.assert_array_equal(replication_rng(key).random(8), replication_rng(list(key)).random(8))
        np.testing.assert_array_equal(replication_rng(20261213).random(8), np.random.default_rng(20261213).random(8))
        with self.assertRaises(ValueError):
            replication_indices(2,2**32-1)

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
