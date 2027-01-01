"""Small deterministic tests for the E1.2 planning simulation."""
import unittest
import numpy as np
from t02_existing_scales import (SCENARIOS, GROUP, I, J, setup, generate,
                                  ordinal_moments, fit_cfa, scores, omega,
                                  fit_prediction)


class SimulationTests(unittest.TestCase):
    def test_population_moments(self):
        for name in SCENARIOS:
            spec = setup(name)
            items, _, _, _ = generate(np.random.default_rng(42), 20000, spec)
            f, lam = spec[:2]
            truth = lam[I]*lam[J]*f[GROUP[I],GROUP[J]]
            r = ordinal_moments(items)
            self.assertLess(np.sqrt(np.mean((r-truth)**2)), .025)
            estimate = fit_cfa(items)
            self.assertIsNotNone(estimate)
            lhat, fhat = estimate
            self.assertLess(np.sqrt(np.mean((lhat-lam)**2)), .04)
            self.assertLess(abs(fhat[0,5]-f[0,5]), .07)
            self.assertLess(np.max(abs(omega(lhat)-omega(lam))), .07)

    def test_score_missing_and_order(self):
        item = np.tile(np.arange(1.,40.),(2,1))
        item[1,26:30] = np.nan
        x = scores(item,np.zeros((2,2)))
        self.assertEqual(x.shape,(2,7))
        self.assertAlmostEqual(x[0,4],5.5)
        self.assertTrue(np.isnan(x[1,6]))

    def test_prediction_constant_perfect(self):
        rng=np.random.default_rng(27)
        x=rng.normal(size=(500,7))
        y=x[:,4]+rng.normal(size=500)*.5
        a=fit_prediction(x[:300],x[300:],y[:300],y[300:])
        self.assertGreater(a[1],0)
        self.assertLess(a[0],a[2])

    def test_latent_signals(self):
        for name in SCENARIOS:
            _, _, b, a = generate(np.random.default_rng(31),20000,setup(name))
            self.assertLess(abs(np.corrcoef(b,a)[0,1]),.025)
            self.assertLess(abs(np.var(b)-1),.04)
            self.assertLess(abs(np.var(a)-1),.04)

    def test_generation_reproducibility(self):
        spec=setup("reference")
        a=generate(np.random.default_rng(23),100,spec)
        b=generate(np.random.default_rng(23),100,spec)
        for x,y in zip(a,b):
            np.testing.assert_array_equal(x,y)


if __name__=="__main__":
    unittest.main()
