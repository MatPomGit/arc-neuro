#!/usr/bin/env python3
"""Static research-integrity audit. This is NOT scientific validation."""
from __future__ import annotations
import csv
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError as exc:
    raise SystemExit("Install PyYAML: python -m pip install 'PyYAML>=6,<7'") from exc

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {f"M{i:02}" for i in range(1, 7)}
LEGACY_FOLDERS = (
    "01_core_model", "02_future_anxiety", "03_morality_religiosity",
    "04_defensive_beliefs", "05_neurocognitive", "06_dyadic_dynamics",
)


def manuscript_dirs(root: Path):
    if root.resolve() == ROOT:
        return [ROOT.parents[2] / "manuscripts" / f"MSC-PAIN-P{i:02}" for i in range(1, 7)]
    return [root / "manuscripts" / name for name in LEGACY_FOLDERS]


def resolve_path(root: Path, relative: str):
    """Resolve historical ledger paths to the sole canonical ARC files.

    Explicit fixture roots retain the historical layout. Do not copy or
    regenerate evidence merely to satisfy the audit.
    """
    if root.resolve() == ROOT:
        if relative == "manuscripts/references.bib":
            return ROOT.parents[2] / "manuscripts" / "references.bib"
        for i, folder in enumerate(manuscript_dirs(root), 1):
            for prefix in (f"manuscripts/{LEGACY_FOLDERS[i-1]}", f"protocols/M{i:02}"):
                if relative == prefix:
                    return folder
                if relative.startswith(prefix + "/"):
                    return folder / relative[len(prefix)+1:]
    return root / relative


def load(root: Path, relative: str):
    with resolve_path(root, relative).open(encoding="utf-8") as stream:
        return yaml.safe_load(stream)

def require_file(root: Path, path, errors: list[str], source: str):
    if not isinstance(path, str) or not path:
        errors.append(f"{source}: invalid path")
    elif not resolve_path(root, path).exists():
        errors.append(f"{source}: missing {path}")

def ensure_unique(rows, label: str, errors: list[str]):
    seen = {}
    if not isinstance(rows, list):
        errors.append(f"{label}: expected list")
        return seen
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str):
            errors.append(f"{label}: malformed record")
            continue
        if row["id"] in seen:
            errors.append(f"{label}: duplicate ID {row['id']}")
        seen[row["id"]] = row
    return seen

