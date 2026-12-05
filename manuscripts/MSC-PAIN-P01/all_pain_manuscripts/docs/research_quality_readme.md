# Research quality artifact map

The governance design reuses mature conventions from the companion ARC-HRI-SAFETY research repository but adapts them to nonexperimental conceptual psychology, computational psychology, evidence mapping and conditional meta-analysis.

| Function | ARC-PAIN artifact | Current maturity |
| --- | --- | --- |
| Central status | PROJECT_STATE.yaml | Active, six manuscripts not submission-ready |
| Claims to evidence | research/claim_ledger.yaml | Hypotheses and preliminary synthetic control claims only |
| Source metadata and claim support | research/citation_verification.csv, research/CITATION_AUDIT.md | 39 bibliography entries indexed, 0 externally verified |
| Evidence registry | research/evidence_registry.yaml | Candidate illustrative outputs, no verified hashes |
| Paper-specific methods | protocols/M01–M06/protocol.yaml | Drafts, none externally preregistered |
| Agent model protocol | protocols/M06/ODD.md | Preliminary ODD, not validated |
| Screening/extraction | protocols/M03, M04, M05 | Header-only schemas, no executed review |
| Risk/quality control | research/risk_register.yaml, research/quality_manifest.yaml | Risks open; statuses not gamified |
| Decision integrity | research/decisions, research/deviations | Initialized, first prospective planning decision |
| Research ethics | docs/data_management_plan.md | No primary human research |
| Reproducibility | docs/reproducibility.md, scripts/audit_research.py | Software-oriented checks and documentation |
| Deterministic numerical integrity | scripts/verify_synthetic_baselines.py | Exact comparison of toy M02/M06 outputs against generators |
| Local SHA-256 manifest | scripts/create_evidence_manifest.py | Evidence file fingerprint generator, not a publication archive |
| Result provenance pipeline | docs/result_artifact_pipeline.md | Workflow specification |
| Publication | manuscripts/publication_matrix.yaml, docs/publication_release_checklist.md | Journal targets, unresolved readiness gates |

The high-level workflow is in docs/research_workflow.md. Documentation is not itself a substitute for running the actual literature search, extraction, analysis, or independent validation.
