# T04 — Synthetic sequence qualification

Status: COMPLETED for the finite synthetic T04 perturbation protocol. Final publication-package acceptance remains separate.
Scope: offline synthetic sequence qualification, not full-session controller replay.

## Expected outcomes

| Case | Invariant | Expected outcome / diagnostic | Observed |
| --- | --- | --- | --- |
| identical_duplicate | I01, I05 | Accept; canonical equality | PASS |
| reordered | I02, I07 | Accept; canonical equality | PASS |
| equal_time | I04 | Accept; canonical equality to modified input | PASS |
| identity_conflict | I01 | Integrity conflict for event_id | PASS |
| sequence_conflict | I02 | sequence conflict or gap | PASS |
| internal_gap | I03, I08 | sequence conflict or gap | PASS |
| missing_boundary | I03 | missing session boundary | PASS |
| clock_regression | I04 | monotonic clock regression | PASS |
| version_mismatch | I06 | provenance mismatch: intervention_version | PASS |

Acceptance: 9/9 expected outcomes, including six matching rejection diagnostics and three accepted variants. Baseline qualification is a separate prerequisite. Do not combine these denominators with T03.

## Provenance and execution

- Test: ../tests/test_replay.py, test_sequence_perturbations.
- Test blob: 8872980b6ecfcd8d2bfea2135705639381605778.
- Tested HEAD: `ffa4c654091620615c925d416583331303d54a33`; tested merge revision: `60da7e0924ccfd2dc061a1298f0271f11f632015`.
- lib-events: 786335535e7362626505e3dfe3a498d9ffd629ad.
- lib-adapt: f35f59264a1ebadb63d6b699d3fe86c5e4476225.
- CI [51480222106](https://github.com/MatPomGit/arc-neuro/actions/runs/51480222106): [HEAD job 159090830008](https://github.com/MatPomGit/arc-neuro/actions/runs/51480222106/job/159090830008), [merge job 159090830433](https://github.com/MatPomGit/arc-neuro/actions/runs/51480222106/job/159090830433), both success.
- Environment: GitHub-hosted CI; Python 3.12.3, Ubuntu 24.04 workflow. Both jobs logged their exact ARC revision and the pinned dependency preparation step passed.

The `Discover and run manuscript tests and reference checks` logs show `test_exact_corpus_and_diagnostics`, `test_bounded_session`, `test_reference`, and `test_sequence_perturbations` all `ok`, with `Ran 4 tests` and `OK` in both jobs. The nine rows above are assertions within the single perturbation test, not nine separately logged unittest methods. Source inspection confirms the accepted equal-time row compares the canonical output to the changed input, and that all six rejection cases assert the expected diagnostic text. The baseline equality assertion passed. Thus observed qualification is 9/9, with 3/3 accepted variants and 6/6 rejection diagnostics. No case timings or per-row diagnostic strings were emitted by this test; outcomes are inferred from the successful assertions, not a separately captured trace. Separate CI steps verified conformance and dual-process reference replay. The subsequent exact documentation HEAD and merge job also passed; see the independent check below.

## Limitations

Finite synthetic cases do not estimate population error rates or demonstrate clinical validity, application interoperability, full-session decision replay, or participant readiness. The conflict/gap diagnostic is shared; it does not uniquely classify these two faults. No participant data or recruitment is involved.

## Independent repeat of the qualification (2026-12-24)

[CI 51493234356](https://github.com/MatPomGit/arc-neuro/actions/runs/51493234356), jobs 159133914726 and 159133915222, confirmed expected and actual SHA `064d5fa0635636e13a91c4c0c57d2f9b1bbe6239` (HEAD) and `8c6e092bdb4d42d65c0608e31d5d24f7fb3d612a` (merge). Both logs again show all four S02 methods (including perturbations) passed. The conformance CSV reports every intended verdict and diagnostic, and the separate replay JSON reports nine matching reference decisions; byte comparisons of repeated JSON, CSV and replay outputs passed. The PDF compilation was reported PASS on these two revisions. This is not a visual PDF review or independent implementation. No tests were rerun locally, and the next manuscript revision requires its own CI.
