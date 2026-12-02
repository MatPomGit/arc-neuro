"""Run the independent synthetic benchmark in an isolated interpreter."""
from pathlib import Path
import subprocess
import sys
import unittest


class IndependentValidationTests(unittest.TestCase):
    def test_synthetic_benchmark(self):
        script = Path(__file__).resolve().parents[2] / "analysis" / "verify_e5.py"
        result = subprocess.run([sys.executable, "-B", str(script)],
                                capture_output=True, text=True, check=True)
        for expected in ("4374/4374 PASS", "101/101 PASS", "200/200 PASS",
                         "200/200 PASS (400 evaluations)"):
            self.assertIn(expected, result.stdout)
