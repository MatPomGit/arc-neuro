"""Checkpoint partition and integrity tests using a small test configuration."""
import json
from pathlib import Path
import sys
import unittest
from copy import deepcopy
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
from batch import run_batch, main
from checkpoint_validation import LEGACY, validate_checkpoint
from unittest.mock import patch
from tempfile import TemporaryDirectory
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


    def test_numeric_corruption(self):
        for key, value in (("truth", 0.1), ("estimate", float("nan")),
                           ("estimate", True), ("lower", -0.01),
                           ("upper", 1.01), ("bootstrap_success", 4),
                           ("valid", 1), ("n", 20.0), ("replication", False)):
            with self.subTest(key=key, value=value):
                bad = deepcopy(self.a)
                row = next(r for r in bad["rows"] if r["method"] == "AJ")
                row[key] = value
                with self.assertRaises(ValueError):
                    collect(self.cfg, [bad], require_complete=False)
        bad = deepcopy(self.a)
        row = next(r for r in bad["rows"] if r["method"] == "AJ")
        row.update(lower=0.9, upper=0.1)
        with self.assertRaises(ValueError):
            validate_checkpoint(self.cfg, bad)

    def test_ipcw_and_bounds(self):
        bad = deepcopy(self.a)
        row = next(r for r in bad["rows"] if r["method"] == "IPCW-AJ" and r["valid"])
        row["min_risk_set_ess"] = 21
        with self.assertRaises(ValueError):
            validate_checkpoint(self.cfg, bad)
        cfg = json.loads((ROOT / "analysis/config.json").read_text())
        cfg.update(replications=1, bootstrap=3, sample_sizes=[20],
                   scenarios=[cfg["scenarios"][-1]])
        b = run_batch(cfg, "S06", 20, 0, 1)
        b["rows"][0]["estimate"] = 0.5
        with self.assertRaises(ValueError):
            validate_checkpoint(cfg, b)

    def test_legacy_migration(self):
        old = deepcopy(self.a)
        old["source_sha256"] = LEGACY
        result = collect(self.cfg, [old, self.b])
        self.assertTrue(result["complete"])
        self.assertIsNone(result["source_sha256"])
        self.assertEqual(len(result["source_sha256s"]), 2)
        with patch("checkpoint_validation.source_digest", return_value="changed"):
            with self.assertRaises(ValueError):
                validate_checkpoint(self.cfg, old)

    def test_historical_checkpoint(self):
        cfg = json.loads((ROOT / "analysis/config.json").read_text())
        b = json.loads((ROOT / "results/batches/S01-200-0-4.json").read_text())
        self.assertEqual(len(validate_checkpoint(cfg, b)), 12)
        batches = [json.loads(p.read_text()) for p in
                   sorted((ROOT / "results/batches").glob("*.json"))]
        merged = collect(cfg, batches, require_complete=False)
        self.assertEqual(merged["completed_trials"], sum(b["stop"] - b["start"] for b in batches))
        self.assertEqual(merged["complete"], merged["completed_trials"] == merged["planned_trials"])

    def test_reuse_rejects_corruption(self):
        with TemporaryDirectory() as tmp:
            directory = Path(tmp)
            config = directory / "config.json"
            config.write_text(json.dumps(self.cfg))
            b = deepcopy(self.a)
            b["synthetic"] = False
            checkpoint = directory / "S01-20-0-2.json"
            checkpoint.write_text(json.dumps(b))
            with patch("sys.argv", ["batch.py", "--config", str(config),
                                    "--directory", str(directory), "--scenario", "S01",
                                    "--n", "20", "--start", "0", "--stop", "2"]):
                with self.assertRaises(ValueError):
                    main()
            self.assertEqual(json.loads(checkpoint.read_text()), b)


if __name__ == "__main__":
    unittest.main()
