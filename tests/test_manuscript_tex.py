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

# Only previously verified public, immutable research sources may be cited here.
# These paths were checked against public arc-neuro Git trees at both exact SHAs.
# Any additional source requires its own visibility and provenance review.
FROZEN = "e212434e2070b164f79f810596ef4358a5c7d4bd"
RESULTS = "bade7ed3888b210e6b906670d2198385a6bdcb45"
PUBLIC_RESEARCH = "https://github.com/MatPomGit/arc-neuro/"
PUBLIC_LINKS = {
    "MSC-ADHD-P10": {
        "tree/5f694c2d54c9d16b53f16774a03be7e1e1be0036/manuscripts/MSC-ADHD-P10/results",
        "tree/5f694c2d54c9d16b53f16774a03be7e1e1be0036/manuscripts/MSC-ADHD-P10/analysis",
    },
    "MSC-CP-P03": {
        f"tree/{FROZEN}/manuscripts/MSC-CP-P03",
        f"blob/{FROZEN}/manuscripts/MSC-CP-P03/analysis/final_run.py",
        f"blob/{RESULTS}/manuscripts/MSC-CP-P03/results/final-e14.json.gz",
        f"blob/{RESULTS}/manuscripts/MSC-CP-P03/results/summary-e14.json",
    },
    "MSC-CP-P04": {
        f"tree/{RESULTS}/manuscripts/MSC-CP-P04",
        f"blob/{RESULTS}/manuscripts/MSC-CP-P04/results/final-itt-e14.jsonl.gz",
        f"blob/{RESULTS}/manuscripts/MSC-CP-P04/results/final-itt-e14-summary.json",
        f"tree/{FROZEN}",
    },
}
DATA_AVAILABILITY = re.compile(r"\\section\s*\{Data and code availability\}")
SECTION_END = re.compile(r"\\(?:section|subsection|subsubsection|printbibliography|end\{document\})(?![A-Za-z])")
HREF = re.compile(r"(?<!\\)\\href\{([^{}\s]+)\}\{([^{}]+)\}")


def has_unapproved_repository_reference(content, paper_id):
    """Retain the repository-name ban except exact approved href targets in one data section."""
    sections = list(DATA_AVAILABILITY.finditer(content))
    allowed = {PUBLIC_RESEARCH + path for path in PUBLIC_LINKS.get(paper_id, ())}
    if len(sections) == 1 and allowed:
        start = sections[0].end()
        end = SECTION_END.search(content, start)
        stop = end.start() if end else len(content)

        def keep_label(match):
            return match.group(2) if match.group(1) in allowed else match.group(0)

        content = content[:start] + HREF.sub(keep_label, content[start:stop]) + content[stop:]
    return "matpomgit/" in content.lower()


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

    def test_public_research_links_in_data_availability(self):
        for paper_id, paths in PUBLIC_LINKS.items():
            for path in paths:
                with self.subTest(paper_id=paper_id, path=path):
                    link = r"\href{" + PUBLIC_RESEARCH + path + "}{archive}"
                    content = r"\section{Data and code availability}" + link
                    self.assertFalse(has_unapproved_repository_reference(content, paper_id))

    def test_unapproved_repository_references_remain_rejected(self):
        paper_id = "MSC-CP-P03"
        url = PUBLIC_RESEARCH + f"blob/{RESULTS}/manuscripts/MSC-CP-P03/results/final-e14.json.gz"
        section = r"\section{Data and code availability}"

        def href(target, label="archive"):
            return r"\href{" + target + "}{" + label + "}"

        invalid = (
            href(url),  # outside the data section
            section + url,  # not a literal href
            section + href(url, "MatPomGit/another-repo"),
            section + href(url.replace(RESULTS, "main")),
            section + href(url.replace(RESULTS, "0" * 40)),
            section + href(url.replace("arc-neuro", "private-repo")),
            section + href(url.replace("MSC-CP-P03", "MSC-CP-P04")),
            section + href(url.replace("final-e14.json.gz", "other.json")),
            section + href(url.replace("github.com", "example.org")),
            section + href(url + "?raw=1"),
            section + href(url.lower()),  # owner alias is not an approved literal
            section + r"\section{Discussion}" + href(url),
            section + section + href(url),  # duplicate sections fail closed
            section + href(url) + " MatPomGit/unverified",
        )
        for content in invalid:
            with self.subTest(content=content):
                self.assertTrue(has_unapproved_repository_reference(content, paper_id))
        for other_paper in ("MSC-CP-P04", "MSC-CP-P01", "UNKNOWN"):
            self.assertTrue(has_unapproved_repository_reference(section + href(url), other_paper))

    def test_adhd_p10_public_link_scope(self):
        section = r"\section{Data and code availability}"
        paper_id = "MSC-ADHD-P10"
        for path in PUBLIC_LINKS[paper_id]:
            target = PUBLIC_RESEARCH + path
            href = r"\href{" + target + "}{archive}"
            self.assertFalse(has_unapproved_repository_reference(section + href, paper_id))
            for invalid in (href, section + href.replace("5f694c2d54c9d16b53f16774a03be7e1e1be0036", "main"),
                            section + href.replace("MSC-ADHD-P10", "MSC-ADHD-P09"),
                            section + href.replace("github.com", "example.org")):
                self.assertTrue(has_unapproved_repository_reference(invalid, paper_id))
            self.assertTrue(has_unapproved_repository_reference(section + href, "MSC-CP-P03"))

    def test_complete_manuscript_sources(self):
        catalog = json.loads((ROOT / "manuscripts/catalog.json").read_text(encoding="utf-8"))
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
                self.assertFalse(
                    has_unapproved_repository_reference(content, record["id"]),
                    f"{record['id']}: unapproved repository reference in TeX",
                )
                # Imported works can omit a date; explicitly versioned dates must be valid.
                dates = re.findall(r"\\date\s*\{([^{}]+)\}", content)
                if any(re.search(r"\b(?:wersja|version)\b", date, re.I) for date in dates):
                    self.assertTrue(has_versioned_date(content), record["id"])


if __name__ == "__main__":
    unittest.main()
