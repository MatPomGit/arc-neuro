"""Synthetic tests only; no human ratings."""
import copy
import json
import subprocess
import sys
from pathlib import Path
import tempfile
import unittest

from panel import final_design, load_json, passed, score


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
                                "control_clarity": 3, "explanation_clarity": 4,
                                "explicit_link_only": "yes"}),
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

    def test_noncanonical_expert_ids(self):
        for alias in (" 0", "0 ", "0\t", "A", "a b", "０", ""):
            rows = copy.deepcopy(self.ratings)
            rows[0]["expert"] = alias
            with self.subTest(alias=alias), self.assertRaisesRegex(ValueError, "Noncanonical"):
                score(self.bank, rows)

    def test_json_duplicate_keys(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "input.json"
            for raw in ('{"S1": {}, "S1": {}}', '[{"values":{"decision":"yes","decision":"no"}}]'):
                path.write_text(raw, encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "Duplicate JSON"):
                    load_json(path)
            path.write_text('{"S1": {"kind": "H1"}}', encoding="utf-8")
            self.assertEqual(load_json(path), {"S1": {"kind": "H1"}})

    def test_identical_statements(self):
        for identical in ("A B C", "  a  b c\n"):
            self.bank["S1"]["explanation"] = identical
            result = score(self.bank, self.ratings)["scenarios"]["S1"]
            self.assertFalse(result["distinct_statements"])
            self.assertFalse(result["pass"])

    def test_explicit_link_only(self):
        for row in self.ratings:
            if row["scenario"] == "S1" and row["phase"] == "pair" and row["expert"] in ("0", "1"):
                row["values"]["explicit_link_only"] = "no"
        result = score(self.bank, self.ratings)["scenarios"]["S1"]
        self.assertEqual(result["phases"]["pair"]["checks"]["explicit_link_only"],
                         {"k": 3, "n": 5, "pass": False})
        self.assertFalse(result["pass"])

    def test_explicit_link_rating_required(self):
        del self.ratings[1]["values"]["explicit_link_only"]
        with self.assertRaisesRegex(ValueError, "missing criterion"):
            score(self.bank, self.ratings)


    def candidate_bank(self):
        bank, ratings = {}, []
        for p in ("low", "high"):
            for c in ("low", "high"):
                for key in ("yes", "no"):
                    for i in range(2):
                        sid = f"{p}-{c}-{key}-{i}"
                        bank[sid] = dict(self.bank["S1"], priority=p, cost=c,
                                         provisional_key="no" if key == "yes" else "yes")
                        for row in self.ratings:
                            if row["scenario"] == "S1":
                                new = copy.deepcopy(row)
                                new["scenario"] = sid
                                if new["phase"] == "facts":
                                    new["values"]["decision"] = key
                                ratings.append(new)
        for i in range(8):
            sid = f"H2-{i}"
            bank[sid] = copy.deepcopy(self.bank["S2"])
            ratings.extend(dict(row, scenario=sid) for row in self.ratings
                           if row["scenario"] == "S2")
        return bank, ratings

    def test_candidate_design_uses_independent_keys(self):
        bank, ratings = self.candidate_bank()
        result = final_design(bank, score(bank, ratings))
        self.assertTrue(result["pass"])
        self.assertEqual(list(result["qualified_h1_cells"].values()), [2] * 8)
        for row in ratings:
            if row["scenario"] == "low-low-yes-0" and row["phase"] == "facts":
                row["values"]["decision"] = "no"
        report = score(bank, ratings)
        self.assertTrue(report["all_pass"])
        self.assertFalse(final_design(bank, report)["pass"])

    def test_candidate_design_rejects_missing_or_unqualified(self):
        bank, ratings = self.candidate_bank()
        del bank["H2-0"]
        ratings = [row for row in ratings if row["scenario"] != "H2-0"]
        self.assertFalse(final_design(bank, score(bank, ratings))["pass"])
        bank, ratings = self.candidate_bank()
        ratings = [row for row in ratings if row["scenario"] != "H2-0"]
        result = final_design(bank, score(bank, ratings))
        self.assertEqual(result["unqualified"], 1)
        self.assertFalse(result["pass"])

    def test_candidate_design_requires_factor_metadata(self):
        bank, ratings = self.candidate_bank()
        del bank["low-low-yes-0"]["cost"]
        with self.assertRaisesRegex(ValueError, "priority and cost"):
            final_design(bank, score(bank, ratings))


    def test_lists_rebalanced_after_key_swap(self):
        bank, ratings = self.candidate_bank()
        original = final_design(bank, score(bank, ratings))["lists"]
        # Exchange keys for opposite original variants; counts remain unchanged.
        swaps = {"low-low-yes-0": "no", "low-low-no-1": "yes"}
        for row in ratings:
            if row["phase"] == "facts" and row["scenario"] in swaps:
                row["values"]["decision"] = swaps[row["scenario"]]
        report = score(bank, ratings)
        result = final_design(bank, report)
        self.assertTrue(result["pass"])
        lists = result["lists"]
        self.assertNotEqual(original, lists)
        self.assertEqual(len(lists["A"]), 16)
        self.assertEqual(set(lists["A"]), set(lists["B"]))
        cells = {}
        for sid, meta in bank.items():
            if meta["kind"] == "H1":
                cell = (meta["priority"], meta["cost"],
                        report["scenarios"][sid]["reference_key"])
                cells.setdefault(cell, []).append(sid)
                self.assertEqual({lists["A"][sid], lists["B"][sid]},
                                 {"control", "explanation"})
        for ids in cells.values():
            for assignments in lists.values():
                self.assertEqual({assignments[sid] for sid in ids},
                                 {"control", "explanation"})
        reversed_bank = dict(reversed(list(bank.items())))
        self.assertEqual(lists, final_design(reversed_bank, report)["lists"])

    def test_cli_final_design(self):
        bank, ratings = self.candidate_bank()
        with tempfile.TemporaryDirectory() as folder:
            bank_path = Path(folder) / "bank.json"
            ratings_path = Path(folder) / "ratings.json"
            script = Path(__file__).with_name("panel.py")

            def run_cli(flag):
                bank_path.write_text(json.dumps(bank), encoding="utf-8")
                ratings_path.write_text(json.dumps(ratings), encoding="utf-8")
                result = subprocess.run(
                    [sys.executable, str(script), str(bank_path), str(ratings_path)] + flag,
                    capture_output=True, text=True, check=False)
                return result.returncode, json.loads(result.stdout)

            status, report = run_cli(["--final-design"])
            self.assertEqual(status, 0)
            self.assertTrue(report["all_pass"])
            self.assertEqual(len(report["final_design"]["lists"]["A"]), 16)
            del bank["H2-0"]
            ratings[:] = [row for row in ratings if row["scenario"] != "H2-0"]
            status, report = run_cli(["--final-design"])
            self.assertEqual(status, 1)
            self.assertFalse(report["all_pass"])
            self.assertNotIn("lists", report["final_design"])
            status, report = run_cli([])
            self.assertEqual(status, 0)
            self.assertTrue(report["all_pass"])
            self.assertNotIn("final_design", report)


if __name__ == "__main__":
    unittest.main()
