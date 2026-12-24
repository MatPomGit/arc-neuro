"""Offline tests of PubMed pilot parsing and completeness."""
import csv
import hashlib
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import unittest

spec = importlib.util.spec_from_file_location(
    "pubmed_search", Path(__file__).resolve().parents[1] / "analysis/pubmed_search.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class SearchTests(unittest.TestCase):
    def response(self, count, ids):
        return json.dumps({"esearchresult": {"count": str(count), "idlist": ids}})

    def test_complete(self):
        self.assertEqual(m.search_result(self.response(2, ["1", "2"])), (2, ["1", "2"]))

    def test_zero(self):
        self.assertEqual(m.search_result(self.response(0, [])), (0, []))

    def test_incomplete(self):
        with self.assertRaises(ValueError):
            m.search_result(self.response(2, ["1"]))

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            m.search_result(self.response(2, ["1", "1"]))

    def test_limit(self):
        with self.assertRaises(ValueError):
            m.search_result(self.response(10001, []))

    def test_parse(self):
        data = b"""<PubmedArticleSet><PubmedArticle><MedlineCitation>
        <PMID>1</PMID><Article><ArticleTitle>Test <i>EEG</i></ArticleTitle>
        <Journal><JournalIssue><PubDate><Year>2022</Year></PubDate></JournalIssue></Journal>
        </Article></MedlineCitation><PubmedData><ArticleIdList>
        <ArticleId IdType="doi">10.1234/ABC</ArticleId>
        </ArticleIdList></PubmedData></PubmedArticle></PubmedArticleSet>"""
        self.assertEqual(m.parse_records(data), [
            {"pmid": "1", "doi": "10.1234/abc", "title": "Test EEG", "year": "2022"}])


    def test_invalid_count_and_identifier_types(self):
        for count, ids in ((True, ["1"]), (-1, []), (1.1, ["1"]), ("1.0", ["1"]),
                           (1, "1"), (1, [1]), (1, ["abc"]), (1, ["01"])):
            with self.subTest(count=count, ids=ids), self.assertRaises(ValueError):
                m.search_result(self.response(count, ids))

    def test_error_response(self):
        with self.assertRaises(ValueError):
            m.search_result(json.dumps({"esearchresult": {
                "count": "0", "idlist": [], "errorlist": {"phrasesnotfound": ["test"]}}}))

    def test_invalid_fetch_root_or_title(self):
        for raw in (b"<ERROR/>", b"<PubmedArticleSet><PubmedArticle><MedlineCitation><PMID>1</PMID><Article><ArticleTitle> </ArticleTitle></Article></MedlineCitation></PubmedArticle></PubmedArticleSet>"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                m.parse_records(raw)

    def test_controls_preserve_missing_doi_and_not_retrieved(self):
        a, b, c = m.SEEDS.values()
        rows = [{"pmid": a[0], "doi": a[1]}, {"pmid": b[0], "doi": ""}]
        self.assertEqual(list(m.seed_controls(rows).values()),
                         ["RETRIEVED_PAIR", "PMID_ONLY", "NOT_RETRIEVED"])
        for row in ({"pmid": "999", "doi": c[1]}, {"pmid": c[0], "doi": "10.9999/wrong"}):
            with self.subTest(row=row), self.assertRaises(ValueError):
                m.seed_controls([row])

    def test_conflicting_repeat_metadata_fails(self):
        combined = {}
        row = {"pmid": "1", "doi": "10.1234/abc", "title": "Synthetic", "year": "2020"}
        m.merge_records(combined, [row, row.copy()])
        self.assertEqual(len(combined), 1)
        with self.assertRaises(ValueError):
            m.merge_records(combined, [dict(row, year="2021")])
        self.assertEqual(combined["1"], row)

    def fake_request(self, omit_last=False):
        """Synthetic ESearch/EFetch contract; no real records beyond seed IDs."""
        pairs = list(m.SEEDS.values())
        doi_by_id = dict(pairs)
        counts = iter([pairs, pairs[1:]])

        def respond(endpoint, params, path):
            if endpoint == "esearch.fcgi":
                current = next(counts)
                raw = json.dumps({"esearchresult": {
                    "count": str(len(current)), "idlist": [pmid for pmid, _ in current],
                    "warninglist": {"outputmessages": ["fixture"]},
                    "querytranslation": "synthetic"}}).encode()
            else:
                ids = params["id"].split(",")
                if omit_last:
                    ids = ids[:-1]
                def article(pmid):
                    return (
                        f"<PubmedArticle><MedlineCitation><PMID>{pmid}</PMID>"
                        "<Article><ArticleTitle>Synthetic fixture</ArticleTitle></Article>"
                        "</MedlineCitation><PubmedData><ArticleIdList>"
                        f'<ArticleId IdType="doi">{doi_by_id[pmid]}</ArticleId>'
                        "</ArticleIdList></PubmedData></PubmedArticle>")
                raw = ("<PubmedArticleSet>" + "".join(map(article, ids))
                       + "</PubmedArticleSet>").encode()
            path.write_bytes(raw)
            return raw
        return respond

    def test_synthetic_run_receipt_and_deduplication(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "new"
            with patch.object(m, "request", side_effect=self.fake_request()):
                m.run(out)
            manifest = json.loads((out / "manifest.json").read_text())
            self.assertEqual(manifest["status"], "COMPLETE_PUBMED_PILOT")
            self.assertEqual(manifest["eligibility"], "NOT_PERFORMED")
            self.assertEqual(manifest["runs"]["broad"]["count"], 3)
            self.assertEqual(manifest["runs"]["focused"]["count"], 2)
            self.assertEqual(manifest["unique_pmid_count"], 3)
            self.assertEqual(set(manifest["combined_seed_controls"].values()), {"RETRIEVED_PAIR"})
            self.assertEqual(manifest["runs"]["focused"]["seed_controls"]["R02-SEED-001"], "NOT_RETRIEVED")
            self.assertEqual(manifest["runs"]["broad"]["warninglist"], {"outputmessages": ["fixture"]})
            with (out / "combined.csv").open(newline="") as stream:
                self.assertEqual(len(list(csv.DictReader(stream))), 3)
            for path, digest in manifest["sha256"].items():
                self.assertEqual(hashlib.sha256((out / path).read_bytes()).hexdigest(), digest)
            self.assertNotIn("manifest.json", manifest["sha256"])

    def test_incomplete_fetch_saves_failure_receipt(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "new"
            with patch.object(m, "request", side_effect=self.fake_request(omit_last=True)):
                with self.assertRaisesRegex(ValueError, "identifier coverage"):
                    m.run(out)
            manifest = json.loads((out / "manifest.json").read_text())
            self.assertEqual(manifest["status"], "FAILED")
            self.assertEqual(manifest["runs"], {})
            self.assertNotIn("unique_pmid_count", manifest)
            self.assertNotIn("combined_seed_controls", manifest)
            self.assertFalse((out / "combined.csv").exists())
            self.assertIn("broad_0.xml", manifest["sha256"])


if __name__ == "__main__":
    unittest.main()
