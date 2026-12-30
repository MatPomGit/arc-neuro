"""Regression tests for local PDF export; no TeX installation required."""
import json
import os
import shutil
import sys
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from compile_manuscripts import compile_all, valid_pdf


class LocalPDFTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        integrity = patch("compile_manuscripts.valid_pdf", return_value=True)
        integrity.start()
        self.addCleanup(integrity.stop)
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
                        if a.startswith("-outdir=")))
        stem = Path(command[-1]).stem
        (out / f"{stem}.pdf").write_bytes(b"%PDF-1.4\n" + b"x" * 400)
        (out / f"{stem}.aux").write_text("temporary")
        (out / f"{stem}.log").write_text("complete")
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

    def test_local_build_stages_under_build_and_cleans_run_directory(self):
        for p in self.papers:
            (p / (p.name + ".pdf")).write_bytes(b"existing")
        roots = set()
        def build(command, **kwargs):
            destination = Path(next(a.split("=", 1)[1] for a in command
                                    if a.startswith("-outdir=")))
            self.assertTrue(destination.is_relative_to(self.root / "build"))
            roots.add(destination.relative_to(self.root / "build").parts[0])
            return self.fake_build(command, **kwargs)
        with patch("compile_manuscripts.shutil.which", return_value="/fake/tex"), \
             patch("compile_manuscripts.subprocess.run", side_effect=build):
            self.assertEqual(compile_all(self.root, in_place=True), [])
        self.assertEqual(len(roots), 1)
        self.assertEqual(list((self.root / "build").iterdir()), [])
        for p in self.papers:
            self.assertTrue((p / (p.name + ".pdf")).read_bytes().startswith(b"%PDF-"))

    def test_unsafe_build_directory_rejected_before_compilation(self):
        (self.root / "build").write_text("not a directory")
        with patch("compile_manuscripts.shutil.which", return_value="/fake/tex"), \
             patch("compile_manuscripts.subprocess.run") as run:
            self.assertTrue(compile_all(self.root, in_place=True))
            run.assert_not_called()

    def test_failed_candidate_export_leaves_no_candidate_directory(self):
        destination = self.root / "build" / "pdf-test"
        for p in self.papers:
            (p / (p.name + ".pdf")).write_bytes(b"existing")
        def build(command, **kwargs):
            if kwargs["cwd"] == self.papers[0]:
                return self.fake_build(command, **kwargs)
            return subprocess.CompletedProcess(command, 1, "! Error.")
        with patch("compile_manuscripts.shutil.which", return_value="/fake/tex"), \
             patch("compile_manuscripts.subprocess.run", side_effect=build):
            self.assertTrue(compile_all(self.root, pdf_dir=destination))
        self.assertFalse(destination.exists())
        for p in self.papers:
            self.assertEqual((p / (p.name + ".pdf")).read_bytes(), b"existing")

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
        self.assertEqual(list((self.root / "build").iterdir()), [])

    def test_one_success_one_failure_updates_only_success(self):
        for p in self.papers:
            (p / (p.name + ".pdf")).write_bytes(b"previous")
        def build(command, **kwargs):
            if kwargs["cwd"] == self.papers[0]:
                return self.fake_build(command, **kwargs)
            return subprocess.CompletedProcess(command, 1, "! Error.")
        with patch("compile_manuscripts.shutil.which", return_value="/fake/tex"), \
             patch("compile_manuscripts.subprocess.run", side_effect=build):
            self.assertTrue(compile_all(self.root, in_place=True))
        first, second = self.papers
        self.assertTrue((first / (first.name + ".pdf")).read_bytes().startswith(b"%PDF-"))
        self.assertEqual((second / (second.name + ".pdf")).read_bytes(), b"previous")

    def test_interruption_after_first_article_preserves_completed_pdf(self):
        first, second = self.papers
        for p in self.papers:
            (p / (p.name + ".pdf")).write_bytes(b"previous")
        def build(command, **kwargs):
            if kwargs["cwd"] == second:
                self.assertTrue((first / (first.name + ".pdf")).read_bytes().startswith(b"%PDF-"))
                self.assertEqual((second / (second.name + ".pdf")).read_bytes(), b"previous")
                raise KeyboardInterrupt
            return self.fake_build(command, **kwargs)
        with patch("compile_manuscripts.shutil.which", return_value="/fake/tex"), \
             patch("compile_manuscripts.subprocess.run", side_effect=build):
            with self.assertRaises(KeyboardInterrupt):
                compile_all(self.root, in_place=True)
        self.assertTrue((first / (first.name + ".pdf")).read_bytes().startswith(b"%PDF-"))
        self.assertEqual((second / (second.name + ".pdf")).read_bytes(), b"previous")

    def test_invalid_source_encoding_does_not_block_healthy_pdf(self):
        first, second = self.papers
        for p in self.papers:
            (p / (p.name + ".pdf")).write_bytes(b"previous")
        # A healthy source sorts first, so it must still be installed before the later error.
        (second / "main.tex").write_bytes(b"\xff")
        with patch("compile_manuscripts.shutil.which", return_value="/fake/tex"), \
             patch("compile_manuscripts.subprocess.run", side_effect=self.fake_build):
            errors = compile_all(self.root, in_place=True)
        self.assertTrue(any("UnicodeDecodeError" in error for error in errors))
        self.assertTrue((first / (first.name + ".pdf")).read_bytes().startswith(b"%PDF-"))
        self.assertEqual((second / (second.name + ".pdf")).read_bytes(), b"previous")

    def test_source_output_directory_error_does_not_block_healthy_pdf(self):
        first, second = self.papers
        for p in self.papers:
            (p / (p.name + ".pdf")).write_bytes(b"previous")
        mkdir = Path.mkdir
        def fail_one(path, *args, **kwargs):
            if path.name == second.name and path.is_relative_to(self.root / "build"):
                raise PermissionError("test source directory error")
            return mkdir(path, *args, **kwargs)
        with patch("compile_manuscripts.shutil.which", return_value="/fake/tex"), \
             patch("compile_manuscripts.subprocess.run", side_effect=self.fake_build), \
             patch.object(Path, "mkdir", fail_one):
            errors = compile_all(self.root, in_place=True)
        self.assertTrue(any("PermissionError" in error for error in errors))
        self.assertTrue((first / (first.name + ".pdf")).read_bytes().startswith(b"%PDF-"))
        self.assertEqual((second / (second.name + ".pdf")).read_bytes(), b"previous")

    def test_invalid_pdf_does_not_replace_old_or_block_healthy_pdf(self):
        first, second = self.papers
        for p in self.papers:
            (p / (p.name + ".pdf")).write_bytes(b"previous")
        with patch("compile_manuscripts.shutil.which", return_value="/fake/tex"), \
             patch("compile_manuscripts.subprocess.run", side_effect=self.fake_build), \
             patch("compile_manuscripts.valid_pdf", side_effect=[False, True]):
            errors = compile_all(self.root, in_place=True)
        self.assertTrue(any("PDF integrity validation failed" in error for error in errors))
        self.assertEqual((first / (first.name + ".pdf")).read_bytes(), b"previous")
        self.assertTrue((second / (second.name + ".pdf")).read_bytes().startswith(b"%PDF-"))

    def test_pdfinfo_missing_preserves_previous_pdfs(self):
        for p in self.papers:
            (p / (p.name + ".pdf")).write_bytes(b"previous")
        with patch("compile_manuscripts.shutil.which",
                   side_effect=lambda name: None if name == "pdfinfo" else "/fake/tex"), \
             patch("compile_manuscripts.subprocess.run") as run:
            self.assertTrue(compile_all(self.root, in_place=True))
            run.assert_not_called()
        for p in self.papers:
            self.assertEqual((p / (p.name + ".pdf")).read_bytes(), b"previous")

    def test_partial_staging_copy_never_replaces_previous_pdf(self):
        for p in self.papers:
            (p / (p.name + ".pdf")).write_bytes(b"previous")
        first, second = self.papers
        copyfile = shutil.copyfile
        def copy(src, dst):
            if Path(dst).parent.name.startswith(".arc-pdf-") and Path(dst).name == first.name + ".pdf":
                Path(dst).write_bytes(b"partial")
                raise OSError("copy failed")
            return copyfile(src, dst)
        with patch("compile_manuscripts.shutil.which", return_value="/fake/tex"), \
             patch("compile_manuscripts.subprocess.run", side_effect=self.fake_build), \
             patch("compile_manuscripts.shutil.copyfile", side_effect=copy):
            self.assertTrue(compile_all(self.root, in_place=True))
        self.assertEqual((first / (first.name + ".pdf")).read_bytes(), b"previous")
        self.assertTrue((second / (second.name + ".pdf")).read_bytes().startswith(b"%PDF-"))

    def test_catalog_mismatch_and_malformed_catalog_preserve_all(self):
        for p in self.papers:
            (p / (p.name + ".pdf")).write_bytes(b"previous")
        catalog = self.root / "manuscripts/catalog.json"
        with patch("compile_manuscripts.shutil.which", return_value="/fake/tex"), \
             patch("compile_manuscripts.subprocess.run") as run:
            for content in ('{"papers":[{"id":"MSC-TEST-P01"}]}', '{"papers":[{}]}', 'bad-json'):
                catalog.write_text(content)
                self.assertTrue(compile_all(self.root, in_place=True))
                run.assert_not_called()
        for p in self.papers:
            self.assertEqual((p / (p.name + ".pdf")).read_bytes(), b"previous")

    def test_unresolved_reference_in_log_is_rejected(self):
        def build(command, **kwargs):
            result = self.fake_build(command, **kwargs)
            out = Path(next(a.split("=", 1)[1] for a in command
                            if a.startswith("-outdir=")))
            (out / "main.log").write_text("LaTeX Warning: There were undefined references.")
            return result
        with patch("compile_manuscripts.shutil.which", return_value="/fake/tex"), \
             patch("compile_manuscripts.subprocess.run", side_effect=build):
            self.assertTrue(compile_all(self.root, in_place=True))
        self.assertFalse(any((p / (p.name + ".pdf")).exists() for p in self.papers))

    def test_output_symlink_rejected_without_blocking_healthy_file(self):
        p = self.papers[0]
        target = self.root / "external.pdf"
        target.write_bytes(b"untouched")
        (p / (p.name + ".pdf")).symlink_to(target)
        with patch("compile_manuscripts.shutil.which", return_value="/fake/pdflatex"), \
             patch("compile_manuscripts.subprocess.run", side_effect=self.fake_build) as run:
            self.assertTrue(compile_all(self.root, in_place=True))
            run.assert_called_once()
            self.assertEqual(run.call_args.kwargs["cwd"], self.papers[1])
        self.assertEqual(target.read_bytes(), b"untouched")
        self.assertTrue((p / (p.name + ".pdf")).is_symlink())
        second = self.papers[1]
        self.assertTrue((second / (second.name + ".pdf")).read_bytes().startswith(b"%PDF-"))

    def test_latexmk_windows_crash_falls_back_to_direct_build(self):
        def build(command, **kwargs):
            if command and command[0].endswith("latexmk"):
                return subprocess.CompletedProcess(
                    command, 4294967295,
                    "Corrupted regexp opcode 240 > 111 at latexmk.pl")
            out = Path(next(a.split("=", 1)[1] for a in command
                            if a.startswith("-output-directory=")))
            (out / "main.pdf").write_bytes(b"%PDF-1.4\n" + b"x" * 400)
            (out / "main.log").write_text("complete")
            if "biber" not in command:
                (out / "main.aux").write_text("temporary")
            return subprocess.CompletedProcess(command, 0, "")

        with patch("compile_manuscripts.shutil.which",
                   side_effect=lambda name: f"/fake/{name}") , \
             patch("compile_manuscripts.subprocess.run", side_effect=build):
            self.assertEqual(compile_all(self.root, in_place=True), [])

    def test_submission_wrappers_are_checked_but_not_exported(self):
        names = ("abstract_submission.tex", "anonymous_manuscript.tex", "title_page.tex")
        first = self.papers[0]
        for name in names:
            (first / name).write_text(r"\documentclass{article}")
        calls = []
        def build(command, **kwargs):
            calls.append((kwargs["cwd"], command[-1]))
            return self.fake_build(command, **kwargs)
        with patch("compile_manuscripts.shutil.which", return_value="/fake/tex"), \
             patch("compile_manuscripts.subprocess.run", side_effect=build):
            self.assertEqual(compile_all(self.root, in_place=True), [])
        self.assertEqual({name for folder, name in calls if folder == first},
                         {"main.tex", *names})
        self.assertEqual(set(p.name for p in first.glob("*.pdf")),
                         {first.name + ".pdf", "figure.pdf"})

    def test_submission_failure_reports_error_and_updates_successful_main_pdfs(self):
        first = self.papers[0]
        (first / "title_page.tex").write_text(r"\documentclass{article}")
        for p in self.papers:
            (p / (p.name + ".pdf")).write_bytes(b"previous")
        def build(command, **kwargs):
            if command[-1] == "title_page.tex":
                return subprocess.CompletedProcess(command, 1, "! Error.")
            return self.fake_build(command, **kwargs)
        with patch("compile_manuscripts.shutil.which", return_value="/fake/tex"), \
             patch("compile_manuscripts.subprocess.run", side_effect=build):
            self.assertTrue(any("title_page.tex" in err for err in
                                compile_all(self.root, in_place=True)))
        for p in self.papers:
            self.assertTrue((p / (p.name + ".pdf")).read_bytes().startswith(b"%PDF-"))

    def test_launcher_is_executable_and_has_valid_shell_syntax(self):
        if os.name == "nt":
            self.skipTest("The POSIX build-pdfs.sh launcher is not executable on Windows")
        launcher = ROOT / "build-pdfs.sh"
        self.assertTrue(launcher.stat().st_mode & 0o111)
        subprocess.run(["sh", "-n", str(launcher)], check=True)



