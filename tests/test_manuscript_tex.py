"""Validate LaTeX source structure, not the wording or scientific stage of a draft."""
from pathlib import Path
import json
import re
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SEMVER = r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)"
VERSION = re.compile(r"(?<![\w.\-])" + SEMVER + r"(?![\w.])")
INPUT = re.compile(r"\\(?:input|include)\s*\{([^{}]+)\}")


def has_versioned_date(content):
    dates = re.findall(r"\\date\s*\{([^{}]+)\}", content)
    return len(dates) == 1 and VERSION.search(dates[0]) is not None


def expand_source(folder, path, stack=()):
    """Expand literal local inputs; reject traversal, symlinks and cycles."""
    if path in stack or path.is_symlink() or not path.is_file():
        raise ValueError(f"Unsafe, missing or cyclic TeX input: {path}")
    if not path.resolve().is_relative_to(folder.resolve()):
        raise ValueError(f"TeX input outside manuscript: {path}")
    source = re.sub(r"(?<!\\)%[^\n]*", "", path.read_text(encoding="utf-8"))

    def read_input(match):
        relative = Path(match.group(1).strip())
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError(f"Unsafe TeX input: {relative}")
        if not relative.suffix:
            relative = relative.with_suffix(".tex")
        target = folder / relative
        if any(p.is_symlink() for p in (target, *target.parents) if p != folder.parent):
            raise ValueError(f"Symlinked TeX input: {relative}")
        return expand_source(folder, target, stack + (path,))

    return INPUT.sub(read_input, source)


class ManuscriptTexTests(unittest.TestCase):
    def test_versioned_date_accepts_release_increments_and_wording(self):
        for version in ("0.1.1", "0.4.0", "0.10.3", "1.0.0", "12.34.56"):
            for label in ("Szkic naukowy, wersja", "Revised manuscript", "Draft"):
                with self.subTest(version=version, label=label):
                    self.assertTrue(has_versioned_date(
                        r"\date{" + label + " " + version + "}"))

    def test_versioned_date_rejects_malformed_metadata(self):
        for version in ("0.1", "01.2.3", "1.02.3", "1.2.03", "1.2.3.4", "1.2.3abc", "-1.2.3"):
            with self.subTest(version=version):
                self.assertFalse(has_versioned_date(r"\date{Version " + version + "}"))
        self.assertFalse(has_versioned_date(r"\date{Version 1.2.3}\date{Version 1.2.4}"))
        self.assertFalse(has_versioned_date("Version 1.2.3"))

    def test_input_expansion_and_invalid_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            main = folder / "main.tex"
            section = folder / "intro.tex"
            main.write_text(r"\input{intro}", encoding="utf-8")
            section.write_text(r"\section{Any heading}", encoding="utf-8")
            self.assertIn(r"\section{Any heading}", expand_source(folder, main))
            for invalid in (r"\input{../outside}", r"\input{missing}", r"\input{main}"):
                main.write_text(invalid, encoding="utf-8")
                with self.assertRaises(ValueError):
                    expand_source(folder, main)

    def test_complete_manuscript_sources(self):
        catalog = json.loads((ROOT / "manuscripts/catalog.json").read_text(encoding="utf-8"))
        titles = set()
        for record in catalog["papers"]:
            with self.subTest(id=record["id"]):
                path = ROOT / record["manuscript_path"]
                content = expand_source(path.parent, path)
                self.assertRegex(content, r"\\documentclass\s*(?:\[[^]]*\])?\s*\{[^{}]+\}")
                self.assertEqual(len(re.findall(r"\\begin\s*\{document\}", content)), 1)
                self.assertEqual(len(re.findall(r"\\end\s*\{document\}", content)), 1)
                title = re.search(r"\\title\s*\{([^{}]+)\}", content)
                self.assertIsNotNone(title)
                self.assertTrue(title.group(1).strip())
                self.assertNotIn(title.group(1), titles)
                titles.add(title.group(1))
                self.assertNotIn("MatPomGit/", content)
                # Imported works can omit a date; explicitly versioned dates must be valid.
                dates = re.findall(r"\\date\s*\{([^{}]+)\}", content)
                if any(re.search(r"\b(?:wersja|version)\b", date, re.I) for date in dates):
                    self.assertTrue(has_versioned_date(content), record["id"])


if __name__ == "__main__":
    unittest.main()
