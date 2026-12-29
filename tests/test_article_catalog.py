"""Check consistency of the curated public article pages, not historical cohort size."""
from pathlib import Path
import json
import re
import unittest
import sys
import tempfile
import hashlib

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_public_catalog import render_articles, render_pdf_section
from validate_pages import reviewed_pdf, valid_pdf_registry
CATALOG = json.loads((ROOT / "manuscripts/catalog.json").read_text(encoding="utf-8"))
AREAS = {line["id"] for line in json.loads((ROOT / "config/research-lines.json").read_text(encoding="utf-8"))["lines"]}
HEADING = re.compile(r"^#### \*\*(MSC-[A-Z0-9]+-[PRS][0-9]+) — (.+)\*\*$", re.MULTILINE)


def curated_articles(root, papers, areas):
    """The reviewed site sources select entries; the current catalog defines identity."""
    by_id = {p["id"]: p for p in papers}
    if len(by_id) != len(papers):
        raise AssertionError("Duplicate catalogue IDs")
    seen = set()
    for area in areas:
        page = (root / "site" / (area + ".md")).read_text(encoding="utf-8")
        if re.search(r"slot-[0-9]+", page):
            raise AssertionError("Anonymous article slot")
        headings = list(re.finditer(r"^#{2,6} .+$", page, re.MULTILINE))
        if page.count("\n---\n\n") != len(headings) + 1:
            raise AssertionError("Missing or extra public article separator: " + area)
        if "\n---\n\n[Pozostałe obszary]" not in page:
            raise AssertionError("Missing separator before area navigation: " + area)
        for heading in headings:
            if not page[:heading.start()].endswith("\n---\n\n"):
                raise AssertionError("Missing separator before public article heading")
            match = HEADING.fullmatch(heading.group())
            if not match:
                raise AssertionError("Invalid public article heading")
            ident, title = match.groups()
            description = page[heading.end():].split("\n---\n\n", 1)[0].strip()
            if not 200 <= len(description) <= 300 or len(description) <= len(title) or "\n" in description:
                raise AssertionError("Invalid public article description length or paragraph: " + ident)
            record = by_id.get(ident)
            if ident in seen or not record or (record["area"], record["title"]) != (area, title):
                raise AssertionError("Inconsistent public article: " + ident)
            seen.add(ident)
    return seen


class ArticleCatalogTests(unittest.TestCase):
    def test_pdf_catalog_matches_committed_page(self):
        self.assertEqual(render_articles(ROOT), (ROOT / "site/articles.md").read_text(encoding="utf-8"))

    def test_pdf_registry_requires_exact_reviewed_bytes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "pdf").mkdir()
            name = "pdf/MSC-TEST-P01.pdf"
            path = root / name
            path.write_bytes(b"%PDF-1.4 synthetic")
            policy = {"public_files": [name], "approved_pdf_sha256": {name: hashlib.sha256(path.read_bytes()).hexdigest()}}
            self.assertTrue(valid_pdf_registry(policy))
            self.assertTrue(reviewed_pdf(root, name, policy))
            path.write_bytes(b"%PDF-1.4 changed")
            self.assertFalse(reviewed_pdf(root, name, policy))
            self.assertFalse(valid_pdf_registry({"public_files": [name]}))

    def test_curated_headings_match_catalog(self):
        seen = curated_articles(ROOT, CATALOG["papers"], AREAS)
        self.assertTrue(seen)
        # Counts, if displayed, describe the current curated selection.
        page = (ROOT / "site/articles.md").read_text(encoding="utf-8")
        match = re.search(r"\*\*(\d+) prace i koncepcje badawcze\*\*", page)
        if match:
            self.assertEqual(int(match.group(1)), len(seen))

    def test_new_unlisted_catalog_item_does_not_change_public_selection(self):
        before = curated_articles(ROOT, CATALOG["papers"], AREAS)
        ident = "MSC-TEST-P01"
        while any(p["id"] == ident for p in CATALOG["papers"]):
            ident = "MSC-TEST-P" + str(int(ident.split("P")[-1]) + 1).zfill(2)
        synthetic = {"id": ident, "title": "Synthetic unpublished draft", "area": next(iter(AREAS))}
        self.assertEqual(before, curated_articles(ROOT, CATALOG["papers"] + [synthetic], AREAS))

    def test_main_index_and_papers_index(self):
        page = (ROOT / "site/articles.md").read_text(encoding="utf-8")
        for area in AREAS:
            self.assertIn("](" + area + ".md)", page)
        idx = (ROOT / "manuscripts/README.md").read_text(encoding="utf-8")
        for paper in CATALOG["papers"]:
            target = f"{paper['id']}/article.yaml"
            self.assertIn(f"({target})", idx)
            self.assertTrue((ROOT / "manuscripts" / target).is_file())


if __name__ == "__main__":
    unittest.main()
