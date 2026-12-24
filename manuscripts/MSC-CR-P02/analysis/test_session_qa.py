"""Deterministic tests of the prospective scoring and allocation contract."""
from collections import Counter
import unittest

from session_qa import (
    ABSTAIN, Baseline, FORMS, Item, SEQUENCES, allocate_candidate,
    balance_summary, plan_form_rotation, score_session, validate_forms,
)


def form(prefix="A"):
    return {f"{prefix}{i:02}": Item("indeterminate" if i == 0 else "yes",
                                    ("yes", "no", "indeterminate"))
            for i in range(24)}


class TestSession(unittest.TestCase):
    def setUp(self):
        self.key = form()
        self.answers = {k: v.correct for k, v in self.key.items()}

    def test_correct_including_indeterminate(self):
        r = score_session(self.key, self.answers)
        self.assertEqual((r.proportion, r.correct, r.recorded), (1.0, 24, 24))

    def test_abstention_and_wrong(self):
        self.answers["A00"] = ABSTAIN
        self.answers["A01"] = "no"
        r = score_session(self.key, self.answers)
        self.assertEqual((r.proportion, r.abstained, r.recorded),
                         (22 / 24, 1, 24))

    def test_missing_is_not_zero(self):
        for value in (None, "absent"):
            a = self.answers.copy()
            if value is None:
                a["A00"] = None
            else:
                del a["A00"]
            r = score_session(self.key, a)
            self.assertIsNone(r.proportion)
            self.assertEqual((r.missing_items, r.recorded), (1, 23))

    def test_all_abstentions_zero(self):
        r = score_session(self.key, dict.fromkeys(self.key, ABSTAIN))
        self.assertEqual((r.proportion, r.recorded, r.abstained), (0, 24, 24))

    def test_absence_vs_empty_visit(self):
        absent = score_session(self.key, None)
        empty = score_session(self.key, {})
        self.assertTrue(absent.visit_missing)
        self.assertEqual(absent.missing_items, 0)
        self.assertFalse(empty.visit_missing)
        self.assertEqual(empty.missing_items, 24)
        self.assertIsNone(empty.proportion)

    def test_malformed_inputs(self):
        for a in ({"unplanned": "yes"}, {"A00": "not-an-option"}):
            with self.assertRaises(ValueError):
                score_session(self.key, a)
        with self.assertRaises(ValueError):
            score_session(dict(list(self.key.items())[:-1]), {})
        for item in (Item("yes", ("yes", ABSTAIN)),
                     Item("other", ("yes", "no")),
                     Item("yes", ("yes", "yes"))):
            key = dict(self.key, A00=item)
            with self.assertRaises(ValueError):
                score_session(key, {})

    def test_72_disjoint_items(self):
        self.assertEqual(validate_forms({f: form(f) for f in FORMS}), 72)
        with self.assertRaises(ValueError):
            validate_forms({"A": form("A"), "B": form("B"), "C": form("B")})


class TestRotation(unittest.TestCase):
    def test_balance_all_small_cohorts(self):
        for seed in range(12):
            for n in range(1, 41):
                ids = [f"P{i:03}" for i in range(n)]
                plan = plan_form_rotation(ids, seed)
                self.assertEqual(plan, plan_form_rotation(reversed(ids), seed))
                self.assertTrue(all(x in SEQUENCES for x in plan.values()))
                per_sequence = Counter(plan.values())
                self.assertLessEqual(max(per_sequence[s] for s in SEQUENCES)
                                      - min(per_sequence[s] for s in SEQUENCES), 1)
                for t in range(3):
                    c = Counter(x[t] for x in plan.values())
                    self.assertLessEqual(max(c[f] for f in FORMS)
                                         - min(c[f] for f in FORMS), 1)

    def test_1_to_1_and_stratum_sequence_balance(self):
        for seed in range(12):
            for n in (20, 40, 60, 100):
                ids = [f"P{i:03}" for i in range(n)]
                rotation = plan_form_rotation(ids, seed)
                baselines = [Baseline(p, rotation[p], str(i % 3), True)
                             for i, p in enumerate(ids)]
                arms = allocate_candidate(baselines, seed + 100)
                self.assertEqual(arms, allocate_candidate(reversed(baselines), seed + 100))
                summary = balance_summary(rotation, baselines, arms)
                self.assertEqual(summary["arm_counts"], {0: n // 2, 1: n // 2})
                self.assertLessEqual(summary["max_cell_imbalance"], 1)

    def test_allocation_requires_t0_and_valid_inputs(self):
        good = Baseline("A", SEQUENCES[0], "s", True)
        for bad in (Baseline("B", SEQUENCES[1], "s", False),
                    Baseline("B", ("A", "A", "B"), "s", True),
                    Baseline("B", SEQUENCES[1], "", True), good):
            with self.assertRaises(ValueError):
                allocate_candidate([good, bad], 123)
        with self.assertRaises(ValueError):
            allocate_candidate([good], 123)
        with self.assertRaises(ValueError):
            plan_form_rotation(["A", "A"], 123)


if __name__ == "__main__":
    unittest.main()
