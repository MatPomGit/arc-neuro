# M03: independent numerical and provenance audit (2026-10-28)

**Status:** full-text consistency audit, not a systematic review, formal selection, correction notice, data reanalysis or evidence of causal mediation. Applies to the two user-supplied publisher PDFs, which are **not redistributed** in this repository.

## Exact input provenance (locally computed SHA-256)

| Source PDF basename | SHA-256 |
| --- | --- |
| `rspb.2010.2125.pdf` | `fa00180f5053f63f5b3ab2be5c265421dbc9ff1c516e89d994743dbbd238b4fe` |
| `rspb20120615.pdf` | `3e2f51e237777df9189e2e56bfeefc898a6f09634e162c1f638eb0b72d626a3c` |

These hashes identify only the supplied versions. They are not evidence that the published findings replicate.

## Audit finding A1 — Laurin et al. (2012), Study 4a: incompatible reported degrees of freedom

- **Source:** DOI `10.1098/rspb.2012.0615`; supplied PDF p.6 / journal p.3277, section 6(a)(i) Participants reports **25 people in Study 4a**, 76 in Study 4b.
- **Same page:** Study 4a Results (three-predictor regression of God belief) reports `beta=0.50; t(112)=5.45; p<.001` for divine responsibility, `beta=0.19; t(112)=2.26; p=.03` for punishment appropriateness, and `beta=-0.07; t(112)<1; p=.42` for free will.
- **Arithmetic check:** an ordinary least-squares regression with intercept and three predictors applied to **N=25** complete cases would have at most `25-3-1=21` residual degrees of freedom. Reported `df=112` would imply **N=116** under precisely that model specification, before considering missingness or other covariates.
- **Independent cross-check:** the identical conflicting `25` and `t(112)` appear in another author-hosted copy, at https://scholar.harvard.edu/files/henrich/files/laurin_shariff_henrich_kay_2012.pdf . This is not an extraction or OCR artifact.
- **Disposition:** `SOURCE_N_DF_CONFLICT` (unresolved). Neither silently reinterpret the sample size as 116 nor alter the reported statistics. Exclude Study 4a from numerical aggregation and sample-size-weighted synthesis until original data, supplement, published correction or author clarification resolves the discrepancy. Qualitative descriptions must carry a warning.
- **Additional caveat:** Study 4a measured correlates of proposed mechanisms and did **not** collect a directly observed punishment outcome.

## Audit finding A2 — Laurin et al. Study 4a/4b: measurement reliability

- **Source:** same PDF p.9 / journal p.3280, Appendix.
- Attribution of punitive responsibility to God: Cronbach's alpha **0.58** in both 4a and 4b; punishment appropriateness **0.85 / 0.92**; free-will endorsement **0.66 / 0.72**, respectively.
- Alpha 0.58 raises an internal-consistency concern for inference involving the delegation construct; it is not a psychometric demonstration of a valid one-factor mediator. The authors state that they also analyzed individual items and refer to supplemental results, which remain pending independent review. Do not claim a proven causal mediator from these observational item/scale relationships.

## Audit finding A3 — McKay et al. (2011): denominator and effect hierarchy

- **Source:** DOI `10.1098/rspb.2010.2125`; supplied PDF p.2 / journal p.1859 describes **304 recruited participants**, randomly assigned A/B roles; punishment decisions are made **only by the disadvantaged party B**. The total reported N is not automatically the number contributing a punishment dependent variable. Effective role-specific N is not established by this extraction.
- **Source:** PDF p.3 / journal p.1860 reports no main religious-prime effect; Table 2 on PDF p.4 gives `p=.952` for the religious-prime main contrast on unfair punishment, versus an interaction with previous donations `p=.001` (unstandardized table; paper narrative `p=.0013`, normalized interaction coefficient 0.84).
- **Disposition:** `PUNISHER_ANALYSIS_N_NOT_STATED`. Keep N=304 explicitly as **overall participants**, not assumed per-arm/per-outcome independent observations. Do not promote post-hoc subgroup moderation to average causal treatment effect; no direct innocent-target or victim-helping observations.

## Cross-report inference controls

1. McKay: directly affected **second-party** punishment under subliminal prime; Laurin: **third-party** hypothetical/financially consequential punishment and **state-punishment attitudes**. They are distinct outcome families.
2. Laurin: belief salience altered by **questionnaire order**, not random assignment to different levels of religious belief. Within-condition belief coefficients do not isolate causality of belief itself.
3. The two reports cannot estimate a single common causal effect; no pooled `N`, Cohen's `d`, or pooled p-value is warranted.
4. The five constituent studies within Laurin share one report and related hypotheses. Track study IDs and report DOI separately rather than counting as five independent publications.
5. Both articles predate contemporary concerns around social-priming replication. This does not invalidate them automatically but independent replication and retraction/correction review remain important.

## Next checks (still blocked)

- Retrieve authentic supplemental files and check actual 4a sample, item-level analyses, trial counts and any later published correction; if unresolved, retain the audit flag.
- Record formal inclusion/exclusion adjudication in the screening ledger only after executing protocol-governed database search and source reconciliation.
- Audit and run the M03 validators locally. An automated CSV/schema PASS is **not** scientific verification or permission to merge.
