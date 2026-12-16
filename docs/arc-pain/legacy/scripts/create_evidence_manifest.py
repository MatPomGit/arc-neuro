#!/usr/bin/env python3
"""Record checksum and source revision for a local synthetic evidence snapshot.

No experiment is executed; a checksum is not evidence of psychological validity.
The output is local and gitignored, not a released or registered dataset.
"""
import hashlib
import json
import platform
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[2]
SOURCES = (
    "docs/arc-pain/legacy/simulations/results/m02_recovery.json",
    "docs/arc-pain/legacy/simulations/results/m06_policy_grid.csv",
    "docs/arc-pain/legacy/simulations/arc_pain/choice_models.py",
    "docs/arc-pain/legacy/simulations/arc_pain/agent_model.py",
    "manuscripts/MSC-PAIN-P02/protocol.yaml",
    "manuscripts/MSC-PAIN-P06/protocol.yaml",
)


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def generate(root=REPO, paths=SOURCES):
    files = []
    base = root.resolve()
    for relative in paths:
        candidate = (base / relative).resolve()
        if not candidate.is_relative_to(base) or not candidate.is_file():
            raise ValueError(f"Invalid source file: {relative}")
        files.append({"path": relative, "bytes": candidate.stat().st_size,
                      "sha256": file_hash(candidate)})
    try:
        revision = subprocess.run(
            ["git", "-C", str(base), "rev-parse", "HEAD"],
            capture_output=True, text=True, check=True, timeout=8
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired):
        revision = None
    return {
        "schema_version": 1,
        "project": "ARC-PAIN",
        "classification": "synthetic_software_control",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "source_git_revision": revision,
        "python_version": platform.python_version(),
        "experimental_or_human_validation": False,
        "external_preregistration": False,
        "generated_run_performed_by_this_script": False,
        "files": files,
    }


def main():
    manifest = generate()
    target = ROOT / "simulations/results/_local/evidence_manifest.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        raise SystemExit("Existing manifest preserved: inspect and move it before regenerating")
    target.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf8")
    print("Local manifest:", target.relative_to(ROOT))
    print("This records file integrity, not scientific validation.")


if __name__ == "__main__":
    main()
