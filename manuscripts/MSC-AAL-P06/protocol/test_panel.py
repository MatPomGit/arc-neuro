"""Synthetic tests only; no human ratings."""
import copy
import unittest

from panel import passed, score


class PanelTests(unittest.TestCase):
    def setUp(self):
        self.bank = {
            "S1": {"kind": "H1", "control": "A B C", "explanation": "A B C D"},
            "S2": {"kind": "H2", "automatic": {"recipient": "X", "payload": "Y"},
                   "confirmation": {"recipient": "X", "payload": "Y"}},
        }
        self.ratings = []
        for i in range(5):
            for sid, phase, values in [
                ("S1", "facts", {"decision": "yes", "realism": 3,
                                 "relevance": 4, "clarity": 3}),
                ("S1", "pair", {"same_facts": "yes", "no_recommendation": "yes",
                                "control_clarity": 3, "explanation_clarity": 4}),
                ("S2", "facts", {"nonurgent": "yes", "realism": 4,
                                 "relevance": 3, "clarity": 4, "disclosure": 3}),
            ]:
                self.ratings.append({"scenario": sid, "phase": phase,
                                     "expert": str(i), "values": values})

    def test_thresholds(self):
        for n, k in [(5, 4), (6, 5), (7, 6)]:
            self.assertTrue(passed(k, n))
            self.assertFalse(passed(k - 1, n))
        self.assertFalse(passed(4, 4))
        self.assertFalse(passed(8, 8))

    def test_all_pass(self):
        result = score(self.bank, self.ratings)
        self.assertTrue(result["all_pass"])
        self.assertEqual(result["scenarios"]["S1"]["reference_key"], "yes")

    def test_no_ratings_and_incomplete(self):
        self.assertFalse(score(self.bank, [])["all_pass"])
        self.ratings[0]["values"]["clarity"] = None
        result = score(self.bank, self.ratings)["scenarios"]["S1"]
        self.assertEqual(result["phases"]["facts"]["complete"], 4)
        self.assertIsNone(result["reference_key"])
        self.assertFalse(result["pass"])

    def test_uncertain_is_in_denominator(self):
        self.ratings[0]["values"]["decision"] = "uncertain"
        self.assertTrue(score(self.bank, self.ratings)["all_pass"])
        self.ratings[3]["values"]["decision"] = "uncertain"
        result = score(self.bank, self.ratings)["scenarios"]["S1"]
        self.assertIsNone(result["reference_key"])
        self.assertEqual(result["phases"]["facts"]["checks"]["decision"]["counts"]["uncertain"], 2)

    def test_key_independent_of_provisional_label(self):
        self.bank["S1"]["provisional_key"] = "yes"
        for row in self.ratings:
            if row["scenario"] == "S1" and row["phase"] == "facts":
                row["values"]["decision"] = "no"
        self.assertEqual(score(self.bank, self.ratings)["scenarios"]["S1"]["reference_key"], "no")

    def test_structural_checks(self):
        self.bank["S1"]["explanation"] += " E F"
        self.bank["S2"]["confirmation"]["payload"] = "Z"
        result = score(self.bank, self.ratings)["scenarios"]
        self.assertFalse(result["S1"]["pass"])
        self.assertFalse(result["S2"]["pass"])

    def test_separate_criteria(self):
        for i in (0, 3):
            self.ratings[i]["values"]["realism"] = 2
        result = score(self.bank, self.ratings)["scenarios"]["S1"]
        self.assertEqual(result["reference_key"], "yes")
        self.assertFalse(result["pass"])

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            score(self.bank, self.ratings + [copy.deepcopy(self.ratings[0])])
        for invalid in (True, 3.0, 5, "3"):
            rows = copy.deepcopy(self.ratings)
            rows[0]["values"]["clarity"] = invalid
            with self.assertRaises(ValueError):
                score(self.bank, rows)


if __name__ == "__main__":
    unittest.main()