def audit(root: Path = ROOT) -> list[str]:
    errors = []
    required = ("PROJECT_STATE.yaml", "manuscripts/publication_matrix.yaml",
                "research/quality_manifest.yaml", "research/evidence_registry.yaml",
                "research/claim_ledger.yaml", "research/risk_register.yaml",
                "research/literature_search_log.yaml", "docs/data_management_plan.md",
                "docs/reproducibility.md", "docs/publication_release_checklist.md",
                "docs/research_workflow.md", "CITATION.cff")
    for path in required:
        require_file(root, path, errors, "required")
    if errors:
        return errors

    state = load(root, "PROJECT_STATE.yaml")
    papers = ensure_unique(state["portfolio_control"]["papers"], "project papers", errors)
    matrix = load(root, "manuscripts/publication_matrix.yaml")
    ownership = ensure_unique(matrix["manuscripts"], "publication matrix", errors)
    if set(papers) != EXPECTED or set(ownership) != EXPECTED:
        errors.append("Paper IDs must match M01-M06 in both source manifests")
    if state["evidence_state"].get("empirical_human_data") != "not_planned":
        errors.append("Human-data state changed; requires independent ethical review")
    for mid in sorted(EXPECTED):
        paper, owner = papers.get(mid), ownership.get(mid)
        if not paper or not owner:
            continue
        require_file(root, paper.get("manuscript_path"), errors, f"{mid} manuscript")
        if not paper.get("target_venue") or not paper.get("alternate_venue"):
            errors.append(f"{mid}: missing journal targets")
        if "not_submitted" not in str(paper.get("target_venue_status")):
            errors.append(f"{mid}: venue status requires manual publication review")
        require_file(root, owner.get("protocol"), errors, f"{mid} protocol")
        if resolve_path(root, str(owner.get("protocol"))).exists():
            protocol = load(root, owner["protocol"])
            if protocol.get("id") != mid or protocol.get("status") != "draft_not_preregistered":
                errors.append(f"{mid}: protocol ID/status not validated")
            if protocol.get("externally_registered") is not False or protocol.get("registration_identifier") is not None:
                errors.append(f"{mid}: unsupported external registration")
            if protocol.get("human_participant_recruitment") is not False:
                errors.append(f"{mid}: new participant research requires ethics gate")
            if protocol.get("confirmatory_results_eligible") is not False:
                errors.append(f"{mid}: confirmatory readiness unsupported")

    claims = ensure_unique(load(root, "research/claim_ledger.yaml")["claims"], "claims", errors)
    evidence = ensure_unique(load(root, "research/evidence_registry.yaml")["evidence"], "evidence", errors)
    used = {}
    for mid, owner in ownership.items():
        claim_id = owner.get("primary_claim_owner")
        if claim_id in used:
            errors.append(f"duplicate primary claim owner: {claim_id}")
        used[claim_id] = mid
        if claim_id not in claims or claims[claim_id].get("owner") != mid:
            errors.append(f"{mid}: no uniquely owned primary claim")
    for cid, claim in claims.items():
        if claim.get("owner") not in EXPECTED:
            errors.append(f"{cid}: invalid paper owner")
        for eid in claim.get("evidence_ids", []):
            if eid not in evidence or evidence[eid].get("owner") != claim.get("owner"):
                errors.append(f"{cid}: unknown or mismatched evidence {eid}")
        if claim.get("status") in ("confirmed_human_effect", "empirically_validated"):
            errors.append(f"{cid}: unsupported confirmation status")
    for eid, ev in evidence.items():
        if ev.get("class") != "synthetic":
            errors.append(f"{eid}: new evidence class requires review")
            continue
        for key in ("artifact", "generator", "code"):
            require_file(root, ev.get(key), errors, f"{eid} {key}")
        if any(word in ("human_effect", "psychological_causation", "clinical_validity",
                        "social_contagion_validation") for word in ev.get("can_support", [])):
            errors.append(f"{eid}: synthetic data incorrectly support human mechanisms")
        if ev.get("status") == "illustrative_not_independently_regenerated":
            if ev.get("version_commit") or ev.get("artifact_sha256"):
                errors.append(f"{eid}: unfrozen synthetic file has release identifiers")

    manifest = load(root, "research/quality_manifest.yaml")
    for name, entry in manifest.get("artifacts", {}).items():
        require_file(root, entry.get("path") if isinstance(entry, dict) else None,
                     errors, f"quality manifest {name}")
    schema = {
        "protocols/M03/search_log.csv": ("search_id", "exact_query", "returned_count"),
        "protocols/M03/charting_schema.csv": ("study_id", "source_doi", "target_role"),
        "protocols/M04/extraction_schema.csv": ("study_id", "accuracy_effect", "norm_effect"),
        "protocols/M05/evidence_matrix.csv": ("source_id", "task", "contrast")
    }
    for path, required_fields in schema.items():
        require_file(root, path, errors, "extraction schema")
        if resolve_path(root, path).is_file():
            with resolve_path(root, path).open(encoding="utf-8", newline="") as source:
                headers = next(csv.reader(source), [])
            if any(field not in headers for field in required_fields):
                errors.append(f"{path}: incomplete required schema")

    bib = resolve_path(root, "manuscripts/references.bib")
    require_file(root, "manuscripts/references.bib", errors, "bibliography")
    if bib.exists():
        keys = set(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", bib.read_text(encoding="utf-8")))
        cites = re.compile(r"\\(?:paren|text|auto|foot|super)?cite(?:\[[^\]]*\]){0,2}\{([^}]+)\}")
        for path in sorted(
            path for folder in manuscript_dirs(root)
            for path in [folder / "main.tex", *folder.glob("sections/**/*.tex"), *folder.glob("figures/**/*.tex")]
            if path.is_file()
        ):
            content = path.read_text(encoding="utf-8")
            for group in cites.findall(content):
                for key in group.split(","):
                    if key.strip() not in keys:
                        errors.append(f"{path}: citation missing {key.strip()}")
            if "**" in content:
                errors.append(f"{path}: Markdown syntax in LaTeX")

    citation_path = root / "research/citation_verification.csv"
    require_file(root, "research/citation_verification.csv", errors, "citation verification")
    if citation_path.is_file() and bib.exists():
        with citation_path.open(encoding="utf-8", newline="") as stream:
            citations = list(csv.DictReader(stream))
        registered = [row.get("citation_key", "") for row in citations]
        if len(registered) != len(set(registered)):
            errors.append("citation verification: duplicated keys")
        if set(registered) != keys:
            errors.append(f"citation verification: missing {sorted(keys-set(registered))}, orphan {sorted(set(registered)-keys)}")
        metadata_states = {"pending_external_check", "verified", "correction_required"}
        retraction_states = {"not_checked", "checked_no_notice_as_of_date", "notice_found"}
        support_states = {"not_checked", "supports_specific_claim", "background_only", "needs_rewrite"}
        for row in citations:
            key = row.get("citation_key", "?")
            if row.get("metadata_verification") not in metadata_states:
                errors.append(f"{key}: invalid metadata verification state")
            if row.get("retraction_check") not in retraction_states:
                errors.append(f"{key}: invalid retraction state")
            if row.get("claim_support_check") not in support_states:
                errors.append(f"{key}: invalid claim support state")
            if row.get("metadata_verification") == "verified":
                if not row.get("verification_date") or not row.get("notes"):
                    errors.append(f"{key}: claimed verification requires date and provenance notes")
    return errors

def main() -> int:
    errors = audit(ROOT)
    if errors:
        print("FAIL: ARC-PAIN static research quality audit")
        for err in errors:
            print(" -", err)
        return 1
    print("PASS: ARC-PAIN metadata, six protocols, evidence/claims, citation IDs, contracts.")
    print("NOT VERIFIED: scientific truth, actual review execution, LaTeX compilation, independent numerical reproduction, ethics, submission readiness.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
