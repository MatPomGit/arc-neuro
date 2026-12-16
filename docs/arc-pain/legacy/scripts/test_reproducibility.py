"""Run as: python -m unittest discover -s scripts -p 'test_*.py' -v."""
import tempfile
import unittest
from pathlib import Path

from create_evidence_manifest import REPO, SOURCES, file_hash, generate
from check_manuscripts import missing_files
from verify_synthetic_baselines import verify


class EvidenceProvenanceTests(unittest.TestCase):
    def test_deterministic_baselines(self):
        self.assertEqual(verify(), [])

    def test_canonical_source_layout(self):
        self.assertEqual(missing_files(), [])
        manifest = generate()
        self.assertEqual([entry["path"] for entry in manifest["files"]], list(SOURCES))
        for entry in manifest["files"]:
            self.assertEqual(entry["sha256"], file_hash(REPO / entry["path"]))

    def test_local_file_manifest(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            source = root / "example.json"
            source.write_text('{"evidence":"synthetic"}', encoding="utf8")
            doc = generate(root, ["example.json"])
            self.assertEqual(doc["classification"], "synthetic_software_control")
            self.assertIs(doc["experimental_or_human_validation"], False)
            self.assertIs(doc["generated_run_performed_by_this_script"], False)
            self.assertEqual(doc["files"][0]["sha256"], file_hash(source))

    def test_manifest_rejects_missing_or_escaping_input(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            for relative in ("missing.json", "../another.json"):
                with self.assertRaises(ValueError):
                    generate(root, [relative])


if __name__ == "__main__":
    unittest.main()
