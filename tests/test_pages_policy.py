"""Fail-closed public Pages source and editorial-leak regression tests."""
from __future__ import annotations
import importlib.util
import json
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("arc_neuro_pages", ROOT / "scripts/validate_pages.py")
validator = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(validator)


class PagesPolicyTests(unittest.TestCase):
    def fixture(self, tmp: str) -> Path:
        target = Path(tmp) / "xr"
        shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(
            ".git", ".venv", "__pycache__", "build"))
        return target

    def test_curated_site_passes(self):
        self.assertEqual([], validator.check_pages(ROOT))
    def test_explicitly_allowlisted_new_page_is_accepted(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            policy = root / "config/pages-policy.json"
            data = json.loads(policy.read_text(encoding="utf-8"))
            data["public_files"].append("synthetic-public-example.md")
            policy.write_text(json.dumps(data), encoding="utf-8")
            (root / "site/synthetic-public-example.md").write_text(
                "# Synthetic public example\n", encoding="utf-8")
            self.assertEqual([], validator.check_pages(root))

    def test_internal_docs_source_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            p = root / "mkdocs.yml"
            p.write_text(p.read_text().replace("docs_dir: site", "docs_dir: docs"))
            self.assertTrue(any("isolated docs_dir/site" in e for e in validator.check_pages(root)))

    def test_unlisted_file_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            (root / "site/notes.md").write_text("Research notes", encoding="utf-8")
            self.assertIn("PAGES NOT APPROVED: notes.md", validator.check_pages(root))

    def test_agent_instruction_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            (root / "site/index.md").write_text("Agent: wykonaj ten kod", encoding="utf-8")
            self.assertIn("PAGES EDITORIAL OR AGENT CONTENT: index.md", validator.check_pages(root))

    def test_editorial_note_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            for note in (
                "Uwagi redakcyjne: napisz dalej",
                "Uwagi edytorskie: zmienić opis",
                "Polecenie dla właściciela: popraw opis",
                "Autorze, uzupełnij opis",
                "<!-- Notatka dla właściciela: sprawdź tekst -->",
                "Note for the author: revise the abstract",
            ):
                with self.subTest(note=note):
                    (root / "site/index.md").write_text(note, encoding="utf-8")
                    self.assertIn("PAGES EDITORIAL OR AGENT CONTENT: index.md", validator.check_pages(root))
            (root / "site/index.md").write_text(
                "Badania nad zachowaniem agentów AI i decyzjami autorów.", encoding="utf-8")
            self.assertEqual([], validator.check_pages(root))

    def test_public_internal_link_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            (root / "site/index.md").write_text("[protokół](../manuscripts/P01/README.md)", encoding="utf-8")
            self.assertIn("PAGES INTERNAL REFERENCE: index.md", validator.check_pages(root))

    def test_contributing_disallowed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            p = root / "config/pages-policy.json"
            data = json.loads(p.read_text())
            data["public_files"].append("CONTRIBUTING.md")
            p.write_text(json.dumps(data))
            self.assertIn("PAGES POLICY: unsafe public file allowlist", validator.check_pages(root))

    def test_symlink_to_private_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            (root / "site/raw.md").symlink_to(root / "AGENTS.md")
            self.assertIn("PAGES SYMLINK: raw.md", validator.check_pages(root))

    def test_unreviewed_plugin_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            p = root / "mkdocs.yml"
            p.write_text(p.read_text() + "\nplugins: [search]\n")
            self.assertIn("PAGES CONFIG: unreviewed or duplicate config key", validator.check_pages(root))

    def test_traversal_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            p = root / "config/pages-policy.json"
            data = json.loads(p.read_text())
            data["public_files"].append("../docs/index.md")
            p.write_text(json.dumps(data))
            self.assertIn("PAGES POLICY: unsafe public file allowlist", validator.check_pages(root))

    def test_private_key_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            (root / "site/index.md").write_text(
                "-----BEGIN OPENSSH PRIVATE KEY-----", encoding="utf-8")
            self.assertIn("PAGES EDITORIAL OR AGENT CONTENT: index.md", validator.check_pages(root))

    def test_never_auto_deploy(self):
        workflow = ROOT / ".github/workflows/arc-contract-tests.yml"
        text = workflow.read_text(encoding="utf-8")
        self.assertNotIn("actions/deploy-pages", text)
        self.assertNotIn("actions/upload-pages-artifact", text)
        self.assertNotIn("pages: write", text)
        self.assertNotIn("pages:write", text)


    def test_pages_deployment_is_manual_only(self):
        workflow = (ROOT / ".github/workflows/pages-publish.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", workflow)
        self.assertNotIn("\\n  push:", workflow)
        self.assertNotIn("\\n  pull_request:", workflow)
        self.assertIn("inputs.publication_authorized == true", workflow)
        self.assertIn("github.ref == 'refs/heads/main'", workflow)
        self.assertIn("scripts/verify_site_output.py build/site", workflow)

    def test_public_project_catalog_is_separate(self):
        self.assertTrue((ROOT / "site/projects.md").is_file())
        self.assertFalse((ROOT / "docs/projects.md").exists())
        source = (ROOT / "scripts/build_public_catalog.py").read_text(encoding="utf-8")
        self.assertIn('root/"site/projects.md"', source)
        self.assertNotIn('root/"docs/projects.md"', source)

    def test_private_project_identifiers_never_in_public_files(self):
        index = (ROOT / "site/index.md").read_text(encoding="utf-8")
        projects = (ROOT / "site/projects.md").read_text(encoding="utf-8")
        self.assertNotIn("MSC-AAL-P08", index + projects)
        self.assertNotIn("MatPomGit/devices", index + projects)
        self.assertNotIn("AGENTS.md", index + projects)

    def test_pages_source_cannot_be_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self.fixture(tmp)
            shutil.rmtree(root / "site")
            (root / "site").symlink_to(root / "docs", target_is_directory=True)
            self.assertIn("PAGES SOURCE: missing or unsafe directory", validator.check_pages(root))

if __name__ == "__main__":
    unittest.main()
