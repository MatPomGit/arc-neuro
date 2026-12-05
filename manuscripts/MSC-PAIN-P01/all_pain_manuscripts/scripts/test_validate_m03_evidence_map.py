"""Synthetic-fixture tests for M03 *structural* source QA, not research evidence."""
import csv
import tempfile
import unittest
from pathlib import Path
from validate_m03_evidence_map import audit, CHARTS


class EvidenceMapValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.base = self.root / "protocols" / "M03"
        self.base.mkdir(parents=True)

        self.candidates = [
            {"candidate_id": sid, "doi": doi, "title": "TEST FIXTURE ONLY",
             "year": "2026", "screening_status": "awaiting_formal_screening"}
            for sid, doi in (
                ("M03-C002", "10.1098/rspb.2012.0615"),
                ("M03-C006", "10.1016/j.evolhumbehav.2025.106785"),
                ("M03-C007", "10.1016/j.jesp.2025.104761"),
                ("M03-C011", "10.1177/01461672251313829"),
                ("M03-C012", "10.1111/ajsp.12654"),
            )
        ]
        self.write("candidate_sources_2026-10-28.csv", self.candidates)

        def units(id, n_list, doi, label, n_field):
            return [{"source_id": id, "doi": doi, "study_unit": f"{label}-{i}",
                     n_field: str(n)} for i, n in enumerate(n_list, 1)]
        self.old = units("M03-C006", [1603, 581], self.candidates[1]["doi"],
                         "Zhou", "final_n") + units(
            "M03-C007", [506, 716, 1139, 1069], self.candidates[2]["doi"],
            "White", "final_n")
        self.write("fulltext_2025_study_units.csv", self.old)
        self.helping = units("M03-C011", [3239, 857, 1953],
                             self.candidates[3]["doi"], "Helping",
                             "recruited_or_final_n_per_prose")
        self.write("karma_helping_2026_study_units.csv", self.helping)
        self.blame = [{"source_id": "M03-C012", "doi": self.candidates[4]["doi"],
                       "report_study_id": "Blame-1", "recruited_total_n": "1416",
                       "focal_analytic_total_n": "831"}]
        self.write("karma_victim_blame_2024_study_unit.csv", self.blame)

        reference = [
            ("M03-QA-001", "M03-C002", "Laurin-2012-S4a", "UNRESOLVED"),
            ("M03-QA-002", "M03-C006", "Zhou-1", "UNRESOLVED"),
            ("M03-QA-003", "M03-C006", "Zhou-2", "DOCUMENTED_DIFFERENT_ESTIMANDS"),
            ("M03-QA-004", "M03-C011", "Helping-2", "UNRESOLVED"),
            ("M03-QA-005", "M03-C012", "Blame-1", "RECONCILED_AS_DIFFERENT_POPULATIONS"),
        ]
        lookup = {row["candidate_id"]: row["doi"] for row in self.candidates}
        self.findings = [
            {"finding_id": fid, "candidate_id": sid, "study_unit": unit,
             "doi": lookup[sid], "kind": "fixture", "source_value_a": "A",
             "source_value_b": "B", "resolution_status": status,
             "synthesis_impact": "hold", "next_evidence_gate": "source"}
            for fid, sid, unit, status in reference
        ]
        self.write("source_discrepancy_ledger.csv", self.findings)

    def write(self, filename, rows):
        path = self.base / filename
        with path.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)

    def test_valid_structure_retains_three_unresolved_warnings(self):
        errors, warnings = audit(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 3)

    def test_denominator_change_is_rejected(self):
        self.helping[1]["recruited_or_final_n_per_prose"] = "1062"
        self.write("karma_helping_2026_study_units.csv", self.helping)
        errors, _ = audit(self.root)
        self.assertTrue(any("M03-C011: chart N sum" in v for v in errors))

    def test_duplicate_doi_is_rejected(self):
        self.candidates[4]["doi"] = self.candidates[3]["doi"]
        self.write("candidate_sources_2026-10-28.csv", self.candidates)
        errors, _ = audit(self.root)
        self.assertTrue(any("duplicate DOI" in v for v in errors))

    def test_source_doi_mismatch_is_rejected(self):
        self.old[0]["doi"] = "10.1234/synthetic"
        self.write("fulltext_2025_study_units.csv", self.old)
        errors, _ = audit(self.root)
        self.assertTrue(any("candidate DOI" in v for v in errors))

    def test_source_anomaly_cannot_silently_disappear(self):
        self.findings = [r for r in self.findings if r["finding_id"] != "M03-QA-004"]
        self.write("source_discrepancy_ledger.csv", self.findings)
        errors, _ = audit(self.root)
        self.assertTrue(any("M03-QA-004" in v for v in errors))

    def test_reconciled_analytic_denominator_cannot_exceed_recruited(self):
        self.blame[0]["focal_analytic_total_n"] = "2000"
        self.write("karma_victim_blame_2024_study_unit.csv", self.blame)
        errors, _ = audit(self.root)
        self.assertTrue(any("analytic N exceeds" in v for v in errors))

    def test_discrepancy_cannot_reference_unit_owned_by_other_source(self):
        self.findings[1]["study_unit"] = "White-1"
        self.write("source_discrepancy_ledger.csv", self.findings)
        errors, _ = audit(self.root)
        self.assertTrue(any("M03-QA-002: unknown chart study unit" in v for v in errors))

    def test_duplicate_study_unit_is_rejected(self):
        self.old[1]["study_unit"] = self.old[0]["study_unit"]
        self.write("fulltext_2025_study_units.csv", self.old)
        errors, _ = audit(self.root)
        self.assertTrue(any("duplicate study/sample unit" in v for v in errors))

    def test_unverified_candidate_cannot_be_labeled_screened(self):
        self.candidates[2]["screening_status"] = "include"
        self.write("candidate_sources_2026-10-28.csv", self.candidates)
        errors, _ = audit(self.root)
        self.assertTrue(any("unexpected formal screening" in v for v in errors))



class MigratedEvidenceTests(unittest.TestCase):
    def test_canonical_evidence_map(self):
        errors, warnings = audit()
        self.assertEqual(errors, [])
        self.assertEqual(len(warnings), 3)


if __name__ == "__main__":
    unittest.main()
