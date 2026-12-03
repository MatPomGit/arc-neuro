"""Checkpoint partition and integrity tests using a small test configuration."""
import json
from pathlib import Path
import sys
import unittest
from copy import deepcopy
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
from batch import run_batch
from collect_batches import collect


class BatchTests(unittest.TestCase):
    def setUp(self):
        self.cfg = json.loads((ROOT / "analysis/config.json").read_text())
        self.cfg.update(replications=4, bootstrap=3, sample_sizes=[20],
                        scenarios=[self.cfg["scenarios"][0]])
        self.a = run_batch(self.cfg, "S01", 20, 0, 2)
        self.b = run_batch(self.cfg, "S01", 20, 2, 4)

    def test_partition_invariance(self):
        whole = run_batch(self.cfg, "S01", 20, 0, 4)
        self.assertEqual(whole["rows"], self.a["rows"] + self.b["rows"])
        self.assertEqual(collect(self.cfg, [self.a, self.b]),
                         collect(self.cfg, [self.b, self.a]))

    def test_partial(self):
        with self.assertRaises(ValueError):
            collect(self.cfg, [self.a])
        result = collect(self.cfg, [self.a], require_complete=False)
        self.assertFalse(result["complete"])
        self.assertEqual(result["completed_trials"], 2)

    def test_complete(self):
        result = collect(self.cfg, [self.a, self.b])
        self.assertTrue(result["complete"])
        self.assertEqual(result["completed_trials"], 4)
        self.assertEqual(len(result["rows"]), 12)

    def test_overlap(self):
        with self.assertRaises(ValueError):
            collect(self.cfg, [self.a, self.a], require_complete=False)

    def test_corruption(self):
        for key in ("config_sha256", "source_sha256"):
            bad = deepcopy(self.a)
            bad[key] = "invalid"
            with self.assertRaises(ValueError):
                collect(self.cfg, [bad], require_complete=False)
        bad = deepcopy(self.a)
        bad["rows"].pop()
        with self.assertRaises(ValueError):
            collect(self.cfg, [bad], require_complete=False)


if __name__ == "__main__":
    unittest.main()
