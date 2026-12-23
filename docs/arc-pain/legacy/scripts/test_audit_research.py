"""Test structural audit behavior without accessing GitHub or personal data."""
import shutil
import tempfile
import unittest
from pathlib import Path
from audit_research import (
    ROOT, OLD_PREFIX, audit, audit_programme, audit_resource_rows, check_readme,
    audit_manuscript_citations,
    ensure_unique, local_markdown_target, require_file, resolve_path, resource_rows,
)

class GovernanceAuditTests(unittest.TestCase):
    def test_citations_resolve_declared_resources_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            paper = root / "paper"
            sections = paper / "sections"
            sections.mkdir(parents=True)
            (root / "references.bib").write_text("@article{shared,}\n", encoding="utf-8")
            (paper / "references.bib").write_text("@article{local,}\n", encoding="utf-8")
            (paper / "unused.bib").write_text("@article{unused,}\n", encoding="utf-8")
            main = paper / "main.tex"
            main.write_text("\\addbibresource{../references.bib}\n"
                            "\\addbibresource{references.bib}\n"
                            "% \\addbibresource{unused.bib}\n", encoding="utf-8")
            section = sections / "one.tex"
            section.write_text("\\parencite{shared,local}\n% \\cite{commented}\n",
                               encoding="utf-8")
            errors = []
            audit_manuscript_citations(paper, errors)
            self.assertEqual(errors, [])
            section.write_text("\\cite{unused,missing}", encoding="utf-8")
            errors = []
            audit_manuscript_citations(paper, errors)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any("citation missing unused" in e for e in errors))
            self.assertTrue(any("citation missing missing" in e for e in errors))
            (paper / "references.bib").unlink()
            errors = []
            audit_manuscript_citations(paper, errors)
            self.assertTrue(any("missing or invalid bibliography references.bib" in e for e in errors))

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

    def test_current_programme_passes(self):
        errors = audit_programme()
        self.assertEqual(errors, [], "\n".join(errors))

    def test_historical_programme_and_manuscript_aliases(self):
        repo = ROOT.parents[2]
        for alias, target in (
            ("manuscripts/PROGRAM.md", repo / "docs/arc-pain/PROGRAM.md"),
            ("manuscripts/README.md", repo / "manuscripts/README.md"),
            ("protocols/M04/extraction_schema.csv",
             repo / "manuscripts/MSC-PAIN-P04/extraction_schema.csv"),
        ):
            with self.subTest(alias=alias):
                self.assertEqual(resolve_path(ROOT, alias), target)
                self.assertTrue(target.is_file())

    def test_local_links_distinguish_archived_and_active_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            source = repo / "README.md"
            target = repo / "target ü.md"
            target.write_text("# Section\n", encoding="utf-8")
            errors = []
            self.assertEqual(local_markdown_target(repo, source, "target%20%C3%BC.md#section", errors),
                             target.name)
            archived = ("https://github.com/MatPomGit/arc-neuro/blob/"
                        "3811bcee84951cb98197af4019de7bd72582c784/"
                        + OLD_PREFIX + "README.md")
            self.assertIsNone(local_markdown_target(repo, source, archived, errors))
            self.assertEqual(errors, [])
            active = "https://github.com/MatPomGit/arc-neuro/blob/main/" + OLD_PREFIX + "README.md"
            self.assertIsNone(local_markdown_target(repo, source, active, errors))
            self.assertIsNone(local_markdown_target(repo, source, OLD_PREFIX + "README.md", errors))
            self.assertIsNone(local_markdown_target(repo, source, "../outside.md", errors))
            self.assertIsNone(local_markdown_target(repo, source, "target%20%C3%BC.md#missing", errors))
            self.assertEqual(len(errors), 4)

    def test_register_rejects_missing_duplicate_or_detached_resources(self):
        repo = ROOT.parents[2]
        errors = []
        rows = resource_rows(repo, errors)
        self.assertEqual(errors, [])
        rows.append(dict(rows[0]))
        rows[1]["path"] = "docs/arc-pain/absent.md"
        rows[1]["applicable_articles"] = ""
        moved = next(row for row in rows if row["provenance"] == "moved_pr168")
        moved["original_blob_sha"] = "0" * 40
        audit_resource_rows(repo, rows, errors)
        for diagnostic in ("duplicate resource ID", "duplicate resource path", "missing or invalid resource path",
                           "orphan resource", "migrated provenance does not match"):
            self.assertTrue(any(diagnostic in error for error in errors), diagnostic)

    def test_readme_rejects_registry_scope_drift(self):
        repo = ROOT.parents[2]
        errors = []
        rows = resource_rows(repo, errors)
        row = next(row for row in rows if "P07" in row["readme_articles"].split(";"))
        row["readme_label"] = "Changed unexpectedly"
        check_readme(repo, "P07", rows, errors)
        self.assertTrue(any("README resource links do not match register" in error for error in errors))

    def test_generated_local_manifest_is_not_unregistered(self):
        repo = ROOT.parents[2]
        with tempfile.TemporaryDirectory() as tmp:
            fixture = Path(tmp)
            shutil.copytree(repo / "docs/arc-pain", fixture / "docs/arc-pain")
            for paper in sorted((repo / "manuscripts").glob("MSC-PAIN-P*")):
                shutil.copytree(paper, fixture / "manuscripts" / paper.name)
            generated = fixture / "docs/arc-pain/legacy/simulations/results/_local/evidence_manifest.json"
            generated.parent.mkdir(parents=True, exist_ok=True)
            generated.write_text("{}", encoding="utf-8")
            errors = []
            rows = resource_rows(fixture, errors)
            audit_resource_rows(fixture, rows, errors)
            self.assertEqual(errors, [], "\n".join(errors))
