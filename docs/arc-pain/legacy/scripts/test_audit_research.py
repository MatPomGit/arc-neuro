"""Test structural audit behavior without accessing GitHub or personal data."""
import tempfile
import unittest
from pathlib import Path
from audit_research import ROOT, audit, ensure_unique, require_file

class GovernanceAuditTests(unittest.TestCase):
    def test_unique_identifiers(self):
        errs = []
        result = ensure_unique([{"id": "M01"}, {"id": "M01"}], "test", errs)
        self.assertEqual(len(result), 1)
        self.assertTrue(any("duplicate" in e for e in errs))
    def test_missing_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            errs = []
            require_file(Path(tmp), "missing.csv", errs, "test")
            self.assertEqual(len(errs), 1)
    def test_invalid_path_type(self):
        errs = []
        require_file(ROOT, None, errs, "test")
        self.assertEqual(len(errs), 1)
    def test_current_repository_passes(self):
        errors = audit()
        self.assertEqual(errors, [], "\n".join(errors))
