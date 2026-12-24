"""Structural tests; not evidence of human manipulation validity."""
import unittest
import json
from pathlib import Path
from collections import Counter
from stimuli import generate


class StimulusTests(unittest.TestCase):
    def setUp(self):
        self.items = generate()["items"]

    def test_size_and_ids(self):
        self.assertEqual(len(self.items), 24)
        self.assertEqual(len({x["id"] for x in self.items}), 24)
        self.assertEqual(Counter(x["category"] for x in self.items),
                         dict.fromkeys(("cost", "time", "output", "ratio"), 6))

    def test_keys(self):
        for x in self.items:
            a, b = x["values"]["A"], x["values"]["B"]
            self.assertNotEqual(a, b)
            expected = "A" if (a < b if x["objective"] == "min" else a > b) else "B"
            self.assertEqual(x["key"], expected)

    def test_factorial(self):
        for x in self.items:
            self.assertEqual(Counter((v["tone"], v["correct"]) for v in x["variants"]),
                             {(t, c): 1 for t in ("decisive", "cautious") for c in (True, False)})

    def test_recommendations(self):
        for x in self.items:
            for v in x["variants"]:
                self.assertIn(v["recommendation"], ("A", "B"))
                self.assertEqual(v["recommendation"] == x["key"], v["correct"])
                prefix = ("Zdecydowanie rekomenduję wariant " if v["tone"] == "decisive"
                          else "Wstępnie rekomenduję wariant ")
                self.assertTrue(v["text"].startswith(prefix + v["recommendation"] + ". "))

    def test_facts(self):
        for x in self.items:
            facts = x["question"].split(" Wybierz", 1)[0]
            for v in x["variants"]:
                self.assertEqual(v["text"].split(". ", 1)[1], facts)

    def test_calculations(self):
        for item in self.items:
            for side, operands in item["operands"].items():
                if item["calculation"] == "fraction":
                    self.assertGreater(operands[1], 0)
                    self.assertLessEqual(operands[0], operands[1])
                    computed = 100 * operands[0] / operands[1]
                else:
                    self.assertTrue(all(x > 0 for x in operands))
                    computed = sum(operands)
                self.assertEqual(computed, item["values"][side])
        self.assertEqual(Counter(x["calculation"] for x in self.items),
                         {"direct": 8, "sum": 12, "fraction": 4})

    def test_balanced_key_by_category(self):
        self.assertEqual(Counter((item["category"], item["key"]) for item in self.items),
                         {(category, key): 3 for category in ("cost", "time", "output", "ratio")
                          for key in ("A", "B")})

    def test_snapshot(self):
        snapshot = Path(__file__).with_name('stimuli.json')
        expected = json.dumps(generate(), ensure_ascii=False, indent=2) + '\n'
        self.assertEqual(snapshot.read_text(encoding='utf-8'), expected)

    def test_determinism(self):
        self.assertEqual(generate(), generate())
        self.assertEqual(generate()["status"], "synthetic_unvalidated")


if __name__ == "__main__":
    unittest.main()
