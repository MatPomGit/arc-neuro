"""Unit tests for ``scripts.irt.adaptive_policy``."""
import math
import unittest

from scripts.irt.adaptive_policy import select_next_item
from scripts.irt.bank import generate_synthetic_bank
from scripts.irt.contract import EstimateOutput, safe_quality_gate


class IRTAdaptivePolicyTests(unittest.TestCase):
    def setUp(self) -> None:
        self.bank = generate_synthetic_bank(10, seed=1234).parameters()
        self.baseline = EstimateOutput(0.1, 0.4, None, None, 0.0)
        self.auxiliary = EstimateOutput(0.2, 0.35, 1.0, 0.25, 0.8)

    def test_trait_only_selection(self) -> None:
        dec = select_next_item(self.bank, {}, self.auxiliary, use_state=False)
        self.assertEqual(dec.mode, "adaptive_trait")
        self.assertEqual(dec.reason, "ok")
        self.assertAlmostEqual(dec.target_theta, 0.2)
        self.assertIsNotNone(dec.item_index)

    def test_trait_state_selection_weighted_by_quality(self) -> None:
        gated = safe_quality_gate(0.5, self.baseline, self.auxiliary, min_quality=0.1)
        dec = select_next_item(self.bank, {}, gated, use_state=True)
        self.assertEqual(dec.mode, "adaptive_trait_state")
        self.assertAlmostEqual(dec.target_theta, 0.2 + 0.5 * 1.0)

    def test_fallback_on_sign_mismatch_ignores_state(self) -> None:
        gated = safe_quality_gate(
            0.9, self.baseline, self.auxiliary, min_quality=0.1, sign_consistent=False
        )
        dec = select_next_item(self.bank, {}, gated, use_state=True)
        self.assertEqual(dec.mode, "fallback_baseline")
        self.assertEqual(dec.reason, "auxiliary_sign_mismatch")
        self.assertAlmostEqual(dec.target_theta, 0.1)

    def test_fallback_on_high_uncertainty(self) -> None:
        uncertain = EstimateOutput(2.5, 1.5, 0.5, 0.5, 0.9)
        dec = select_next_item(
            self.bank, {}, uncertain, fixed_theta=0.0, max_trait_sd=1.0, use_state=True
        )
        self.assertEqual(dec.mode, "fallback_high_uncertainty")
        self.assertEqual(dec.reason, "trait_sd_above_limit")
        self.assertAlmostEqual(dec.target_theta, 0.0)

    def test_fallback_on_missing_trait(self) -> None:
        state_only = EstimateOutput(None, None, 0.8, 0.3, 0.7)
        dec = select_next_item(self.bank, {}, state_only, fixed_theta=-0.2, use_state=True)
        self.assertEqual(dec.mode, "fallback_missing_trait")
        self.assertEqual(dec.reason, "trait_missing")
        self.assertAlmostEqual(dec.target_theta, -0.2)

    def test_exhausted_bank_returns_none(self) -> None:
        responses = {i: 0 for i in range(len(self.bank))}
        dec = select_next_item(self.bank, responses, self.baseline)
        self.assertIsNone(dec.item_index)

    def test_invalid_config(self) -> None:
        with self.assertRaises(ValueError):
            select_next_item(self.bank, {}, self.baseline, fixed_theta=math.nan)
        with self.assertRaises(ValueError):
            select_next_item(self.bank, {}, self.baseline, max_trait_sd=0.0)


if __name__ == "__main__":
    unittest.main()
