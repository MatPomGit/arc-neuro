#!/usr/bin/env python3
"""Validate the M03 screening log without interpreting templates as study evidence."""
import csv
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parents[2] / "manuscripts" / "MSC-PAIN-P03"
FIELDS = (
    "record_id", "source_search_id", "doi", "title", "year", "stage",
    "decision", "reason_code", "reviewer_id", "decided_at_utc",
    "full_text_access", "notes",
)
STAGES = {"title_abstract", "full_text"}
DECISIONS = {"include", "exclude", "uncertain", "awaiting_access"}
DOI_PATTERN = re.compile(r"10\.\d{4,9}/\S+", re.IGNORECASE)
UTC_PATTERN = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z")


def valid_utc_timestamp(value):
    if not UTC_PATTERN.fullmatch(value):
        return False
    try:
        datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        return False
    return True


REASONS = {
    "wrong_population", "wrong_concept", "wrong_outcome", "nonprimary_report",
    "nonempirical", "duplicate", "other",
}


def validate(path=BASE / "screening_decisions.csv"):
    errors = []
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != list(FIELDS):
            return ["Header mismatch: expected " + ",".join(FIELDS)]
        seen = set()
        for row in reader:
            line = reader.line_num
            if None in row or any(value is None for value in row.values()):
                errors.append(f"row {line}: malformed CSV row")
                continue
            if not all(row[field].strip() for field in (
                "record_id", "source_search_id", "title", "stage",
                "decision", "reviewer_id", "decided_at_utc"
            )):
                errors.append(f"row {line}: missing required provenance")
            key = (row["record_id"], row["stage"], row["reviewer_id"])
            if not valid_utc_timestamp(row["decided_at_utc"]):
                errors.append(f"row {line}: invalid UTC decision timestamp")
            if row["doi"].strip() and not DOI_PATTERN.fullmatch(row["doi"].strip()):
                errors.append(f"row {line}: invalid DOI")
            if row["year"].strip() and not re.fullmatch(r"\d{4}", row["year"].strip()):
                errors.append(f"row {line}: invalid publication year")
            if row["stage"] not in STAGES or row["decision"] not in DECISIONS:
                errors.append(f"row {line}: invalid stage/decision")
            if row["decision"] == "exclude" and row["reason_code"] not in REASONS:
                errors.append(f"row {line}: exclusion requires a reason code")
            if row["decision"] != "exclude" and row["reason_code"].strip():
                errors.append(f"row {line}: reason_code reserved for exclusions")
            if row["reason_code"] == "other" and not row["notes"].strip():
                errors.append(f"row {line}: 'other' requires notes")
            if row["full_text_access"] not in {"", "yes", "no", "partial"}:
                errors.append(f"row {line}: invalid full_text_access")
            if row["stage"] == "full_text" and row["decision"] == "include" and row["full_text_access"] != "yes":
                errors.append(f"row {line}: full-text include requires full_text_access=yes")
            if row["decision"] == "awaiting_access" and row["full_text_access"] == "yes":
                errors.append(f"row {line}: awaiting_access contradicts full_text_access=yes")
            if key in seen:
                errors.append(f"row {line}: duplicate record/stage/reviewer")
            seen.add(key)
    return errors


CHART_FIELDS = (
    "report_doi", "study_id", "n", "setting", "design",
    "predictor_or_manipulation", "outcome", "reported_result",
    "source_location", "critical_limit", "status",
    "reported_regression_df", "audit_flags",
)
CHART_FLAGS = {"SOURCE_N_DF_CONFLICT", "PUNISHER_ANALYSIS_N_NOT_STATED"}


def validate_chart(path=BASE / "fulltext_study_level_2026-10-28.csv"):
    """Validate chart structure and require disclosure of impossible reported df.

    Returns (errors, warnings). Flagged source anomalies are warnings, not
    silently corrected or treated as scientific validation.
    """
    errors, warnings = [], []
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != list(CHART_FIELDS):
            return (["Study-chart header mismatch"], [])
        seen = set()
        for row in reader:
            line = reader.line_num
            if None in row or any(value is None for value in row.values()):
                errors.append(f"chart row {line}: malformed CSV")
                continue
            if not all(row[field].strip() for field in (
                "report_doi", "study_id", "n", "setting", "design",
                "predictor_or_manipulation", "outcome", "reported_result",
                "source_location", "critical_limit", "status"
            )):
                errors.append(f"chart row {line}: missing required study provenance")
            if not DOI_PATTERN.fullmatch(row["report_doi"].strip()):
                errors.append(f"chart row {line}: invalid DOI")
            if row["study_id"] in seen:
                errors.append(f"chart row {line}: duplicate study_id")
            seen.add(row["study_id"])
            try:
                n = int(row["n"])
                if n < 1:
                    raise ValueError
            except ValueError:
                errors.append(f"chart row {line}: invalid positive n")
                continue
            flags = {value for value in row["audit_flags"].split(";") if value}
            if not flags.issubset(CHART_FLAGS):
                errors.append(f"chart row {line}: unknown audit flag")
            reported_df = row["reported_regression_df"].strip()
            if reported_df:
                try:
                    df = int(reported_df)
                    if df < 1:
                        raise ValueError
                except ValueError:
                    errors.append(f"chart row {line}: invalid residual df")
                    continue
                # A regression with an intercept has residual df strictly < N.
                conflict = df >= n
                if conflict and "SOURCE_N_DF_CONFLICT" not in flags:
                    errors.append(f"chart row {line}: df>=n without source-conflict flag")
                if not conflict and "SOURCE_N_DF_CONFLICT" in flags:
                    errors.append(f"chart row {line}: stale source-conflict flag")
            elif "SOURCE_N_DF_CONFLICT" in flags:
                errors.append(f"chart row {line}: flagged df conflict without reported df")
            if flags:
                warnings.append(f"chart row {line} ({row['study_id']}): {','.join(sorted(flags))}")
    return errors, warnings


if __name__ == "__main__":
    problems = validate()
    chart_problems, chart_warnings = validate_chart()
    problems.extend(chart_problems)
    for warning in chart_warnings:
        print("M03 SOURCE WARNING: " + warning, file=sys.stderr)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        raise SystemExit(1)
    print("M03 screening and study chart schema valid; flagged source anomalies remain unresolved; no scientific evidence verified.")
