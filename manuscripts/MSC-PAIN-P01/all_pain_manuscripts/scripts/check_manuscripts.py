#!/usr/bin/env python3
"""Portable manuscript source structural check; does not compile LaTeX."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "manuscripts"
PAPERS = ("01_core_model", "02_future_anxiety", "03_morality_religiosity",
          "04_defensive_beliefs", "05_neurocognitive", "06_dyadic_dynamics")
SECTIONS = ("01_introduction", "02_background", "03_model",
            "04_hypotheses", "05_research_design", "06_discussion")


def missing_files(root=ROOT):
    required = [root / "references.bib"]
    for paper in PAPERS:
        folder = root / paper
        required.append(folder / "main.tex")
        required.extend(folder / "sections" / f"{section}.tex" for section in SECTIONS)
    return [p.relative_to(root).as_posix() for p in required if not p.is_file()]


if __name__ == "__main__":
    missing = missing_files()
    for path in missing:
        print(f"MISSING manuscript source: {path}")
    if missing:
        raise SystemExit(1)
    print(f"PASS: manuscript structure ({len(PAPERS)} papers, {len(SECTIONS)} sections each, references.bib).")
    print("NOT VERIFIED: LaTeX compilation, bibliography validity, publication readiness.")
