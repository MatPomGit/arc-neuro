#!/usr/bin/env python3
"""Structural checks for M03 targeted source charts; NOT an eligibility/PRISMA audit.

Totals are author-reported and are used only as internal reconciliation sentinels.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
M03 = Path("protocols") / "M03"
DOI_RE = re.compile(r"10\.\d{4,9}/\S+", re.IGNORECASE)
CHARTS = {
    "fulltext_2025_study_units.csv": ("source_id", "doi", "study_unit", "final_n"),
    "karma_helping_2026_study_units.csv": (
        "source_id", "doi", "study_unit", "recruited_or_final_n_per_prose"),
    "karma_victim_blame_2024_study_unit.csv": (
        "source_id", "doi", "report_study_id", "recruited_total_n",
        "focal_analytic_total_n"),
}
# NOT independently verified raw-data Ns; these are published/source-text numbers.
AUTHOR_REPORTED_TOTALS = {"M03-C006": 2184, "M03-C007": 3430, "M03-C011": 6049}
REQUIRED_FINDINGS = {
    "M03-QA-001": ("M03-C002", "UNRESOLVED"),
    "M03-QA-002": ("M03-C006", "UNRESOLVED"),
    "M03-QA-003": ("M03-C006", "DOCUMENTED_DIFFERENT_ESTIMANDS"),
    "M03-QA-004": ("M03-C011", "UNRESOLVED"),
    "M03-QA-005": ("M03-C012", "RECONCILED_AS_DIFFERENT_POPULATIONS"),
}


def read_rows(path, required, errors):
    if not path.is_file():
        errors.append(f"missing evidence file: {path.name}")
        return []
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not reader.fieldnames or not set(required).issubset(reader.fieldnames):
            errors.append(f"{path.name}: missing required header fields")
            return []
        out = []
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                errors.append(f"{path.name}:{reader.line_num}: malformed CSV row")
                continue
            if any(not row[name].strip() for name in required):
                errors.append(f"{path.name}:{reader.line_num}: empty required cell")
            out.append(row)
        return out


def positive_int(value, where, errors):
    try:
        number = int(value)
        if number <= 0:
            raise ValueError
        return number
    except (TypeError, ValueError):
        errors.append(f"{where}: invalid positive integer")
        return 0


def audit(root=ROOT):
    errors, warnings = [], []
    base = ROOT.parents[2] / "manuscripts" / "MSC-PAIN-P03" if root.resolve() == ROOT else root / M03
    candidates = read_rows(base / "candidate_sources_2026-10-28.csv",
                           ("candidate_id", "doi", "title", "year", "screening_status"), errors)
    by_id, doi_to_id = {}, {}
    for row in candidates:
        cid, doi = row["candidate_id"].strip(), row["doi"].strip().lower()
        if cid in by_id:
            errors.append(f"duplicate candidate ID: {cid}")
        if doi in doi_to_id:
            errors.append(f"duplicate DOI: {doi}")
        if not DOI_RE.fullmatch(doi):
            errors.append(f"{cid}: invalid DOI")
        if row["screening_status"] != "awaiting_formal_screening":
            errors.append(f"{cid}: unexpected formal screening claim")
        by_id[cid] = doi
        doi_to_id[doi] = cid

    seen_units, source_units, sample_sums = set(), set(), {}
    for filename, required in CHARTS.items():
        for row in read_rows(base / filename, required, errors):
            sid = row["source_id"].strip()
            unit = row.get("study_unit", row.get("report_study_id", "")).strip()
            doi = row["doi"].strip().lower()
            if sid not in by_id or doi != by_id.get(sid):
                errors.append(f"{filename}: missing/mismatched candidate DOI for {unit}")
            if unit in seen_units:
                errors.append(f"duplicate study/sample unit: {unit}")
            seen_units.add(unit)
            source_units.add((sid, unit))
            nfield = ("final_n" if "final_n" in row else
                      "recruited_or_final_n_per_prose" if
                      "recruited_or_final_n_per_prose" in row else "recruited_total_n")
            n = positive_int(row[nfield], f"{filename}:{unit}", errors)
            sample_sums[sid] = sample_sums.get(sid, 0) + n
            if "focal_analytic_total_n" in row:
                focal = positive_int(row["focal_analytic_total_n"], f"{unit} analytic N", errors)
                if focal > n:
                    errors.append(f"{unit}: analytic N exceeds recruited N")
                if sid == "M03-C012" and (n, focal) != (1416, 831):
                    errors.append(f"{unit}: published recruited/analytic N sentinel mismatch")
    for sid, expected in AUTHOR_REPORTED_TOTALS.items():
        if sample_sums.get(sid) != expected:
            errors.append(f"{sid}: chart N sum differs from author-reported {expected}")
    if sample_sums.get("M03-C012") != 1416:
        errors.append("M03-C012: recruited total differs from published 1416")

    findings = read_rows(base / "source_discrepancy_ledger.csv",
                         ("finding_id", "candidate_id", "study_unit", "doi",
                          "kind", "source_value_a", "source_value_b",
                          "resolution_status", "synthesis_impact", "next_evidence_gate"),
                         errors)
    by_finding = {}
    for row in findings:
        fid, sid, doi = row["finding_id"], row["candidate_id"], row["doi"].lower()
        if fid in by_finding:
            errors.append(f"duplicate evidence audit finding: {fid}")
        by_finding[fid] = row
        if sid not in by_id or doi != by_id.get(sid):
            errors.append(f"{fid}: candidate/DOI provenance mismatch")
        if (sid, row["study_unit"]) not in source_units and sid != "M03-C002":
            errors.append(f"{fid}: unknown chart study unit")
        if row["resolution_status"] == "UNRESOLVED":
            warnings.append(f"{fid}: unresolved source-level discrepancy")
    for fid, (sid, state) in REQUIRED_FINDINGS.items():
        row = by_finding.get(fid)
        if row is None or row["candidate_id"] != sid or row["resolution_status"] != state:
            errors.append(f"{fid}: missing or incorrectly classified required finding")
    return errors, warnings


if __name__ == "__main__":
    problems, caution = audit()
    for warning in caution:
        print("M03 SOURCE WARNING: " + warning, file=sys.stderr)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        raise SystemExit(1)
    print("M03 targeted evidence map STRUCTURE PASS; unresolved warnings preserved.")
    print("NOT VERIFIED: full-data Ns, preregistrations, formal screening, PRISMA and causal claims.")
