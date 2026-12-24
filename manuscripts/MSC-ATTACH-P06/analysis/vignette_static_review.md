## T02 static audit (2026-12-24)
Reviewed SHA `b958b9508fc583f68acfb3e95353e0145ad25314` against main.tex and ROADMAP.md.

- Logistic noise and ordered thresholds implement the cumulative logistic model; opposite signs in the one-factor scenario are equivalent to negative autonomy loadings. The two-factor Gaussian construction gives unit marginal variances and the specified residual correlations analytically.
- Full 2x2x2 design and person-level split agree with the baseline protocol. Shared thresholds and zero interactions are baseline choices, not qualified parameters. Two-factor support/freedom contrasts are both 0.4; one-factor scenario is a distinct null design.
- Existing tests cover structure and reproducibility but do not test the generative mechanism: scenario-specific latent covariance, loading signs or manipulation coefficients. Add deterministic parameter-level tests using explicit latent-state transformation; do not infer latent correlation directly from ordinal observed scores. Check scenario-independent split and category boundary behavior. A positive-loading one-factor sensitivity scenario remains future work, not a defect in the requested baseline.
- DIF, missingness, local dependence and marginal scoring remain pending qualification work. No runtime tests executed in this audit; no PASS claim. T02 NOT_VERIFIED. CA and permissions unchanged.
