"""Unit tests for the H2 -> H3/H4 estimator output contract."""
import math
import unittest

from scripts.irt.contract import EstimateOutput, safe_quality_gate


class IRTContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.baseline = EstimateOutput(
            trait_mean=0.2,
            trait_sd=0.39,
            state_mean=None,
            state_sd=None,
            quality_weight=0.0,
        )
        self.auxiliary = EstimateOutput(
            trait_mean=0.25,
            trait_sd=0.34,
            state_mean=-0.1,
            state_sd=0.28,
            quality_weight=0.85,
        )

    def test_validation(self) -> None:
        with self.assertRaises(ValueError):
            EstimateOutput(None, None, None, None, 0.5)
        with self.assertRaises(ValueError):
            EstimateOutput(0.1, None, None, None, 0.5)
        with self.assertRaises(ValueError):
            EstimateOutput(0.1, -0.1, None, None, 0.5)
        with self.assertRaises(ValueError):
            EstimateOutput(0.1, 0.2, None, None, 1.2)
        with self.assertRaises(ValueError):
            EstimateOutput(0.1, 0.2, None, None, math.nan)
        with self.assertRaises(ValueError):
            EstimateOutput(True, 0.2, None, None, 0.5)  # type: ignore[arg-type]

    def test_roundtrip(self) -> None:
        restored = EstimateOutput.from_dict(self.auxiliary.to_dict())
        self.assertEqual(restored, self.auxiliary)

    def test_gate_accepts_valid_auxiliary(self) -> None:
        out = safe_quality_gate(0.75, self.baseline, self.auxiliary, min_quality=0.2)
        self.assertFalse(out.fallback_active)
        self.assertEqual(out.reason, "ok")
        self.assertAlmostEqual(out.quality_weight, 0.75)
        self.assertEqual(out.trait_mean, self.auxiliary.trait_mean)
        self.assertEqual(out.state_mean, self.auxiliary.state_mean)

    def test_gate_clamps_high_weight(self) -> None:
        out = safe_quality_gate(1.5, self.baseline, self.auxiliary)
        self.assertFalse(out.fallback_active)
        self.assertEqual(out.quality_weight, 1.0)

    def test_gate_falls_back_on_low_or_nan_quality(self) -> None:
        for bad in (0.0, 0.05, math.nan, math.inf, True):
            with self.subTest(weight=bad):
                out = safe_quality_gate(bad, self.baseline, self.auxiliary, min_quality=0.1)
                self.assertTrue(out.fallback_active)
                self.assertEqual(out.quality_weight, 0.0)
                self.assertEqual(out.reason, "auxiliary_low_quality")
                self.assertEqual(out.trait_mean, self.baseline.trait_mean)
                self.assertIsNone(out.state_mean)

    def test_gate_falls_back_on_sign_mismatch(self) -> None:
        out = safe_quality_gate(
            0.95, self.baseline, self.auxiliary, min_quality=0.1, sign_consistent=False
        )
        self.assertTrue(out.fallback_active)
        self.assertEqual(out.quality_weight, 0.0)
        self.assertEqual(out.reason, "auxiliary_sign_mismatch")
        self.assertEqual(out.trait_mean, self.baseline.trait_mean)

    def test_gate_rejects_invalid_threshold(self) -> None:
        with self.assertRaises(ValueError):
            safe_quality_gate(0.5, self.baseline, self.auxiliary, min_quality=-0.1)
        with self.assertRaises(ValueError):
            safe_quality_gate(0.5, self.baseline, self.auxiliary, min_quality=1.1)


if __name__ == "__main__":
    unittest.main()
