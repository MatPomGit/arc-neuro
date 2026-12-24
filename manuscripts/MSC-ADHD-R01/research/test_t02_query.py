"""Offline regression for the six *draft* v0.3 query translations.

No vendor parser, bibliographic API, corpus export or screening is exercised.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
import unittest

SOURCE = Path(__file__).with_name("T02_PUBMED_QUERY.md")
BLOCKS = (
    ("digital", "computer*", "game*", "task*", "multitask*", '"go/no-go"',
     "paradigm*", '"cognitive training"', '"virtual reality"'),
    ("perturbation*", "interrupt*", "error*", "stress*", "challenge*"),
    ("recover*", "stabiliz*", "stabilis*", "resumption", '"return to baseline"',
     '"post-error"', '"post-interruption"', "postinterruption",
     '"sequence errors"', "adjustment*"),
)
DATABASES = ("PubMed", "PsycINFO", "Scopus", "Web of Science", "IEEE Xplore", "ACM Digital Library")


def extract_drafts(document):
    """Match only the named v0.3 sections and fail if any is duplicated."""
    sections = re.findall(r"^## ([^\n]+?) v0\.3 — DRAFT[^\n]*\n\n```text\n(.*?)\n```",
                          document, flags=re.MULTILINE | re.DOTALL)
    if Counter(name for name, _ in sections) != Counter(DATABASES):
        raise ValueError("Missing or repeated v0.3 draft")
    return dict(sections)


def groups(query):
    """Split only the outer conjunction; enforce exactly three balanced groups."""
    result = re.split(r"\s+AND\s+", query.strip())
    if len(result) != 3 or any(not part.startswith("(") or not part.endswith(")")
                               for part in result):
        raise ValueError("Expected three conjunctive groups")
    return [part[1:-1] for part in result]


def joined(terms):
    return " OR ".join(terms)


def validate_draft(database, query):
    """Check exact textual structure against the independently listed blocks."""
    for observed, terms in zip(groups(query), BLOCKS):
        if database == "PubMed":
            expected = joined(f"{term}[tiab]" for term in terms)
        elif database == "PsycINFO":
            expected = f"TI ({joined(terms)}) OR AB ({joined(terms)})"
        elif database == "Scopus":
            expected = f"TITLE({joined(terms)}) OR ABS({joined(terms)})"
        elif database == "Web of Science":
            expected = f"TI=({joined(terms)}) OR AB=({joined(terms)})"
        elif database == "ACM Digital Library":
            expected = f"[Title: ({joined(terms)})] OR [Abstract: ({joined(terms)})]"
        elif database == "IEEE Xplore":
            # IEEE order is irrelevant inside a disjunction, but each
            # term must occur once in each field and nowhere else.
            expected_fields = Counter(f'{field}:{term}' for term in terms
                                      for field in ('"Document Title"', '"Abstract"'))
            if Counter(observed.split(" OR ")) != expected_fields:
                raise ValueError("Unexpected IEEE field/term combination")
            continue
        else:
            raise ValueError("Unknown draft database")
        if observed != expected:
            raise ValueError(f"Unexpected {database} query group")


class DraftQueryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.document = SOURCE.read_text(encoding="utf-8")
        cls.drafts = extract_drafts(cls.document)

    def test_exact_v03_grammar_and_memberships(self):
        for database in DATABASES:
            with self.subTest(database=database):
                validate_draft(database, self.drafts[database])

    def test_lost_or_duplicated_draft_is_rejected(self):
        first = "## PubMed v0.3 — DRAFT"
        with self.assertRaises(ValueError):
            extract_drafts(self.document.replace(first, "## PubMed v0.2 — DRAFT"))
        with self.assertRaises(ValueError):
            extract_drafts(self.document + f"\n{first}\n\n```text\n{self.drafts['PubMed']}\n```\n")

    def test_moved_term_and_operator_changes_are_rejected(self):
        for database in DATABASES:
            query = self.drafts[database]
            for bad in (query.replace("digital", "challenge*", 1),
                        query.replace("AND", "OR", 1),
                        query.replace(" OR ", " AND ", 1)):
                with self.subTest(database=database, bad=bad[:100]), self.assertRaises(ValueError):
                    validate_draft(database, bad)

    def test_bracket_and_field_corruption_is_rejected(self):
        changes = {
            "PubMed": ("[tiab]", "[All Fields]"),
            "PsycINFO": ("TI (", "TI "),
            "Scopus": ("TITLE(", "KEY("),
            "Web of Science": ("TI=(", "TS=("),
            "IEEE Xplore": ('"Abstract":digital', '"Document Title":digital'),
            "ACM Digital Library": ("[Abstract:", "[Title:"),
        }
        for database, (old, new) in changes.items():
            with self.subTest(database=database), self.assertRaises(ValueError):
                validate_draft(database, self.drafts[database].replace(old, new, 1))

    def test_term_from_previous_version_is_not_silently_removed(self):
        for database in DATABASES:
            with self.subTest(database=database), self.assertRaises(ValueError):
                validate_draft(database, self.drafts[database].replace('"virtual reality"', '"digital therapy"'))


    def test_exploratory_uid_export(self):
        data = SOURCE.with_name("T02_PUBMED_V03_PMIDS.csv").read_bytes()
        self.assertEqual(sha256(data).hexdigest(),
                         "2427cc45a456bc1466e7e653fd1b8566eea43bfebebccc9fe1bb1d3defa36404")
        header, *rows = data.decode("ascii").splitlines()
        self.assertEqual(header, "pmid")
        ids = [int(x) for x in rows]
        self.assertEqual(len(ids), 16440)
        self.assertEqual(ids, sorted(set(ids)))
        self.assertEqual(sum(1 <= i <= 30_000_000 for i in ids), 5949)
        self.assertEqual(sum(30_000_001 <= i <= 36_000_000 for i in ids), 2904)
        self.assertEqual(sum(36_000_001 <= i <= 999_999_999 for i in ids), 7587)
        self.assertTrue({18229478, 23294345, 25674058, 37864085}.issubset(ids))


if __name__ == "__main__":
    unittest.main()
