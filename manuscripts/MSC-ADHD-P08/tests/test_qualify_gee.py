"""Qualification tests with a small synthetic smoke budget."""
import json
import sys
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"analysis"))
from qualify_gee import (PRIMARY, SOURCES, collect, digest, execute, plan_for,
                         stability_comparison)
from validate_f03 import PLAN, bootstrap_kinds, dataset_sha256
from simulate import stream


class QualificationTest(unittest.TestCase):
    def test_plans(self):
        low, high = plan_for("qualification"), plan_for("stability")
        self.assertEqual((low["rep"], low["m"], low["b"]), (1000, 20, 1000))
        self.assertEqual((high["rep"], high["m"], high["b"]), (20, 40, 2000))
        self.assertEqual(low["seed"], high["seed"])
        self.assertNotEqual(low["seed"], plan_for("smoke")["seed"])
        self.assertEqual(low["scenarios"], PRIMARY)
        self.assertEqual(low["methods"], ["gee_no_re"])
        self.assertEqual(plan_for("sensitivity")["scenarios"], ["mnar"])

    def test_stability(self):
        rows = [dict(scenario=c, rep=i, method="gee_no_re", truth=0.,
                     missing=0., success=True, estimate=.03, lo=-.02, hi=.08,
                     dataset_sha256="a"*64)
                for c in PRIMARY for i in range(20)]
        self.assertTrue(all(x["decision"]=="PASS"
                            for x in stability_comparison(rows, rows)))
        shifted = [dict(x, estimate=.06) for x in rows]
        self.assertTrue(all(x["decision"]=="FAIL"
                            for x in stability_comparison(rows, shifted)))
        with self.assertRaises(ValueError):
            stability_comparison(rows, rows[:-1])
        with self.assertRaises(ValueError):
            stability_comparison(rows, [dict(x, missing=.1) for x in rows])
        with self.assertRaises(ValueError):
            stability_comparison(rows, [dict(x, dataset_sha256="b"*64) for x in rows])

    def test_rng_domains_and_prefix(self):
        low, high = plan_for("qualification"), plan_for("stability")
        kinds = [bootstrap_kinds(high, j) for j in range(high["b"])]
        self.assertEqual(len({k for pair in kinds for k in pair}), 4000)
        self.assertEqual(kinds[:low["b"]],
                         [bootstrap_kinds(low, j) for j in range(low["b"])])
        self.assertEqual(bootstrap_kinds(PLAN, 0), (1000, 2000))
        for kind in (1, *kinds[0]):
            a = stream(low["seed"], "null", 0, kind).integers(0, 2**63, size=20)
            b = stream(high["seed"], "null", 0, kind).integers(0, 2**63, size=40)
            np.testing.assert_array_equal(a, b[:20])

    def test_dataset_fingerprint(self):
        x = {"y": np.array([0., 1., np.nan]), "reason": np.array(["OK", "OK", "TECHNICAL"])}
        y = {"reason": x["reason"].copy(), "y": x["y"].copy()}
        self.assertEqual(dataset_sha256(x), dataset_sha256(y))
        y["y"][:2] = [1., 0.]
        self.assertNotEqual(dataset_sha256(x), dataset_sha256(y))
        with self.assertRaises(ValueError):
            dataset_sha256({"y": np.array([object()], dtype=object)})

    def test_smoke_batches_and_collect(self):
        # The synthetic computations are real; only checkout metadata is
        # mocked so tests also work in uncommitted development trees.
        metadata = dict(source_commit="a"*40, synthetic=True, python="test",
                        numpy="test", scipy="test", statsmodels="test",
                        platform="test", thread_environment={},
                        sources={name: "b"*64 for name in SOURCES})
        with tempfile.TemporaryDirectory() as root:
            a, b = Path(root)/"a", Path(root)/"b"
            with patch("qualify_gee.provenance", return_value=metadata):
                execute("smoke", 0, 1, a, 1)
                execute("smoke", 1, 2, b, 1)
            rows, identity = collect("smoke", [a, b])
            self.assertEqual(len(rows), 6)
            self.assertEqual(identity["source_commit"], "a"*40)
            self.assertTrue(all(x["success"] for x in rows))
            with self.assertRaisesRegex(ValueError, "incomplete"):
                collect("smoke", [a])
            with self.assertRaisesRegex(ValueError, "overlapping"):
                collect("smoke", [a, a])
            manifest_path = b/"manifest.json"
            original = manifest_path.read_text()
            manifest = json.loads(original)
            manifest["replication_range"] = [1, 3]
            manifest_path.write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError, "range"):
                collect("smoke", [a, b])
            manifest_path.write_text(original)
            summary_path = b/"summary.json"
            summary_path.write_text("[]")
            with self.assertRaisesRegex(ValueError, "checksum"):
                collect("smoke", [a, b])
            manifest = json.loads(original)
            manifest["artifacts"]["summary.json"] = digest(summary_path)
            manifest_path.write_text(json.dumps(manifest))
            with self.assertRaisesRegex(ValueError, "summary"):
                collect("smoke", [a, b])


if __name__ == "__main__":
    unittest.main()
