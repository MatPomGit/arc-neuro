"""Contract for real manuscript directories and visible MSC titles."""
from pathlib import Path
import json
import re
import unittest
from urllib.parse import unquote, urlsplit
ROOT=Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0,str(ROOT / "scripts"))
from article_metadata import (DOCUMENT_FIELDS, LEGACY_FILES, document, load_article,
                              read_paper, read_document)
AREAS={line["id"] for line in json.loads((ROOT/"config/research-lines.json").read_text(encoding="utf-8"))["lines"]}
CATALOG=json.loads((ROOT/"manuscripts/catalog.json").read_text(encoding="utf-8"))
def stale_metadata_links(source, content, manuscripts):
    """Report only relative links to removed metadata in migrated packages."""
    bad = []
    for destination in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", content):
        try:
            url = urlsplit(destination)
        except ValueError:
            continue
        if url.scheme or url.netloc or not url.path:
            continue  # historical pinned Git URLs are not local navigation
        target = (source.parent / unquote(url.path)).resolve()
        if (target.name in LEGACY_FILES and target.parent.parent == manuscripts
                and target.parent.name.startswith("MSC-") and not target.exists()
                and (target.parent / "article.yaml").is_file()):
            bad.append(f"{source.relative_to(ROOT)}: {destination}")
    return bad


class ManuscriptDirectoryTests(unittest.TestCase):
    def test_real_msc_paths_and_titles(self):
        records=CATALOG["papers"]
        self.assertTrue(records)
        self.assertEqual({p.name for p in (ROOT/"manuscripts").glob("MSC-*") if p.is_dir()}, {p["id"] for p in records})
        self.assertEqual(len({p["id"] for p in records}),len(records))
        for paper in records:
            self.assertIn(paper["record_kind"], {"IDEA", "MANUSCRIPT"})
            self.assertTrue(isinstance(paper["stage"], str) and paper["stage"].strip())
        self.assertTrue({p["area"] for p in records} <= AREAS)
        for p in records:
            with self.subTest(id=p["id"]):
                self.assertRegex(p["id"],r"^MSC-[A-Z0-9]+-[PRS][0-9]{2,}$")
                folder=ROOT/"manuscripts"/p["id"]
                self.assertEqual(p["readme_path"],(folder/"article.yaml").relative_to(ROOT).as_posix())
                self.assertEqual(p["manuscript_path"],(folder/"main.tex").relative_to(ROOT).as_posix())
                self.assertTrue((folder/"main.tex").is_file())
                readme=read_document(folder, "README.md")
                self.assertIn(p["id"],readme)
                self.assertIn(p["title"],readme)
                self.assertIn(p["stage"],readme)
                self.assertFalse(folder.is_symlink())
                self.assertFalse((folder/"main.tex").is_symlink())
    def test_confirmed_authorship_in_every_catalog_manuscript(self):
        """LaTeX authorship; README ownership is checked by the owner regression."""
        records = CATALOG["papers"]
        self.assertTrue(records)
        for paper in records:
            with self.subTest(manuscript_id=paper["id"]):
                tex = (ROOT / paper["manuscript_path"]).read_text(encoding="utf-8")
                author_fields = re.findall(r"\\(?:author|authorsnames)(?:\[[^\]]*\])?\{([^}]*)\}", tex)
                self.assertEqual(len(author_fields), 1, "Expected one LaTeX author declaration")
                self.assertIn("Mateusz Pomianek", author_fields[0])

    def test_names_not_obscured_and_pages_separate(self):
        self.assertFalse(list((ROOT/"manuscripts").glob("slot-*")))
        self.assertEqual({p.parent.name for p in (ROOT/"manuscripts").glob("MSC-*/main.tex")},
                         {p["id"] for p in CATALOG["papers"]})
        self.assertTrue((ROOT/"site/projects.md").exists())
    def test_no_live_links_to_migrated_metadata(self):
        manuscripts = ROOT / "manuscripts"
        bad = []
        paths = list(ROOT.glob("*.md"))
        for directory in (manuscripts, ROOT / "docs", ROOT / "site"):
            paths.extend(directory.rglob("*.md"))
        for source in paths:
            if source.is_file():
                bad.extend(stale_metadata_links(source, source.read_text(encoding="utf-8"), manuscripts))
        for source in manuscripts.glob("MSC-*/article.yaml"):
            data = load_article(source.parent)
            for name in DOCUMENT_FIELDS:
                bad.extend(stale_metadata_links(source, document(data, name) or "", manuscripts))
        self.assertEqual([], bad, "\n".join(bad))

    def test_legacy_link_detector_preserves_history(self):
        manuscripts = ROOT / "manuscripts"
        source = manuscripts / "MSC-AD-P01" / "article.yaml"
        text = ("[old](ROADMAP.md#old-heading) [new](article.yaml) "
                "[history](https://github.com/MatPomGit/arc-neuro/blob/aa965f6/manuscripts/MSC-AD-P01/ROADMAP.md)")
        self.assertEqual([f"{source.relative_to(ROOT)}: ROADMAP.md#old-heading"],
                         stale_metadata_links(source, text, manuscripts))

    def test_no_private_sources_in_public_catalog(self):
        data=(ROOT/"manuscripts/catalog.json").read_text(encoding="utf-8")
        self.assertNotIn("source_repo",data)
        self.assertNotIn("research-autopilot",data)
        self.assertNotIn("MatPomGit/devices",data)
if __name__=="__main__":
    unittest.main()
