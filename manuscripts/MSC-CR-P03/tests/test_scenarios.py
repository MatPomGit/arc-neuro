import sys
import unittest
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from scenarios import enumerate_scenarios


class ScenarioTests(unittest.TestCase):
    def test_count_and_uniqueness(self):
        rows = list(enumerate_scenarios())
        self.assertEqual(len(rows), 81)
        self.assertEqual(len({tuple(sorted(row.items())) for row in rows}), 81)

    def test_null_controls(self):
        rows = list(enumerate_scenarios())
        self.assertEqual(sum(row["bs"] == 0 for row in rows), 27)
        self.assertEqual(sum(row["ba"] == 0 and row["bs"] == 0 for row in rows), 9)
        self.assertFalse(any(row["ba"] == 0 and row["shared"] for row in rows))

    def test_balance(self):
        rows = list(enumerate_scenarios())
        self.assertEqual(Counter(row["topology"] for row in rows),
                         {"ER": 27, "WS": 27, "SBM": 27})
        self.assertEqual(Counter(row["initial"] for row in rows),
                         {.2: 27, .5: 27, .8: 27})
        self.assertTrue(all(row["n"] == 200 and row["steps"] == 50
                            and row["exposure"] == .3 for row in rows))

    def test_replay(self):
        self.assertEqual(list(enumerate_scenarios()), list(enumerate_scenarios()))


if __name__ == "__main__":
    unittest.main()
