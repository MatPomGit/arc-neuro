"""Offline tests of PubMed pilot parsing and completeness."""
import importlib.util
import json
from pathlib import Path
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


if __name__ == "__main__":
    unittest.main()
