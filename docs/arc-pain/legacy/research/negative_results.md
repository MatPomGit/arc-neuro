# Negative results and failed-recovery register

**Current state:** No verified null/negative empirical result registered. An apparent software test failure is not automatically a scientific null result. Never silently delete valid failures, uninformative parameter regions, nonconvergent analyses, or adverse outcomes.

When such an outcome exists, append:

- Date and record ID: [not yet assigned].
- Manuscript owner and prediction / falsification contrast.
- Predeclared vs exploratory analysis label.
- Evidence ID, exact immutable source/run, seed, code commit and artifact checksum.
- Quality controls and whether a failed run was a software defect.
- Effect estimate, uncertainty and missing data if meaningful.
- Interpretation limitations (null is not equivalence absent appropriate design).
- Consequence: revise model, retain negative result, stop the hypothesis, or investigate.

Current synthetic toy examples are control demonstrations, not evidence of a failed social-science hypothesis.


## SYN-M02-20261019-STRESS, 2026-10-19

Owner: M02; exploratory, not preregistered. Source `9732b2edd99011a53fc4e4b126cde6a3c25b6702`; artifacts and hashes:
`simulations/results/m02_stress/manifest.json`; full analysis:
`docs/M02_COVARIATE_STRESS_2026-10-19.md`.

- Free positive utility scale and inverse temperature cannot be separately
  identified: preserving their product preserves all probabilities.
- At SD 0.8 with four repeats/context, unique recovery failed for 4/32
  uncertainty and 3/32 backlash seeds. No failed fits were deleted.
- At 64 repeats/context, both families had 32/32 unique recoveries but mean
  probability RMSE rose to 0.179107 and 0.190299 respectively at SD 0.8.
- Null generators never have unique family identification because zero-weight
  rival families are nested; the tie rule retains this failure.
- The out-of-family mixture has no correct single-family label; recovery is
  undefined. SD-zero mean probability RMSE was 0.119505 at 64 repeats.

These are properties of the stipulated software/model experiment. They do not
reject a human psychological hypothesis or establish power, equivalence,
construct validity or interval coverage. Retain normalization and measurement-
error limits in any future interpretation; do not promote family classification
alone to model validation. The old synthetic baseline checks remain unchanged.
