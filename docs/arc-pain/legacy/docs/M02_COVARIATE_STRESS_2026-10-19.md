# M02: utility scale and covariate-error sensitivity

Date: 2026-10-19. Addresses issue #17. Exploratory synthetic analysis only.
Base source: `cbcdcc79b09b5200a249d966876311bf109ef68f`, after PR #15.
Analysis source commit: `9732b2edd99011a53fc4e4b126cde6a3c25b6702` (generator, tests and plotter).

## Analytic nonidentifiability

Let `p = sigmoid(beta * s * U(x; w))`, with free positive utility scale `s`
and inverse temperature `beta`. For any positive `c`, replacing `(s, beta)`
with `(c*s, beta/c)` preserves every choice probability and hence every
likelihood, for any sample size or design. For example `(1, 1.25)` and
`(2.5, 0.5)` are observationally equivalent. Only their product is identifiable
without a normalization. The counterexample holds for all five fitted families
and all 32 contexts and is checked numerically by the regression suite.

The simulation below fixes the base coefficients as the earlier code does.
Its temperature estimates are conditional on that normalization. Successful
family recovery cannot identify two freely varying scale parameters.

## Executed design

The new `simulations/m02_covariate_stress.py` reuses the prior finite candidate
grid unchanged: five families, weights 0–3 in steps of 0.5, and six inverse
temperatures. Truth remains weight 1.5 and temperature 1.25.

- 32 registered seeds, `2026101901` through `2026101932`.
- Six generators, including the out-of-family equal probability mixture.
- Three repeat counts per context: 4, 16 and 64; these are stress-test settings,
  not participant sample-size recommendations.
- Gaussian additive context-level error SD 0, 0.4 or 0.8 on uncertainty and
  loss, with stipulated error correlation 0.8. Other cues are error-free.
  Errors remain fixed across repeats, are not clipped and can exceed the
  original binary cue range. This represents standardized noisy covariates,
  not a validated questionnaire measurement process.
- Independently seeded 24/8 training/test context split. Training and test
  responses use separate streams. Common random numbers pair noise conditions;
  larger repeat counts retain the shorter per-context response prefixes.
- 1728 fits, 54 summary groups and 385 nonempty calibration bins. Every fit,
  including failures and ties, is retained in the CSV ledger.

Selection uses training loss only. Test outputs include log loss, null-model
log loss, Brier score, true-probability RMSE and ten-bin reliability summaries.
Wilson intervals describe recovery frequency across independent seeds.
Parameter errors fit the known generator family and are explicitly oracle
errors, not post-selection confidence intervals.

## Findings and limits

At 64 repeats/context, uncertainty and backlash families were uniquely
recovered in all 32 seeds at every tested SD, but their mean held-out
probability RMSE increased:

| Generator | SD 0 | SD 0.4 | SD 0.8 |
| --- | ---: | ---: | ---: |
| Uncertainty | 0.002002 | 0.126484 | 0.179107 |
| Backlash | 0.001125 | 0.135177 | 0.190299 |

At 4 repeats/context and SD 0.8, recovery was 28/32 for uncertainty and 29/32
for backlash. The null family never achieved unique recovery: nested
zero-weight rivals prevent unique identification under the retained tie rule.
The mixture has no correct single-family label, so its recovery metric is
null, not zero or a successful nearest-family selection. Its SD-zero mean
probability RMSE at 64 repeats was 0.119505, demonstrating model misspecification.

The unaffected desert/effort controls do not establish robustness to errors
in their own cues. Results concern one factorial design, selected nuisance
settings and a finite grid. They do not prove continuous-parameter
identifiability, human construct validity, generalization to participants,
parameter-interval coverage or a novel publishable contribution.

![Synthetic prediction error and recovery](../simulations/results/m02_stress/error_recovery.svg)

![Synthetic reliability diagram](../simulations/results/m02_stress/calibration.svg)

Reliability curves pool test contexts across seeds within each condition.
They are descriptive and have no independent-observation confidence bands.
The exact bin counts and latent probabilities are retained in calibration.csv.

## Reproduction

From `simulations/`:

```bash
python -m unittest discover -s tests -v
python m02_covariate_stress.py
python plot_m02_covariate_stress.py
```

The analysis uses the Python standard library. Plotting additionally requires
matplotlib; the executed environment used 3.10.8. The full analysis was rerun
to a separate output directory; summary, ledger and calibration CSV matched
byte-for-byte. New regression tests cover scale equivalence, error correlation,
determinism/completeness, mixture handling, ties and invalid configurations.
Full `make check` also passed: 7 governance/provenance tests and 26 simulation
tests, baseline comparison, manuscript structure and Python compilation.
Output/source hashes are in `simulations/results/m02_stress/manifest.json`;
the summary also hashes both analysis source files. GitHub Actions was not run.

The analysis does not change the draft protocol, manuscript text or frozen
methods. Novelty/full-text review, a prospective simulation freeze and any
broader sensitivity/coverage programme remain separate open M02 tasks.
