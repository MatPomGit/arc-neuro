import unittest
from vignette_synthetic import generate, SCENARIOS, THRESHOLDS, VIGNETTES


class GeneratorTests(unittest.TestCase):
    def test_thresholds(self):
        self.assertEqual(len(THRESHOLDS), 6)
        self.assertTrue(all(a < b for a, b in zip(THRESHOLDS, THRESHOLDS[1:])))

    def test_contract(self):
        for scenario in SCENARIOS:
            with self.subTest(scenario=scenario):
                data = generate(40, 20261224, scenario)
                self.assertEqual(data, generate(40, 20261224, scenario))
                self.assertNotEqual(data["people"], generate(40, 20261225, scenario)["people"])
                self.assertTrue(data["synthetic"])
                train = {p["person"] for p in data["people"] if p["split"] == "train"}
                test = {p["person"] for p in data["people"] if p["split"] == "test"}
                self.assertEqual(len(data["people"]), 40)
                self.assertEqual((len(train), len(test)), (28, 12))
                self.assertFalse(train & test)
                self.assertEqual(train | test, set(range(40)))
                for p in data["people"]:
                    self.assertEqual(len(p["rows"]), 8)
                    self.assertEqual({r["vignette"] for r in p["rows"]}, set(VIGNETTES))
                    for row in p["rows"]:
                        self.assertEqual(len(row["responses"]), 6)
                        self.assertTrue(all(type(y) is int and 1 <= y <= 7 for y in row["responses"]))

    def test_invalid(self):
        for n, scenario in [(3, "one"), (40, "unknown")]:
            with self.assertRaises(ValueError):
                generate(n, 1, scenario)


if __name__ == "__main__":
    unittest.main()
