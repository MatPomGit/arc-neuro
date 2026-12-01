"""Discovery and dependency selection must support portfolio growth."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from run_manuscript_ci import discover, manifest_for, requirements


class ManuscriptCIDiscoveryTests(unittest.TestCase):
    def test_discovery_and_manifest_priority(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first = root / "manuscripts/MSC-SYNTH-P01"
            second = root / "manuscripts/MSC-SYNTH-P02/analysis"
            for suite in (first, second):
                suite.mkdir(parents=True)
                (suite / "test_example.py").touch()
            (second / "test_extra.py").touch()
            (first / "requirements-lock.txt").write_text("numpy==2.3.5\n")
            preferred = first / "requirements-ci.txt"
            preferred.write_text("# Comment\n\nnumpy==2.3.5\n")
            self.assertEqual(discover(root), [first, second])
            self.assertEqual(manifest_for(first), preferred)
            self.assertEqual(requirements(preferred), {"numpy==2.3.5"})
            self.assertIsNone(manifest_for(second))


if __name__ == "__main__":
    unittest.main()