class PDFIntegrityTests(unittest.TestCase):
    def test_pdfinfo_requires_parse_success_and_nonzero_page_count(self):
        for code, output, expected in (
            (0, "Pages: 2\n", True),
            (0, "Pages: 0\n", False),
            (0, "Unrecognized output", False),
            (1, "Pages: 2\n", False),
        ):
            with self.subTest(code=code, output=output), patch(
                "compile_manuscripts.subprocess.run",
                return_value=subprocess.CompletedProcess([], code, output),
            ) as run:
                self.assertEqual(valid_pdf("pdfinfo", Path("test.pdf"), 5), expected)
                self.assertEqual(run.call_args.args[0], ["pdfinfo", "test.pdf"])


class LauncherTests(unittest.TestCase):
    @unittest.skipUnless(os.name == "nt", "Actual cmd.exe integration requires Windows")
    def test_windows_launcher_from_unrelated_directory_and_path_with_spaces(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            root = directory / "repository with spaces"
            scripts = root / "scripts"
            scripts.mkdir(parents=True)
            launcher = root / "build-pdfs.bat"
            shutil.copyfile(ROOT / "build-pdfs.bat", launcher)
            (scripts / "compile_manuscripts.py").write_text(
                "import sys\nfrom pathlib import Path\n"
                "assert Path.cwd() == Path(__file__).resolve().parents[1]\n"
                "assert sys.argv[1:] == ['--root', '.', '--in-place']\n"
                "sys.exit(7)\n", encoding="utf-8")
            result = subprocess.run(f'cmd.exe /d /s /c ""{launcher}""',
                                    cwd=directory, capture_output=True, text=True)
            self.assertEqual(result.returncode, 7, result.stdout + result.stderr)

    @unittest.skipIf(os.name == "nt",
                     "Launcher integration requires a POSIX shell")
    def test_headless_terminal_failure_and_explicit_terminal(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            marker = directory / "called"
            notice = directory / "notice"
            scripts = {
                "x-terminal-emulator": "#!/bin/sh\nexit 42\n",
                "python3": '#!/bin/sh\nprintf "%s\\n" "$@" > "$MARKER"\n',
                "notify-send": '#!/bin/sh\nprintf notified > "$NOTICE"\n',
            }
            for name, source in scripts.items():
                path = directory / name
                path.write_text(source)
                path.chmod(0o755)
            env = dict(os.environ, PATH=f"{directory}{os.pathsep}{os.environ['PATH']}",
                       DISPLAY=":synthetic", MARKER=str(marker), NOTICE=str(notice))
            launcher = str(ROOT / "build-pdfs.sh")
            result = subprocess.run([launcher], env=env, capture_output=True, text=True)
            self.assertEqual(result.returncode, 42)
            self.assertIn("exit 42", result.stderr)
            self.assertTrue(notice.exists())
            self.assertFalse(marker.exists())
            result = subprocess.run([launcher, "--terminal"], env=env,
                                    capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(marker.read_text().splitlines(), [
                "-B", str(ROOT / "scripts/compile_manuscripts.py"),
                "--root", str(ROOT), "--in-place"])
            marker.unlink()
            env["DISPLAY"] = env["WAYLAND_DISPLAY"] = ""
            result = subprocess.run([launcher], env=env, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(marker.exists())


@unittest.skipUnless(os.environ.get("ARC_REQUIRE_TEX") == "1",
                     "Real TeX integration runs explicitly after TeX installation")
class RealTeXExportTests(unittest.TestCase):
    def test_real_bibliography_crossrefs_export_and_failure_cleanup(self):
        for tool in ("latexmk", "pdflatex", "biber", "pdfinfo"):
            self.assertIsNotNone(shutil.which(tool), f"Required TeX tool missing: {tool}")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            plain = root / "manuscripts/MSC-TEST-P01"
            cited = root / "manuscripts/MSC-TEST-P02"
            for p in (plain, cited):
                p.mkdir(parents=True)
                (p / (p.name + ".pdf")).write_bytes(b"old")
                (p / (p.name + "-v1.0.0.pdf")).write_bytes(b"historical")
            (root / "manuscripts/catalog.json").write_text(json.dumps({
                "papers": [{"id": p.name} for p in (plain, cited)]}))
            (plain / "main.tex").write_text(
                r"\documentclass{article}\begin{document}"
                r"See Section \ref{sec:test}.\section{Test}\label{sec:test}"
                r"\end{document}")
            (cited / "main.tex").write_text(
                r"\documentclass{article}\usepackage[backend=biber]{biblatex}"
                r"\addbibresource{references.bib}\begin{document}"
                r"\cite{sample}\printbibliography\end{document}")
            (cited / "references.bib").write_text(
                "@article{sample,author={Doe, Jane},title={Test},"
                "journal={Example},year={2026}}")
            before = {p: {f.name: f.read_bytes() for f in p.iterdir()}
                      for p in (plain, cited)}
            self.assertEqual(compile_all(root, in_place=True), [])
            after = {}
            for p in (plain, cited):
                pdf = p / (p.name + ".pdf")
                after[p] = pdf.read_bytes()
                self.assertTrue(after[p].startswith(b"%PDF-"))
                self.assertEqual(set(before[p]), {f.name for f in p.iterdir()})
                for name, data in before[p].items():
                    if name != pdf.name:
                        self.assertEqual((p / name).read_bytes(), data)
            (cited / "main.tex").write_text(
                r"\documentclass{article}\begin{document}"
                r"\ref{missing}\end{document}")
            errors = compile_all(root, in_place=True)
            self.assertTrue(any(cited.name in error for error in errors), errors)
            self.assertEqual((cited / (cited.name + ".pdf")).read_bytes(), after[cited])
            self.assertTrue((plain / (plain.name + ".pdf")).read_bytes().startswith(b"%PDF-"))
            for p in (plain, cited):
                self.assertEqual(set(before[p]), {f.name for f in p.iterdir()})


if __name__ == "__main__":
    unittest.main()
