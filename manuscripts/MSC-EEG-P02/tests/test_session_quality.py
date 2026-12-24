"""Deterministic tests for session evidence classification."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from session_quality import classify_session, REQUIRED


class SessionQualityTests(unittest.TestCase):
    def test_complete(self):
        for backend, keys in REQUIRED.items():
            with self.subTest(backend=backend):
                self.assertEqual(classify_session(backend, True, dict.fromkeys(keys, True)), "PASS")

    def test_each_missing(self):
        for backend, keys in REQUIRED.items():
            for key in keys:
                with self.subTest(backend=backend, key=key):
                    evidence = dict.fromkeys(keys, True)
                    del evidence[key]
                    self.assertEqual(classify_session(backend, True, evidence), "UNVERIFIED")

    def test_each_failure(self):
        for backend, keys in REQUIRED.items():
            for key in keys:
                with self.subTest(backend=backend, key=key):
                    self.assertEqual(classify_session(backend, True, {key: False}), "FAIL")

    def test_not_started(self):
        self.assertEqual(classify_session("BLE", False, {}), "NOT_STARTED")

    def test_explicit_unknown(self):
        self.assertEqual(classify_session("BLE", True, {"connected": None}), "UNVERIFIED")

    def test_invalid_inputs(self):
        for args in [("unknown", True, {}), ("BLE", 1, {}), ("BLE", True, {"connected": 1})]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                classify_session(*args)


if __name__ == "__main__":
    unittest.main()
