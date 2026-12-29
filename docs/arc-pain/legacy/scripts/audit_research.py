#!/usr/bin/env python3
"""Static research-integrity audit. This is NOT scientific validation."""
from __future__ import annotations
import csv
import hashlib
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

try:
    import yaml
except ImportError as exc:
    raise SystemExit("Install PyYAML: python -m pip install 'PyYAML>=6,<7'") from exc

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parents[2] / "scripts"))
from article_metadata import load_article, document, DOCUMENT_FIELDS
EXPECTED = {f"M{i:02}" for i in range(1, 7)}
PAPERS = {f"P{i:02}" for i in range(1, 11)}
PROGRAMME = "docs/arc-pain"
REGISTER = f"{PROGRAMME}/resource-register.csv"
OLD_PREFIX = "manuscripts/MSC-PAIN-P01/all_pain_manuscripts/"
# SHA-256 of sorted original_path<TAB>original_blob_sha<LF> records from
# 3811bcee84951cb98197af4019de7bd72582c784, excluding the duplicate CC BY licence.
# This fingerprints the immutable provenance without a second path register
# or a network/history dependency in shallow CI checkouts.
MIGRATION_SHA256 = "f388ed3aafe0392c7b4eddbd48d98513d505796fc3b4d1ab43178d677f1b36cb"
REGISTER_FIELDS = (
    "resource_id", "path", "category", "source_article", "scientific_owner",
    "character", "applicable_articles", "purpose", "status", "provenance",
    "original_path", "original_blob_sha", "readme_articles", "readme_label",
)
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
        if relative == "manuscripts/PROGRAM.md":
            return ROOT.parent / "PROGRAM.md"
        if relative == "manuscripts/README.md":
            return ROOT.parents[2] / "manuscripts" / "README.md"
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


def article_set(value: str, source: str, errors: list[str]) -> set[str]:
    articles = value.split(";") if value else []
    if len(articles) != len(set(articles)) or not set(articles) <= PAPERS:
        errors.append(f"{source}: invalid or duplicate paper IDs {value!r}")
    return set(articles)


