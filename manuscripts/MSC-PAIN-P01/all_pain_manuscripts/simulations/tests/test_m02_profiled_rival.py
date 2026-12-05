"""Regression checks for exploratory, finite-grid M02 expected-KL audit."""
import unittest
from m02_profiled_rival_audit import audit, probability, profile_rival


class ProfiledRivalAuditTests(unittest.TestCase):
    def test_confounded_cues_remain_exactly_indistinguishable(self):
        result = audit()["designs"]["confounded_uncertainty_equals_loss"]
        self.assertEqual(
            result["generators"]["uncertainty"]["rivals"]["backlash"]["expected_kl_nats_per_choice"], 0
        )
        self.assertEqual(
            result["out_of_family_probability_mixture"]["minimum_grid_gap_nats_per_choice"], 0
        )

    def test_absent_deservingness_remains_unidentifiable(self):
        result = audit()["designs"]["no_deservingness_cue"]
        self.assertEqual(result["generators"]["desert"]["rivals"]["null"]["expected_kl_nats_per_choice"], 0)

    def test_full_factorial_mixture_is_not_in_grid(self):
        result = audit()["designs"]["full_factorial"]
        self.assertGreater(result["out_of_family_probability_mixture"]["minimum_grid_gap_nats_per_choice"], 0)
        self.assertGreater(result["generators"]["uncertainty"]["nearest_rival_gap_nats_per_choice"], 0)

    def test_profiled_gap_does_not_exceed_fixed_rival_gap(self):
        from m02_profiled_rival_audit import bernoulli_kl
        from m02_identifiability_audit import design
        options = design()
        ps = [probability(o, "uncertainty", 1.5, 1.25) for o in options]
        fixed = sum(bernoulli_kl(p, probability(o, "backlash", 1.5, 1.25))
                    for p, o in zip(ps, options)) / len(options)
        profiled = profile_rival(ps, options, "backlash")
        self.assertLessEqual(profiled["expected_kl_nats_per_choice"], fixed + 1e-10)

    def test_invalid_probability_vector_is_rejected(self):
        with self.assertRaises(ValueError):
            profile_rival([0.5], [], "null")
