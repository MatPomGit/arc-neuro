# M02 future anxiety TODO (reviewed 2026-10-19)
Status: executable synthetic prototype, deterministic identifiability stress audit and repository-integrated multiseed recovery; no human validation, no protocol freeze.

- [x] P0 subtask: audit exact feature-matrix rank and two observational-equivalence cases under restricted synthetic designs (2026-10-10). See [analysis and assumptions](../MSC-PAIN-P01/all_pain_manuscripts/docs/M02_AUDIT_NOTE_2026-10-10.md) and [reproducible code](../MSC-PAIN-P01/all_pain_manuscripts/simulations/m02_identifiability_audit.py). This is not the complete P0 gate.
- [ ] P0: freeze competing models and unknown temperature/noise assumptions. Acceptance criterion: versioned simulation contract; explicitly include utility-scale confounding.
- [x] Bounded exploratory multi-seed recovery and stress audit: varied temperature on a finite grid, mixture misspecification, correlated cue error, oracle parameter errors, held-out prediction, probability calibration and failed/tied recoveries; see the 2026-10-19 report below.
- [ ] P1: justify utility normalization and assess remaining uncertainty-interval coverage, broader nuisance/design sensitivity and continuous-parameter identification where necessary. Reuse the archived ledgers; no duplicate bounded experiment.
- [x] Exploratory optimized-rival expected-KL profiling (2026-10-11), correlated cues and out-of-family mixture (2026-10-19).
- [ ] P1: assess whether existing bounded analyses suffice for a defensible, prospectively specified contribution; extend only unresolved conditions.
- [ ] P2: position novelty against established choice models and complete Results. Acceptance criterion: independently supported contribution and verified bibliography.

## Historical online experiment option (transferred 2026-12-05)

[Original option](ONLINE_CHOICE_STUDY_OPTION.md) informs [P07](../MSC-PAIN-P07/study.md). The P07 roadmap owns its human-choice study; P02 has no recruitment task. Contrasts outside P07 remain deferred.

## 2026-10-13 repository integration
- [x] Record reported local multiseed audit in [M02 multiseed report](../MSC-PAIN-P01/all_pain_manuscripts/docs/M02_MULTISEED_RECOVERY_2026-10-12.md).
- [x] Recover and commit the original Python source, tests, summary and ledger. Local scratch rerun on 2026-10-13: 7/7 tests passed; regenerated JSON and CSV were byte-identical to the recovered artifacts.
- [x] Retrieve the committed source and tests from PR head `ae16ecfc0ba45ce75310b7ea01a0b2a12644b49a`; rerun 7/7 tests and verify both hashes plus 2,304 ledger rows, 36 summary groups and 64 seeds (2026-10-15).
- [x] Independently rerun from trusted `main` commit `fb636b7bee85585cab11beb315ae9bd29b9c8c28`: 7/7 tests passed; regenerated summary and ledger matched their recorded SHA-256 values (2026-10-16).
- [x] Consolidated repository manuscript tests and isolated LaTeX compilation passed in [CI PR #117](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828); this is not a full independent replay of the archived exploratory runs.
- [x] Execute bounded utility-scale nonidentification and correlated covariate-error audit: 1728 fits, 32 seeds, 3 repeat counts, 3 error levels, held-out log loss/Brier/calibration and negative recoveries. [Report](../MSC-PAIN-P01/all_pain_manuscripts/docs/M02_COVARIATE_STRESS_2026-10-19.md). This closes the bounded #17 analysis, not the complete M02 readiness programme.

Current acceptance: [ROADMAP](ROADMAP.md). Preserve the historical fixed-scale, finite-grid results and the analytic nonidentifiability finding; a release replay is verification, not new scientific evidence.