def resource_rows(repo: Path, errors: list[str]) -> list[dict[str, str]]:
    try:
        with (repo / REGISTER).open(encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            if tuple(reader.fieldnames or ()) != REGISTER_FIELDS:
                errors.append(f"{REGISTER}: invalid columns")
                return []
            rows = list(reader)
    except (OSError, UnicodeError, csv.Error) as exc:
        errors.append(f"{REGISTER}: cannot read registry: {exc}")
        return []
    if any(None in row or None in row.values() for row in rows):
        errors.append(f"{REGISTER}: incomplete or extra CSV fields")
        return []
    return rows


def audit_resource_rows(repo: Path, rows: list[dict[str, str]], errors: list[str]):
    ids, paths, moved, continuations = set(), set(), {}, {}
    for row in rows:
        rid, relative = row["resource_id"], row["path"]
        if not re.fullmatch(r"PAIN-R\d{3,}", rid) or rid in ids:
            errors.append(f"{rid}: invalid or duplicate resource ID")
        ids.add(rid)
        path = repo / relative
        if (not relative or not path.resolve().is_relative_to(repo.resolve())
                or path.relative_to(repo).as_posix() != relative
                or ".." in Path(relative).parts or "\\" in relative
                or path.is_symlink() or not path.is_file()):
            errors.append(f"{rid}: missing or invalid resource path {relative}")
        if relative in paths:
            errors.append(f"{rid}: duplicate resource path {relative}")
        paths.add(relative)
        if any(not row[key].strip() for key in REGISTER_FIELDS[:10]):
            errors.append(f"{rid}: required registry field missing")
        applicable = article_set(row["applicable_articles"], rid, errors)
        linked = article_set(row["readme_articles"], rid, errors)
        owner = row["source_article"]
        if not applicable or owner not in applicable | {"ARC-PAIN"}:
            errors.append(f"{rid}: orphan resource or invalid source paper {owner}")
        if row["scientific_owner"] != "Mateusz Pomianek":
            errors.append(f"{rid}: invalid scientific owner")
        if not linked <= applicable or bool(linked) != bool(row["readme_label"].strip()):
            errors.append(f"{rid}: inconsistent README scope/label")
        if row["character"] not in {"shared", "dedicated", "historical"}:
            errors.append(f"{rid}: invalid resource character")
        if (row["character"] == "historical") != (row["status"] == "historical_reference"):
            errors.append(f"{rid}: inconsistent historical resource status")

        provenance, original, blob = (row[key] for key in
                                       ("provenance", "original_path", "original_blob_sha"))
        if provenance in {"moved_pr168", "continuation_pr168"}:
            if not original.startswith(OLD_PREFIX) or not re.fullmatch(r"[a-f0-9]{40}", blob):
                errors.append(f"{rid}: invalid migration provenance")
            elif provenance == "moved_pr168":
                if original in moved:
                    errors.append(f"{rid}: duplicate migrated source path {original}")
                moved[original] = blob
                if relative != f"{PROGRAMME}/legacy/{original[len(OLD_PREFIX):]}":
                    errors.append(f"{rid}: noncanonical migration target")
            else:
                continuations[rid] = (original, blob)
        elif provenance == "cross_article_reference":
            if (owner not in PAPERS or not relative.startswith(f"manuscripts/MSC-PAIN-{owner}/")
                    or original or blob):
                errors.append(f"{rid}: invalid cross-article provenance")
        elif re.fullmatch(r"added_pr\d+", provenance):
            if original or blob or not relative.startswith(f"{PROGRAMME}/"):
                errors.append(f"{rid}: invalid programme-resource provenance")
        else:
            errors.append(f"{rid}: unknown provenance {provenance}")

        # These stored outputs are historical; fresh results belong to a new
        # artefact. The numerical baseline check remains separate and unchanged.
        if provenance == "moved_pr168" and relative.startswith(f"{PROGRAMME}/legacy/simulations/results/") and path.is_file():
            contents = path.read_bytes()
            git_blob = hashlib.sha1(f"blob {len(contents)}\0".encode() + contents).hexdigest()
            if git_blob != blob:
                errors.append(f"{rid}: migrated synthetic output changed")

    fingerprint = hashlib.sha256(
        "".join(f"{p}\t{sha}\n" for p, sha in sorted(moved.items())).encode()
    ).hexdigest()
    if len(moved) != 104 or fingerprint != MIGRATION_SHA256:
        errors.append("PR #168: migrated provenance does not match all 104 original files")
    for rid, (original, blob) in continuations.items():
        if moved.get(original) != blob:
            errors.append(f"{rid}: continuation does not match its original source")
    local_results = repo / PROGRAMME / "legacy/simulations/results/_local"
    actual = {p.relative_to(repo).as_posix() for p in (repo / PROGRAMME).rglob("*")
              if p.is_file() and "__pycache__" not in p.parts
              and not p.is_relative_to(local_results)}
    for missing in sorted(actual - paths - {REGISTER}):
        errors.append(f"Unregistered programme resource: {missing}")
    if (repo / OLD_PREFIX).exists():
        errors.append(f"Obsolete programme directory still exists: {OLD_PREFIX}")


def markdown_destinations(content: str):
    """Local validation covers inline Markdown links/images, not URL liveness."""
    for match in re.finditer(r"\[[^\]\n]+\]\((<[^>\n]+>|[^)\s]+)(?:\s+[\"'][^\n]*?[\"'])?\)", content):
        yield match.group(1).strip("<>")


def local_markdown_target(repo: Path, source: Path, destination: str, errors: list[str]):
    try:
        parsed = urlsplit(destination)
    except ValueError:
        errors.append(f"{source.relative_to(repo)}: malformed link {destination}")
        return None
    if parsed.scheme or parsed.netloc:
        # Frozen Git history references may intentionally name the old path.
        active_prefixes = [f"/MatPomGit/arc-neuro/{kind}/{ref}/{OLD_PREFIX}"
                           for kind in ("blob", "tree", "raw") for ref in ("main", "refs/heads/main")]
        if ((parsed.netloc.lower() == "github.com"
             and unquote(parsed.path).lower().startswith(tuple(p.lower() for p in active_prefixes)))
                or (parsed.netloc.lower() == "raw.githubusercontent.com"
                    and unquote(parsed.path).lower().startswith(f"/matpomgit/arc-neuro/main/{OLD_PREFIX.lower()}"))):
            errors.append(f"{source.relative_to(repo)}: obsolete active URL {destination}")
        return None
    if not parsed.path and not parsed.fragment:
        return None
    relative = unquote(parsed.path)
    target = (source.parent / relative).resolve() if relative else source.resolve()
    projected = None
    if (not target.exists() and target.name in DOCUMENT_FIELDS and target.parent.parent == repo.resolve() / "manuscripts"
            and target.parent.name.startswith("MSC-PAIN-") and (target.parent / "article.yaml").is_file()):
        projected = document(load_article(target.parent), target.name)
        if projected is not None:
            target = target.parent / "article.yaml"
    if (not target.is_relative_to(repo.resolve()) or not target.exists()
            or "all_pain_manuscripts" in Path(relative).parts):
        errors.append(f"{source.relative_to(repo)}: invalid local link {destination}")
        return None
    if target.is_dir() and (target / "README.md").is_file():
        target /= "README.md"
    if parsed.fragment and (projected is not None or target.suffix.lower() == ".md"):
        # ATX headings in the programme use GitHub-style slugs. Keep explicit
        # HTML anchors and duplicate heading suffixes valid as well.
        content = projected if projected is not None else target.read_text(encoding="utf-8")
        headings = re.findall(r"^#{1,6}\s+(.+?)\s*#*\s*$", content, flags=re.MULTILINE)
        anchors = set()
        for heading in headings:
            slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
            candidate, number = slug, 1
            while candidate in anchors:
                candidate = f"{slug}-{number}"
                number += 1
            anchors.add(candidate)
        anchors.update(re.findall(r'(?:id|name)=["\']([^"\']+)["\']',
                                  content))
        if unquote(parsed.fragment) not in anchors:
            errors.append(f"{source.relative_to(repo)}: missing Markdown anchor {destination}")
            return None
    return target.relative_to(repo.resolve()).as_posix()


def check_readme(repo: Path, paper: str, rows: list[dict[str, str]], errors: list[str]):
    folder = repo / "manuscripts" / f"MSC-PAIN-{paper}"
    readme = folder / "article.yaml"
    try:
        article = load_article(folder)
        content = document(article, "README.md")
    except (OSError, ValueError, TypeError) as exc:
        errors.append(f"{paper}: invalid article metadata: {exc}")
        return
    sections = re.split(r"^## Shared research resources\s*$", content, flags=re.MULTILINE)
    if len(sections) != 2:
        errors.append(f"{paper}: expected exactly one Shared research resources section")
        return
    body = re.split(r"^##\s", sections[1], maxsplit=1, flags=re.MULTILINE)[0]
    if "../../docs/arc-pain/resource-register.csv" not in set(markdown_destinations(body)):
        errors.append(f"{paper}: missing canonical resource register link")
    actual = []
    for line in body.splitlines():
        if not line.startswith("- "):
            continue
        match = re.fullmatch(r"- \[([^\]]+)\]\(([^)]+)\) \(`(PAIN-R\d{3,})`\)\.", line)
        if not match:
            errors.append(f"{paper}: malformed resource link {line}")
            continue
        label, destination, rid = match.groups()
        target = local_markdown_target(repo, readme, destination, errors)
        actual.append((rid, label, target))
    expected = {(row["resource_id"], row["readme_label"], row["path"])
                for row in rows if paper in row["readme_articles"].split(";")}
    if len(actual) != len(set(actual)) or set(actual) != expected:
        errors.append(f"{paper}: README resource links do not match register: "
                      f"missing {sorted(expected - set(actual))}; unexpected {sorted(set(actual) - expected, key=str)}")
    if not any(row["category"] != "programme" and paper in row["readme_articles"].split(";")
               for row in rows):
        errors.append(f"{paper}: no paper-specific resource links")
    for name in ("study.md", "ROADMAP.md"):
        content = document(article, name)
        if not content or not ({"article.yaml", "README.md#shared-research-resources"} & set(markdown_destinations(content))):
            errors.append(f"{paper}/{name}: missing shared research resources link")
    if "# Shared research resources: README.md#shared-research-resources; ../../docs/arc-pain/resource-register.csv" not in article["study"]["provenance"]:
        errors.append(f"{paper}/study.yaml: missing shared research resources pointer")


def audit_programme(repo: Path = ROOT.parents[2]) -> list[str]:
    """Check current programme navigation and frozen migration provenance."""
    repo = repo.resolve()
    errors: list[str] = []
    rows = resource_rows(repo, errors)
    if not rows:
        return errors or [f"{REGISTER}: no resources"]
    audit_resource_rows(repo, rows, errors)
    for paper in sorted(PAPERS):
        check_readme(repo, paper, rows, errors)

    folders = [repo / PROGRAMME, *(repo / "manuscripts" / f"MSC-PAIN-{paper}"
                                   for paper in sorted(PAPERS))]
    graph = {}
    for folder in folders:
        for source in sorted(folder.rglob("*.md")):
            graph[source.relative_to(repo).as_posix()] = {
                target for destination in markdown_destinations(source.read_text(encoding="utf-8"))
                if (target := local_markdown_target(repo, source, destination, errors)) is not None
            }
    for paper in sorted(PAPERS):
        folder = repo / "manuscripts" / f"MSC-PAIN-{paper}"
        article = load_article(folder)
        source = folder / "article.yaml"
        graph[source.relative_to(repo).as_posix()] = {
            target for name in DOCUMENT_FIELDS if (content := document(article, name))
            for destination in markdown_destinations(content)
            if (target := local_markdown_target(repo, source, destination, errors)) is not None
        }
    reachable = set()
    pending = [f"{PROGRAMME}/PROGRAM.md", *(f"manuscripts/MSC-PAIN-{paper}/article.yaml"
                                             for paper in sorted(PAPERS))]
    while pending:
        source = pending.pop()
        if source not in reachable:
            reachable.add(source)
            pending.extend(graph.get(source, ()))
    for row in rows:
        if (row["path"] not in reachable and row["character"] != "historical"
                and row["status"] != "technical_only"
                and not (row["status"] == "synthetic_only" and row["category"] in {"code", "synthetic_result"})):
            errors.append(f"{row['resource_id']}: resource not reachable from programme or paper README: {row['path']}")
    return errors

def bibliography_keys(path: Path) -> set[str]:
    return set(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", path.read_text(encoding="utf-8")))


def without_tex_comments(content: str) -> str:
    return re.sub(r"(?<!\\)%[^\n]*", "", content)


def audit_manuscript_citations(folder: Path, errors: list[str]):
    """Resolve literal bibliography declarations from this manuscript's main.tex."""
    main = folder / "main.tex"
    if not main.is_file():
        errors.append(f"{main}: missing manuscript source")
        return
    declarations = re.findall(r"\\addbibresource(?:\[[^\]]*\])?\{([^}]+)\}",
                              without_tex_comments(main.read_text(encoding="utf-8")))
    keys = set()
    for declaration in declarations:
        resource = (folder / declaration.strip()).resolve()
        if (not resource.is_relative_to(folder.parent.resolve())
                or Path(declaration.strip()).is_absolute()
                or resource.suffix != ".bib" or not resource.is_file()):
            errors.append(f"{main}: missing or invalid bibliography {declaration}")
            continue
        keys.update(bibliography_keys(resource))
    cites = re.compile(r"\\(?:paren|text|auto|foot|super)?cite(?:\[[^\]]*\]){0,2}\{([^}]+)\}")
    for path in sorted([main, *folder.glob("sections/**/*.tex"), *folder.glob("figures/**/*.tex")]):
        if not path.is_file():
            continue
        content = path.read_text(encoding="utf-8")
        for group in cites.findall(without_tex_comments(content)):
            for key in group.split(","):
                if key.strip() not in keys:
                    errors.append(f"{path}: citation missing {key.strip()}")
        if "**" in content:
            errors.append(f"{path}: Markdown syntax in LaTeX")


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
    if root.resolve() == ROOT:
        require_file(root, state.get("current_programme"), errors, "current programme")
        require_file(root, state.get("repository", {}).get("manuscript_index"),
                     errors, "historical manuscript index")
        for item in state.get("current_blockers", []):
            require_file(root, item.get("source"), errors, f"historical gate {item.get('id')}")
        for path in state.get("ai_handoff", {}).get("read_first", []):
            require_file(root, path, errors, "historical handoff")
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
            if root.resolve() == ROOT:
                for key in ("claim_ledger", "evidence_registry", "protocol_deviation_log"):
                    require_file(root, protocol.get(key), errors, f"{mid} protocol {key}")
                if "literature_audit" in protocol:
                    require_file(root, protocol["literature_audit"], errors, f"{mid} literature audit")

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
    if bib.is_file():
        keys = bibliography_keys(bib)
    for folder in manuscript_dirs(root):
        audit_manuscript_citations(folder, errors)

    citation_path = root / "research/citation_verification.csv"
    require_file(root, "research/citation_verification.csv", errors, "citation verification")
    if citation_path.is_file() and bib.is_file():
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
    errors = audit(ROOT) + audit_programme()
    if errors:
        print("FAIL: ARC-PAIN static research quality audit")
        for err in errors:
            print(" -", err)
        return 1
    print("PASS: ARC-PAIN metadata, six protocols, evidence/claims, citation IDs, "
          "contracts; P01-P10 programme resource registry, local links and migration provenance.")
    print("NOT VERIFIED: scientific truth, actual review execution, LaTeX compilation, independent numerical reproduction, ethics, submission readiness.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
