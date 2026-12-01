"""Validate catalogue identity and source alignment; stages may evolve with evidence."""
import json
from pathlib import Path
import unittest

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    Draft202012Validator = None

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas/paper.v3.schema.json").read_text(encoding="utf-8"))
CATALOG = json.loads((ROOT / "manuscripts/catalog.json").read_text(encoding="utf-8"))["papers"]


class V3MetadataTests(unittest.TestCase):
    def test_exact_record_coverage(self):
        expected = {p["id"] for p in CATALOG}
        self.assertEqual(len(expected), len(CATALOG))
        actual = {p.parent.name for p in (ROOT / "manuscripts").glob("MSC-*/paper.json")}
        self.assertEqual(actual, expected)

    def test_metadata_preserves_identity_and_source(self):
        for old in CATALOG:
            ident = old["id"]
            with self.subTest(id=ident):
                folder = ROOT / "manuscripts" / ident
                path = folder / "paper.json"
                self.assertFalse(path.is_symlink())
                record = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(set(SCHEMA["required"]) - set(record), set())
                self.assertEqual(set(record) - set(SCHEMA["properties"]), set())
                for key in ("id", "title", "area"):
                    self.assertEqual(record[key], old[key])
                self.assertEqual(record["schema_version"], 3)
                for key in ("research_state", "publication_stage", "relation"):
                    self.assertIn(record[key], SCHEMA["properties"][key]["enum"])
                self.assertEqual(record["manuscript"]["path"], old["manuscript_path"])
                self.assertEqual(old["manuscript_path"], f"manuscripts/{ident}/main.tex")
                self.assertTrue((ROOT / old["manuscript_path"]).is_file())
                self.assertIs(type(record["public_listing"]), bool)
                # Evidence requirements follow the schema; no stage is frozen by this test.
                # A listing request is not publication approval; the project gate is separate.
                if record["publication_stage"] in {"submitted", "accepted", "published"}:
                    self.assertIsInstance(record["stage_evidence"], dict)
                self.assertEqual(set(record["dependencies"]), {"tools", "equipment", "datasets"})
                for group in record["dependencies"].values():
                    self.assertIsInstance(group, list)

    @unittest.skipIf(Draft202012Validator is None, "Run in the existing schema CI environment")
    def test_local_listing_flag_is_not_frozen(self):
        validator = Draft202012Validator(SCHEMA, format_checker=FormatChecker())
        sample = next(record for paper in CATALOG
                      if (record := json.loads((ROOT / paper["readme_path"]).with_name("paper.json").read_text(encoding="utf-8")))["owner"].get("mode") == "local")
        for value in (False, True):
            self.assertTrue(validator.is_valid({**sample, "public_listing": value}))
        self.assertFalse(validator.is_valid({**sample, "public_listing": "true"}))

    @unittest.skipIf(Draft202012Validator is None, "Run in the existing schema CI environment")
    def test_publication_stage_requires_matching_evidence(self):
        validator = Draft202012Validator(SCHEMA, format_checker=FormatChecker())
        sample = json.loads((ROOT / CATALOG[0]["readme_path"]).with_name("paper.json").read_text(encoding="utf-8"))
        sample["public_listing"] = False
        for stage, kind in (("submitted", "submission_receipt"),
                            ("accepted", "editorial_decision"),
                            ("published", "publication_record")):
            with self.subTest(stage=stage):
                evidence = {"kind": kind, "sha256": "a" * 64, "checked_on": "2026-01-01"}
                candidate = {**sample, "publication_stage": stage, "stage_evidence": evidence}
                self.assertTrue(validator.is_valid(candidate))
                self.assertFalse(validator.is_valid({**candidate, "stage_evidence": None}))
                self.assertFalse(validator.is_valid({**candidate, "stage_evidence": {**evidence, "sha256": "invalid"}}))
                self.assertFalse(validator.is_valid({**candidate, "stage_evidence": {**evidence, "kind": "publication_record" if kind != "publication_record" else "submission_receipt"}}))


if __name__ == "__main__":
    unittest.main()
