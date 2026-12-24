# T04 — Synthetic sequence qualification

Status: IN_PROGRESS. Observed outcomes: NOT_VERIFIED (CI in progress at preparation).
Scope: offline synthetic sequence qualification, not full-session controller replay.

## Expected outcomes

| Case | Invariant | Expected outcome / diagnostic | Observed |
| --- | --- | --- | --- |
| identical_duplicate | I01, I05 | Accept; canonical equality | NOT_VERIFIED |
| reordered | I02, I07 | Accept; canonical equality | NOT_VERIFIED |
| equal_time | I04 | Accept; canonical equality to modified input | NOT_VERIFIED |
| identity_conflict | I01 | Integrity conflict for event_id | NOT_VERIFIED |
| sequence_conflict | I02 | sequence conflict or gap | NOT_VERIFIED |
| internal_gap | I03, I08 | sequence conflict or gap | NOT_VERIFIED |
| missing_boundary | I03 | missing session boundary | NOT_VERIFIED |
| clock_regression | I04 | monotonic clock regression | NOT_VERIFIED |
| version_mismatch | I06 | provenance mismatch: intervention_version | NOT_VERIFIED |

Acceptance: 9/9 expected outcomes, including six matching rejection diagnostics and three accepted variants. Baseline qualification is a separate prerequisite. Do not combine these denominators with T03.

## Provenance and execution

- Test: ../tests/test_replay.py, test_sequence_perturbations.
- Test blob: 8872980b6ecfcd8d2bfea2135705639381605778.
- Tested candidate revision: 92f7d8a83bbba8d4d26f54663cddbc57a90c02e1 (execution pending verification).
- lib-events: 786335535e7362626505e3dfe3a498d9ffd629ad.
- lib-adapt: f35f59264a1ebadb63d6b699d3fe86c5e4476225.
- CI: https://github.com/MatPomGit/arc-neuro/actions/runs/51480104001 (in progress when recorded).
- Environment: workflow declares Ubuntu 24.04; actual Python version and job evidence pending.

Record actual job IDs, exact checkout revisions, Python version, test output and verdict before closing T04. Verify unchanged relevant blobs if transferring evidence to a documentation-only revision. Final integration requires CI for the final HEAD and merge revision.

## Limitations

Finite synthetic cases do not estimate population error rates or demonstrate clinical validity, application interoperability, full-session decision replay, or participant readiness. The conflict/gap diagnostic is shared; it does not uniquely classify these two faults. No participant data or recruitment is involved.
