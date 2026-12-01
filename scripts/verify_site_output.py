"""Inspect curated generated HTML after a strict MkDocs build."""
from __future__ import annotations
import re
import json
from html import unescape
import sys
from pathlib import Path
from validate_pages import EDITORIAL, reviewed_pdf, valid_pdf_registry, ROOT

def validate(site: Path, root: Path = ROOT) -> list[str]:
    if not site.is_dir() or site.is_symlink():
        return ["site directory missing or symlink"]
    html = sorted(site.rglob("*.html"))
    if not html or not (site / "index.html").is_file() or not (site / "projects" / "index.html").is_file():
        return ["required output HTML missing"]
    required = ["articles", "ndd", "affect", "cognition", "social", "psychometrics"]
    if any(not (site / name / "index.html").is_file() for name in required):
        return ["curated article HTML missing"]
    forbidden = re.compile(
        r"AGENT_WORKFLOW|CONTRIBUTING\.md|agents\.md|MatPomGit/devices|"
        r"neuro_paper_slots|research-autopilot|instructions to agent|"
        r"notatk\\w* dla autora|/docs/security/|/(?:papers/(?:ndd|affect|cognition|social|psychometrics)/|manuscripts/MSC-)",
        re.IGNORECASE,
    )
    errors = []
    try:
        policy = json.loads((root / "config/pages-policy.json").read_text(encoding="utf-8"))
        if not valid_pdf_registry(policy):
            errors.append("invalid PDF registry")
        else:
            actual = {p.relative_to(site).as_posix() for p in site.rglob("*")
                      if p.suffix.lower() == ".pdf"}
            expected = set(policy.get("approved_pdf_sha256", {}))
            if actual != expected:
                errors.append("rendered PDF inventory differs from approved registry")
            for name in actual:
                if not reviewed_pdf(site, name, policy):
                    errors.append("unapproved rendered PDF: " + name)
    except (OSError, ValueError):
        errors.append("unreadable PDF registry")
    for p in html:
        if p.is_symlink():
            errors.append(f"symlink: {p.relative_to(site)}")
            continue
        txt = p.read_text(encoding="utf-8")
        visible = unescape(re.sub(r"<[^>]*>", " ", txt))
        if forbidden.search(txt) or any(pattern.search(visible) for pattern in EDITORIAL):
            errors.append(f"internal text found in {p.relative_to(site)}")
    return errors

if __name__ == "__main__":
    errs = validate(Path(sys.argv[1] if len(sys.argv) > 1 else "build/site"))
    for e in errs:
        print("FAIL:", e)
    print("arc-site-output:", "FAIL" if errs else "PASS")
    raise SystemExit(bool(errs))
