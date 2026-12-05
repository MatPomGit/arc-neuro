# M02 future anxiety TODO (reviewed 2026-10-19)
Status: executable synthetic prototype, deterministic identifiability stress audit and repository-integrated multiseed recovery; no human validation, no protocol freeze.

- [x] P0 subtask: audit exact feature-matrix rank and two observational-equivalence cases under restricted synthetic designs (2026-10-10). See [analysis and assumptions](../../docs/M02_AUDIT_NOTE_2026-10-10.md) and [reproducible code](../../simulations/m02_identifiability_audit.py). This is not the complete P0 gate.
- [ ] P0: freeze competing models and unknown temperature/noise assumptions. Acceptance criterion: versioned simulation contract; explicitly include utility-scale confounding.
- [ ] P1: run multi-seed recovery with free inverse temperature, generator misspecification, parameter error and uncertainty calibration. Acceptance criterion: reproducible ledgers including failure cases, confidence/coverage, held-out prediction and sensitivity to the scenario split.
- [ ] P1: evaluate optimized-rival expected log loss, not only equal-parameter KL; examine correlated cues and out-of-family mixture generators.
- [ ] P2: position novelty against established choice models and complete Results. Acceptance criterion: independently supported contribution and verified bibliography.

## Conditional online experiment extension (proposal, 2026-10-09)

[Human choice-vignette option](ONLINE_CHOICE_STUDY_OPTION.md). **Not authorized under current nonempirical programme** and not a substitute for synthetic model-identifiability work.
- [ ] **P2** Author-level GO/NO-GO for an independent ethics-reviewed human protocol; only then prepare balanced stimuli, power and participant-facing materials.

## 2026-10-13 repository integration
- [x] Record reported local multiseed audit in `docs/M02_MULTISEED_RECOVERY_2026-10-12.md`.
- [x] Recover and commit the original Python source, tests, summary and ledger. Local scratch rerun on 2026-10-13: 7/7 tests passed; regenerated JSON and CSV were byte-identical to the recovered artifacts.
- [x] Retrieve the committed source and tests from PR head `ae16ecfc0ba45ce75310b7ea01a0b2a12644b49a`; rerun 7/7 tests and verify both hashes plus 2,304 ledger rows, 36 summary groups and 64 seeds (2026-10-15).
- [x] Independently rerun from trusted `main` commit `fb636b7bee85585cab11beb315ae9bd29b9c8c28`: 7/7 tests passed; regenerated summary and ledger matched their recorded SHA-256 values (2026-10-16).
- [ ] Run repository-wide checks or manual main-only CI only when required for release review; no workflow was dispatched in this verification.
- [x] Execute bounded utility-scale nonidentification and correlated covariate-error audit: 1728 fits, 32 seeds, 3 repeat counts, 3 error levels, held-out log loss/Brier/calibration and negative recoveries. [Report](../../docs/M02_COVARIATE_STRESS_2026-10-19.md). This closes the bounded #17 analysis, not the complete M02 readiness programme.
