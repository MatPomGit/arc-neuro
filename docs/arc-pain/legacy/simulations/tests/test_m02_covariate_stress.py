import unittest
from math import exp
from random import Random

import m02_covariate_stress as stress
import m02_multiseed_recovery as prior


class CovariateStressTests(unittest.TestCase):
    def test_free_scale_counterexample_all_families_and_contexts(self):
        # Distinct scale/temperature pairs; products 1.25 in both cases.
        for option in prior.design():
            for kind in prior.KINDS:
                a = stress.scaled_probability(option, kind, 1.5, 1, 1.25)
                b = stress.scaled_probability(option, kind, 1.5, 2.5, 0.5)
                self.assertAlmostEqual(a, b, places=14)
                u = prior.utility(option, kind, 1.5)
                self.assertAlmostEqual(a, 1/(1+exp(-1.25*u)), places=14)

    def test_noise_is_zero_at_zero_and_correlated_when_nonzero(self):
        options = [(2, 1, 0, 0, 1)] * 20000
        self.assertEqual(stress.measured_options(options, 0, Random(1)), options)
        measured = stress.measured_options(options, 0.4, Random(9))
        xs, ys = [o[2] for o in measured], [o[3] for o in measured]
        mx, my = sum(xs)/len(xs), sum(ys)/len(ys)
        vx, vy = sum((x-mx)**2 for x in xs), sum((y-my)**2 for y in ys)
        rho = sum((x-mx)*(y-my) for x,y in zip(xs,ys))/(vx*vy)**0.5
        self.assertAlmostEqual(rho, 0.8, delta=0.02)

    def test_reproducible_complete_ledger_and_unknown_generator(self):
        args = dict(seeds=(101, 102), repeats=(4, 8), noise_sds=(0, 0.4))
        first = stress.run(**args)
        self.assertEqual(first, stress.run(**args))
        rows, calibration = first
        self.assertEqual(len(rows), 2*2*2*6)
        for r in rows:
            self.assertEqual(r['train_choices'], 24*r['repeats_per_context'])
            self.assertEqual(r['test_choices'], 8*r['repeats_per_context'])
            self.assertGreaterEqual(r['heldout_brier'], 0)
            self.assertLessEqual(r['heldout_brier'], 1)
            if r['generator'] == 'mixture':
                self.assertIsNone(r['recovered'])
                self.assertIsNone(r['family_oracle_weight_abs_error'])
        summary, reliability = stress.summarize(rows, calibration)
        self.assertEqual(len(summary), 24)
        self.assertEqual(sum(r['trials'] for r in reliability),
                         sum(r['test_choices'] for r in rows))

    def test_ties_remain_visible(self):
        selected, ties = stress.choose([0.5, 0.5, 0.8])
        self.assertEqual(selected, 0)
        self.assertEqual(ties, [0, 1])

    def test_invalid_configuration(self):
        for args in (dict(seeds=()), dict(seeds=(1,1)), dict(repeats=(0,)),
                     dict(noise_sds=(-1,))):
            with self.assertRaises(ValueError):
                stress.run(**args)


if __name__ == '__main__':
    unittest.main()
