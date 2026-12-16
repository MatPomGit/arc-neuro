# Reproducibility and provenance

Status: reproducibility policy plus executable exploratory code; **no independently reproduced confirmatory study**.

## Computational runs (M02 and M06)
- Use Python 3.10+ and the standard library. From the ARC repository root, enter `docs/arc-pain/legacy/simulations/` and run `python -m unittest discover -s tests -v`. See the [runbook](runbook.md) and [simulation README](../simulations/README.md). Run `python run_benchmarks.py` only in an isolated checkout of the pinned revision from `docs/arc-pain/legacy/simulations/`; it replaces baseline output files. The deterministic verifier below does not overwrite the baselines.
- Source-of-truth files: [choice models](../simulations/arc_pain/choice_models.py) and [agent model](../simulations/arc_pain/agent_model.py).
- Toy outputs are reported in [the historical prototype report](SYNTHETIC_PROTOTYPE_REPORT_2026-10-08.md). Their presence in source control does **not** establish a clean-room reproducibility check.
- For every reportable run retain: model revision, source commit, exact command, seed list, parameter config and SHA-256 checksums. Run multiple independent seeds for variability and preserve unsuccessful valid parameter regimes.
- Regenerate reported figures/tables from scripts, not hand transcription. Model-family recovery is a software-identifiability control, not evidence about actual human motivation.

## Theory and review work
- Link each factual sentence or numerical claim to a checked bibliographic source, DOI and (when appropriate) page/table number. Work through [the separate 39-entry verification queue](../research/CITATION_AUDIT.md); DOI strings copied from BibLaTeX are not independently verified.
- The historical targeted literature map is not a completed systematic search; record future database-specific exact queries, export counts and frozen exclusion rules.
- For M03, preserve PRISMA-ScR search selection and charting provenance; for M04, effect extraction and covariance assumptions; for M05, precise task, neural contrast, outcome and alternative interpretation.
- Distinguish scope changes from deviations to a previously frozen protocol; record both.

## Verification levels
1. STATIC: files parse, required metadata exists, citations are defined.
2. SOFTWARE: tests pass for programmed behavior (synthetic-only).
3. REPRODUCED: an independent regeneration on pinned versions matches numerical artifacts within predefined tolerances.
4. EXTERNALLY VALIDATED: appropriate independent human/real-world data support the claimed inference.
No current software-only result is promoted to level 3 or 4.

## Deterministic controls and checksum snapshots

- `python docs/arc-pain/legacy/scripts/verify_synthetic_baselines.py` recomputes M02/M06 toy JSON/CSV controls in memory and refuses numerical drift. This is a software-level consistency check, not external human validity.
- `python docs/arc-pain/legacy/scripts/create_evidence_manifest.py` creates a local non-overwriting checksum manifest under the gitignored `docs/arc-pain/legacy/simulations/results/_local/` directory.
- [Result artifact pipeline](result_artifact_pipeline.md) specifies source-to-claim lineage and publication evidence gates.

## Publication snapshot
Before submission, freeze a release branch/tag, record verified commit SHA, exact run commands and software versions, checksums, independent reproduction log and article-specific eligibility. The same input, method and finding must be traceable from manuscript to evidence registry. Never rename a protocol retroactively as preregistered.

See the [quality manifest](../research/quality_manifest.yaml) and [publication checklist](publication_release_checklist.md).
