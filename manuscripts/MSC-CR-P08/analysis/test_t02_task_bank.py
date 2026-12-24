"""Structural checks only; no empirical qualification."""
import json
import unittest
from collections import Counter
from pathlib import Path

BANK = Path(__file__).resolve().parents[1] / "protocol" / "task_bank.json"

class TaskBankTest(unittest.TestCase):
    def setUp(self):
        self.bank = json.loads(BANK.read_text(encoding="utf-8"))
        self.tasks = self.bank["tasks"]

    def test_status(self):
        self.assertEqual(self.bank["status"], "PROSPECTIVE_UNQUALIFIED")

    def test_domains(self):
        self.assertEqual(Counter(t["domain"] for t in self.tasks),
                         {"informacja": 2, "dane": 2, "decyzja": 2})
        self.assertEqual(len({t["id"] for t in self.tasks}), 6)

    def test_keys(self):
        for task in self.tasks:
            with self.subTest(task=task["id"]):
                self.assertTrue(task["task"].strip())
                self.assertGreaterEqual(len(set(task["strategies"])), 2)
                premises = task["premises"]
                self.assertGreater(len(premises), 0)
                self.assertEqual(len({p["id"] for p in premises}), len(premises))
                for p in premises:
                    self.assertTrue(p["text"].strip())
                    self.assertTrue(p["paraphrases"])
                    self.assertTrue(all(x.strip() for x in p["paraphrases"]))

    def test_anchors(self):
        for task in self.tasks:
            self.assertEqual(set(task["q"]),
                             {"trafnosc", "spojnosc", "dowody", "ograniczenia"})
            for anchors in task["q"].values():
                self.assertEqual(len(anchors), 3)
                self.assertEqual(len(set(anchors)), 3)
                self.assertTrue(all(a.strip() for a in anchors))

    def test_information_task_explicit_missing_thursday(self):
        task = next(t for t in self.tasks if t["id"] == "I02")
        self.assertIn("nie podaje informacji o czwartku", task["task"])
        self.assertNotIn("tylko o środzie", task["task"])
        self.assertIn("status czwartku za niepotwierdzony", task["q"]["trafnosc"][2])
        self.assertIn("sprawdzenie go przed decyzją", task["q"]["trafnosc"][2])

    def test_decision_keys_are_atomic(self):
        tasks = {t["id"]: t for t in self.tasks}
        for task_id, expected in (("C01", ("28 osób", "600 zł")), ("C02", ("40 minut", "15:00"))):
            task = tasks[task_id]
            self.assertEqual(len(task["premises"]), 2)
            for premise, target in zip(task["premises"], expected):
                self.assertIn(target, premise["text"])
            self.assertIn("nie musi", task["q"]["dowody"][2])

if __name__ == "__main__":
    unittest.main()
