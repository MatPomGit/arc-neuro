# M02: finite-grid profiled rival audit, 2026-10-11

**Evidence classification:** exploratory deterministic synthetic model probabilities. No human participants, sampled outcomes, empirical calibration, preregistration, or confirmatory analysis.

The implementation `simulations/m02_profiled_rival_audit.py` was committed to the existing research branch on 2026-10-11. It profiles expected Bernoulli log-loss (KL divergence, nats per binary choice) over a stipulated rival nuisance grid: weights {0, 0.5, ..., 3.0} and inverse temperatures {0.5, 0.75, 1.0, 1.25, 1.5, 2.0}. True generator parameters are weight 1.5 and inverse temperature 1.25. This is **not** continuous optimization.

| Design | Contexts | Uncertainty vs best backlash (KL) | Desert vs best null (KL) | Equal-probability mixture vs nearest single-family model (KL) |
| --- | ---: | ---: | ---: | ---: |
| Fully crossed | 32 | 0.102658592444 | not tabulated (see executable output) | 0.027984821600 |
| Uncertainty = anticipated loss | 16 | 0 | not tabulated (see executable output) | 0 |
| No deservingness cue | 16 | 0.102658592444 | 0 | 0.027984821600 |

**Caution:** These minima are upper bounds on the corresponding continuous-parameter infima. A positive grid gap does not prove structural identifiability, statistical power, reliable finite-sample recovery, or validity of the proposed psychological constructs. A zero gap in the confounded designs demonstrates observational equivalence for the stipulated models. The equal-probability mixture is a synthetic misspecification stress test, not a claim about people.

## Reproducibility

From `simulations/`, run `python m02_profiled_rival_audit.py` and `python -m unittest discover -s tests -v`. The added test file was checked locally against the exact formulae with representative design assertions. Repository CI has not yet been verified for this new file.

## Next scientific step

Prospectively specify a finite-sample Monte Carlo design with independent seeds, scenario-disjoint holdout, joint parameter recovery, alternative generator mixtures and measurement noise. Report model confusion, parameter error, predictive log loss and interval coverage with failed cases retained. Do not convert the present exploratory calculations into confirmatory evidence.
