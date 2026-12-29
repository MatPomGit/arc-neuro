"""Discovery and dependency selection must support portfolio growth."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from run_manuscript_ci import discover, manifest_for, requirements, suite_workdirs
from article_metadata import read_document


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

    def test_pain_shared_suites_stay_in_ci(self):
        root = Path(__file__).resolve().parents[1]
        legacy = root / "docs/arc-pain/legacy"
        self.assertTrue((root / "docs/arc-pain/PROGRAM.md").is_file())
        self.assertFalse((root / "manuscripts/MSC-PAIN-P01" / "all_pain_manuscripts").exists())
        self.assertFalse((root / "manuscripts/MSC-PAIN-P01/PROGRAM.md").exists())
        self.assertTrue({legacy / "scripts", legacy / "simulations/tests"} <= set(discover(root)))
        for number in range(1, 11):
            readme = root / f"manuscripts/MSC-PAIN-P{number:02}/README.md"
            self.assertIn("../../docs/arc-pain/PROGRAM.md", read_document(readme.parent, "README.md"))

    def test_explicit_shared_suite_is_discovered_and_required(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            suite = root / "docs/arc-pain/legacy/simulations/tests"
            suite.mkdir(parents=True)
            test = suite / "test_example.py"
            test.touch()
            policy = {"shared_suites": [suite.relative_to(root).as_posix()]}
            self.assertEqual(discover(root, policy), [suite])
            test.unlink()
            with self.assertRaises(ValueError):
                discover(root, policy)
            with self.assertRaises(ValueError):
                discover(root, {"shared_suites": ["../outside"]})

    def test_suite_workdirs_require_discovered_suite_and_parent(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            parent = root / "manuscripts/MSC-SYNTH-P01/simulations"
            suite = parent / "tests"
            suite.mkdir(parents=True)
            (suite / "test_example.py").touch()
            key = suite.relative_to(root).as_posix()
            value = parent.relative_to(root).as_posix()
            suites = discover(root)
            self.assertEqual(suite_workdirs(root, {"suite_workdirs": {key: value}}, suites), {suite: parent})
            self.assertEqual(suite_workdirs(root, {}, suites), {})
            with self.assertRaises(ValueError):
                suite_workdirs(root, {"suite_workdirs": {key: "."}}, suites)
            with self.assertRaises(ValueError):
                suite_workdirs(root, {"suite_workdirs": {"missing": value}}, suites)


if __name__ == "__main__":
    unittest.main()
