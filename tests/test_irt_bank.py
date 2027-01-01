"""Unit and regression tests for ``scripts.irt.bank``."""
import math
import unittest

from scripts.irt.bank import Item, ItemBank, generate_synthetic_bank
from scripts.irt.core import estimate, posterior, select, simulate


class IRTBankTests(unittest.TestCase):
    def test_item_validation(self):
        with self.assertRaises(ValueError):
            Item("", 1.0, 0.0)
        with self.assertRaises(ValueError):
            Item("I001", 0.0, 0.0)
        with self.assertRaises(ValueError):
            Item("I001", -1.0, 0.0)
        with self.assertRaises(ValueError):
            Item("I001", math.nan, 0.0)
        with self.assertRaises(ValueError):
            Item("I001", 1.0, math.inf)
        with self.assertRaises(ValueError):
            Item("I001", True, 0.0)  # type: ignore[arg-type]

    def test_bank_validation(self):
        with self.assertRaises(ValueError):
            ItemBank(())
        with self.assertRaises(ValueError):
            ItemBank((Item("I001", 1.0, 0.0), Item("I001", 1.2, 0.5)))

    def test_generation_determinism_and_digest(self):
        b1 = generate_synthetic_bank(20, seed=20270101, anchor_count=5, name="demo")
        b2 = generate_synthetic_bank(20, seed=20270101, anchor_count=5, name="demo")
        b3 = generate_synthetic_bank(20, seed=20270102, anchor_count=5, name="demo")
        self.assertEqual(b1, b2)
        self.assertEqual(b1.sha256(), b2.sha256())
        self.assertNotEqual(b1.sha256(), b3.sha256())
        self.assertEqual(b1.anchor_indices(), (0, 1, 2, 3, 4))

    def test_invalid_generation_args(self):
        with self.assertRaises(ValueError):
            generate_synthetic_bank(0, seed=1)
        with self.assertRaises(ValueError):
            generate_synthetic_bank(5, seed=1, anchor_count=6)
        with self.assertRaises(ValueError):
            generate_synthetic_bank(5, seed=1, a_range=(0.0, 1.0))
        with self.assertRaises(ValueError):
            generate_synthetic_bank(5, seed=1, b_range=(2.0, -2.0))

    def test_roundtrip_serialization(self):
        bank = generate_synthetic_bank(12, seed=42, anchor_count=3, name="roundtrip")
        restored = ItemBank.from_dict(bank.to_dict())
        self.assertEqual(bank, restored)
        self.assertEqual(bank.sha256(), restored.sha256())

    def test_integration_with_irt_core(self):
        bank = generate_synthetic_bank(15, seed=7, anchor_count=4)
        params = bank.parameters()
        grid = [i / 10 for i in range(-40, 41)]
        theta_hat, responses = simulate(0.5, params, budget=5, seed=99, adaptive=True)
        self.assertEqual(len(responses), 5)
        self.assertTrue(math.isfinite(theta_hat))
        w = posterior(grid, params, responses)
        self.assertAlmostEqual(sum(w), 1.0, places=12)
        self.assertAlmostEqual(estimate(grid, w), theta_hat, places=12)
        nxt = select(params, responses, theta_hat)
        self.assertIsNotNone(nxt)
        self.assertNotIn(nxt, responses)


if __name__ == "__main__":
    unittest.main()
