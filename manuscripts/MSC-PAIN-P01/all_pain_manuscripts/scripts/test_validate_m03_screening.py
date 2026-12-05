"""Unit tests for M03 screening schema; no search records are synthesized as evidence."""
import csv
import tempfile
import unittest
from pathlib import Path
from validate_m03_screening import FIELDS, CHART_FIELDS, validate, validate_chart


class ScreeningValidationTests(unittest.TestCase):
    def check_rows(self, rows):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "decisions.csv"
            with path.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.DictWriter(stream, fieldnames=FIELDS)
                writer.writeheader()
                writer.writerows(rows)
            return validate(path)

    def row(self, **changes):
        sample = dict.fromkeys(FIELDS, "")
        sample.update(
            record_id="DB20261027-0001",
            source_search_id="SEARCH-001",
            title="Synthetic validation fixture; not a study",
            stage="title_abstract",
            decision="uncertain",
            reviewer_id="test",
            decided_at_utc="2026-10-27T21:00:00Z",
        )
        sample.update(changes)
        return sample

    def test_empty_template_is_schema_valid_not_evidence(self):
        self.assertEqual(self.check_rows([]), [])

    def test_exclusion_needs_reason(self):
        self.assertTrue(self.check_rows([self.row(decision="exclude")]))

    def test_full_text_inclusion_needs_access(self):
        self.assertTrue(self.check_rows([
            self.row(stage="full_text", decision="include", full_text_access="partial")
        ]))

    def test_valid_full_text_inclusion(self):
        self.assertEqual(self.check_rows([
            self.row(stage="full_text", decision="include", full_text_access="yes")
        ]), [])

    def test_duplicate_key_rejected(self):
        row = self.row()
        self.assertTrue(self.check_rows([row, row]))

    def test_other_reason_needs_note(self):
        self.assertTrue(self.check_rows([
            self.row(decision="exclude", reason_code="other")
        ]))

    def test_invalid_calendar_date_rejected(self):
        errors = self.check_rows([self.row(decided_at_utc="2026-02-30T21:00:00Z")])
        self.assertTrue(any("timestamp" in error for error in errors))

    def test_missing_utc_suffix_rejected(self):
        errors = self.check_rows([self.row(decided_at_utc="2026-10-27T21:00:00")])
        self.assertTrue(any("timestamp" in error for error in errors))

    def test_invalid_doi_rejected(self):
        errors = self.check_rows([self.row(doi="this-is-not-a-doi")])
        self.assertTrue(any("DOI" in error for error in errors))

    def test_invalid_year_rejected(self):
        errors = self.check_rows([self.row(year="20XX")])
        self.assertTrue(any("year" in error for error in errors))

    def test_access_contradiction_rejected(self):
        errors = self.check_rows([self.row(
            stage="full_text", decision="awaiting_access", full_text_access="yes"
        )])
        self.assertTrue(any("contradicts" in error for error in errors))




class StudyChartValidationTests(unittest.TestCase):
    def study(self, **overrides):
        row = dict.fromkeys(CHART_FIELDS, "")
        row.update(
            report_doi="10.1098/rspb.2012.0615",
            study_id="fixture-S4a",
            n="25",
            setting="test fixture",
            design="association",
            predictor_or_manipulation="divine responsibility",
            outcome="belief",
            reported_result="test-only",
            source_location="test fixture",
            critical_limit="not empirical evidence",
            status="provisional_full_text_extraction",
        )
        row.update(overrides)
        return row

    def validate_rows(self, rows):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "chart.csv"
            with path.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.DictWriter(stream, fieldnames=CHART_FIELDS)
                writer.writeheader()
                writer.writerows(rows)
            return validate_chart(path)

    def test_normal_report_is_valid(self):
        errors, warnings = self.validate_rows([self.study(reported_regression_df="17", n="20")])
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])

    def test_df_greater_than_n_requires_flag(self):
        errors, _ = self.validate_rows([self.study(reported_regression_df="112")])
        self.assertTrue(any("df>=n" in error for error in errors))

    def test_flagged_conflict_remains_visible(self):
        errors, warnings = self.validate_rows([
            self.study(reported_regression_df="112", audit_flags="SOURCE_N_DF_CONFLICT")
        ])
        self.assertEqual(errors, [])
        self.assertTrue(any("SOURCE_N_DF_CONFLICT" in warning for warning in warnings))

    def test_stale_conflict_flag_rejected(self):
        errors, _ = self.validate_rows([
            self.study(reported_regression_df="21", audit_flags="SOURCE_N_DF_CONFLICT")
        ])
        self.assertTrue(any("stale" in error for error in errors))

    def test_study_id_cannot_repeat(self):
        row = self.study()
        errors, _ = self.validate_rows([row, row])
        self.assertTrue(any("duplicate study_id" in error for error in errors))

    def test_missing_sample_size_rejected(self):
        errors, _ = self.validate_rows([self.study(n="unknown")])
        self.assertTrue(any("positive n" in error for error in errors))

    def test_missing_predictor_rejected(self):
        errors, _ = self.validate_rows([self.study(predictor_or_manipulation="")])
        self.assertTrue(any("provenance" in error for error in errors))

    def test_missing_limitation_rejected(self):
        errors, _ = self.validate_rows([self.study(critical_limit="")])
        self.assertTrue(any("provenance" in error for error in errors))

    def test_invalid_report_doi_rejected(self):
        errors, _ = self.validate_rows([self.study(report_doi="10.not-a-doi")])
        self.assertTrue(any("DOI" in error for error in errors))


class MigratedScreeningTests(unittest.TestCase):
    def test_canonical_screening_and_chart(self):
        self.assertEqual(validate(), [])
        errors, warnings = validate_chart()
        self.assertEqual(errors, [])
        self.assertTrue(any('SOURCE_N_DF_CONFLICT' in item for item in warnings))


if __name__ == "__main__":
    unittest.main()
