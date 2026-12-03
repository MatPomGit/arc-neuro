"""Regression tests for local PDF export; no TeX installation required."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from compile_manuscripts import compile_all


class LocalPDFTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.papers = []
        for id_ in ("MSC-TEST-P01", "MSC-TEST-P02"):
            folder = self.root / "manuscripts" / id_
            folder.mkdir(parents=True)
            (folder / "main.tex").write_text(r"\documentclass{article}")
            (folder / "references.bib").write_text("source")
            (folder / "figure.pdf").write_bytes(b"figure")
            self.papers.append(folder)
        (self.root / "manuscripts/catalog.json").write_text(json.dumps({
            "papers": [{"id": p.name} for p in self.papers]}))

    def fake_build(self, command, **kwargs):
        out = Path(next(a.split("=", 1)[1] for a in command
                        if a.startswith("-output-directory=")))
        (out / "main.pdf").write_bytes(b"%PDF-1.4\n" + b"x" * 400)
        (out / "main.aux").write_text("temporary")
        return subprocess.CompletedProcess(command, 0, "")

    def test_build_replaces_only_id_pdfs_and_cleans_temporary_files(self):
        for p in self.papers:
            (p / (p.name + ".pdf")).write_bytes(b"old")
            (p / (p.name + "-v1.0.0.pdf")).write_bytes(b"historical")
        with patch("compile_manuscripts.shutil.which", return_value="/fake/pdflatex"), \
             patch("compile_manuscripts.subprocess.run", side_effect=self.fake_build):
            self.assertEqual(compile_all(self.root, in_place=True), [])
        for p in self.papers:
            self.assertTrue((p / (p.name + ".pdf")).read_bytes().startswith(b"%PDF"))
            self.assertEqual((p / "figure.pdf").read_bytes(), b"figure")
            self.assertEqual((p / "references.bib").read_text(), "source")
            self.assertEqual((p / (p.name + "-v1.0.0.pdf")).read_bytes(), b"historical")
            self.assertEqual({f.name for f in p.iterdir()}, {
                "main.tex", "references.bib", "figure.pdf",
                p.name + ".pdf", p.name + "-v1.0.0.pdf"})

    def test_failed_build_preserves_existing_pdf(self):
        first, second = self.papers
        old = first / (first.name + ".pdf")
        old.write_bytes(b"previous")
        with patch("compile_manuscripts.shutil.which", return_value="/fake/pdflatex"), \
             patch("compile_manuscripts.subprocess.run", side_effect=[
                 subprocess.CompletedProcess([], 1, "! Undefined control sequence."),
                 subprocess.CompletedProcess([], 1, "! Error.")]):
            self.assertTrue(compile_all(self.root, in_place=True))
        self.assertEqual(old.read_bytes(), b"previous")
        self.assertFalse((second / (second.name + ".pdf")).exists())

    def test_output_symlink_rejected_before_compilation(self):
        p = self.papers[0]
        target = self.root / "external.pdf"
        target.write_bytes(b"untouched")
        (p / (p.name + ".pdf")).symlink_to(target)
        with patch("compile_manuscripts.shutil.which", return_value="/fake/pdflatex"), \
             patch("compile_manuscripts.subprocess.run") as run:
            self.assertTrue(compile_all(self.root, in_place=True))
            run.assert_not_called()
        self.assertEqual(target.read_bytes(), b"untouched")

    def test_launcher_is_executable_and_has_valid_shell_syntax(self):
        launcher = ROOT / "build-pdfs.sh"
        self.assertTrue(launcher.stat().st_mode & 0o111)
        subprocess.run(["sh", "-n", str(launcher)], check=True)


if __name__ == "__main__":
    unittest.main()
