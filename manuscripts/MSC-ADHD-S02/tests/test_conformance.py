import os
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
from conformance import evaluate


class ConformanceTests(unittest.TestCase):
    def test_exact_corpus_and_diagnostics(self):
        cases = evaluate(os.environ["S02_EVENTS"])
        self.assertEqual(len(cases), 10)
        self.assertEqual(sum(c["expected_accept"] for c in cases), 3)
        self.assertTrue(all(c["verdict_match"] for c in cases))
        negatives = [c for c in cases if not c["expected_accept"]]
        self.assertEqual(len(negatives), 7)
        for case in negatives:
            with self.subTest(case=case["id"]):
                self.assertTrue(case["diagnostic_match"], case["diagnostic"])
