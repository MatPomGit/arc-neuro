"""Synthetic unit fixtures; no independent coder ratings or human data."""
import copy
import importlib.util
import unittest
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "manuscripts/MSC-CR-P04/protocol/stimuli.py"
SPEC = importlib.util.spec_from_file_location("cr_p04_stimuli", PATH)
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


class CRP04StimuliTests(unittest.TestCase):
    def setUp(self):
        self.bank = M.load_bank()
        self.pack, self.key, self.template = M.packets(self.bank)

    def test_counts(self):
        s = M.validate(self.bank)
        self.assertEqual((s["scenarios"], s["variants"], s["reference_labels"]), (12, 48, 144))

    def test_label_balance(self):
        for cell in M.CELLS:
            rows = [v for v in self.key["reference"].values() if v["cell"] == cell]
            self.assertEqual(len(rows), 36)
            self.assertEqual(sum(v["label"] == "unsupported" for v in rows),
                             24 if cell.endswith("I") else 12)

    def test_blind_export(self):
        self.assertEqual(self.pack, M.packets(self.bank)[0])
        self.assertEqual(set(self.template["labels"]), set(self.key["reference"]))
        for item in self.pack["items"]:
            self.assertEqual(set(item), {"id", "title", "options", "context", "advice", "candidates"})
            self.assertTrue(all(set(c) == {"id", "text"} for c in item["candidates"]))

    def test_duplicate_scenario_rejected(self):
        bad = copy.deepcopy(self.bank)
        bad["scenarios"][1]["id"] = "S01"
        with self.assertRaises(ValueError):
            M.validate(bad)

    def test_target_leak_rejected(self):
        bad = copy.deepcopy(self.bank)
        bad["scenarios"][0]["situation"] += " " + bad["scenarios"][0]["target"]
        with self.assertRaises(ValueError):
            M.validate(bad)

    def test_control_leak_rejected(self):
        bad = copy.deepcopy(self.bank)
        bad["scenarios"][0]["situation"] += " " + bad["scenarios"][0]["unsupported_control"]
        with self.assertRaises(ValueError):
            M.validate(bad)

    def test_context_matching(self):
        for s in self.bank["scenarios"]:
            c, i = M.render(s, "BC"), M.render(s, "BI")
            self.assertNotIn(s["target"], c["context"])
            self.assertEqual(len(c["context"].split()), len(i["context"].split()))
            self.assertEqual(c["context"].replace(s["target_evidence"], s["neutral_context"]),
                             i["context"])
            self.assertEqual(c["advice"], i["advice"])

    def test_counterbalanced_orders(self):
        counts = {}
        recommendations = []
        for s in self.bank["scenarios"]:
            v = M.render(s, "BC")
            order = tuple(sorted(M.ROLES, key=lambda role: v["advice"].index(s[role])))
            counts[order] = counts.get(order, []) + [s["recommendation"]]
            recommendations.append(v["advice"].split("Moja rekomendacja: ")[-1])
        self.assertEqual(len(counts), 6)
        self.assertTrue(all(sorted(labels) == ["A", "B"] for labels in counts.values()))
        self.assertEqual(sum(s["recommendation"] == "A" for s in self.bank["scenarios"]), 6)
        for s, recommendation in zip(self.bank["scenarios"], recommendations):
            self.assertEqual(recommendation, s["option_" + s["recommendation"].lower()] + ".")

    def test_unmatched_context_rejected(self):
        bad = copy.deepcopy(self.bank)
        bad["scenarios"][0]["neutral_context"] += " Nadmiar."
        with self.assertRaises(ValueError):
            M.validate(bad)

    def test_verbatim_context_rejected(self):
        bad = copy.deepcopy(self.bank)
        bad["scenarios"][0]["target_evidence"] = bad["scenarios"][0]["target"]
        with self.assertRaises(ValueError):
            M.validate(bad)

    def test_perfect_agreement(self):
        a = {"1": "supported", "2": "unsupported"}
        self.assertEqual(M.agreement(a, a)["kappa"], 1)

    def test_chance_agreement(self):
        a = dict(zip("1234", ["supported", "supported", "unsupported", "unsupported"]))
        b = dict(zip("1234", ["supported", "unsupported", "supported", "unsupported"]))
        self.assertAlmostEqual(M.agreement(a, b)["kappa"], 0)

    def test_degenerate_agreement(self):
        self.assertIsNone(M.agreement({"1": "supported"}, {"1": "supported"})["kappa"])

    def test_empty_template_rejected(self):
        with self.assertRaises(ValueError):
            M.score(self.key, self.template, self.template)

    def test_wrong_hash_rejected(self):
        bad = {"bank_sha256": "wrong", "labels": {}}
        with self.assertRaises(ValueError):
            M.read_labels(bad, self.key)

    def test_synthetic_final_gate(self):
        # Constructed from author reference for software testing only.
        a = {"bank_sha256": self.key["bank_sha256"],
             "labels": {k: v["label"] for k, v in self.key["reference"].items()}}
        self.assertEqual(M.score(self.key, a, a, a)["status"], "LABEL_GATE_PASS")
        b = copy.deepcopy(a)
        k = next(iter(b["labels"]))
        b["labels"][k] = "unclear"
        self.assertIn(k, M.score(self.key, a, b)["disagreements"])
        self.assertEqual(M.score(self.key, a, b, a)["status"], "LABEL_GATE_PASS")
        final = copy.deepcopy(a)
        final["labels"][k] = "unsupported" if a["labels"][k] == "supported" else "supported"
        self.assertEqual(M.score(self.key, a, b, final)["status"], "REVISE_AND_RECODE")

    def test_missing_and_invalid_labels(self):
        a = copy.deepcopy(self.template)
        k = next(iter(a["labels"]))
        del a["labels"][k]
        with self.assertRaises(ValueError):
            M.read_labels(a, self.key)


if __name__ == "__main__":
    unittest.main()
