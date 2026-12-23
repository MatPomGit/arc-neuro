import json
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"analysis"))
from batch_generator import run_batch
from horizon_audit import audit


class HorizonAuditTests(unittest.TestCase):
    def test_exact_finite_and_interval_replay(self):
        cfg=json.loads((ROOT/"analysis/config.json").read_text())
        cfg.update(replications=4,bootstrap=3,sample_sizes=[20],
                   scenarios=[s for s in cfg["scenarios"] if s["id"] in ("S03","S04","S05","S06")])
        rows=run_batch(cfg,"S06",20,0,4)["rows"]
        records=audit(cfg,rows)
        self.assertEqual(len(records),4)
        for r in records:
            self.assertEqual(r["finite_contained"],4)
            self.assertLessEqual(r["mean_lower"],r["mean_realized_truth"]+1e-12)
            self.assertGreaterEqual(r["mean_upper"],r["mean_realized_truth"]-1e-12)
            self.assertAlmostEqual(r["mean_width"],r["mean_upper"]-r["mean_lower"])
        self.assertEqual(records[-1]["archive_matches"],4)

    def test_archived(self):
        data=json.loads((ROOT/"results/horizon-audit.json").read_text())
        self.assertEqual(len(data["rows"]),8)
        self.assertEqual(sum(r["finite_contained"] for r in data["rows"]),8000)
        self.assertEqual(sum(r["archive_matches"] for r in data["rows"]),2000)


if __name__=="__main__":
    unittest.main()
