# M03 independent primary-source audit: karma, blame and helping (2026-10-28)

**Object:** White, C. J. M., & Willard, A. K. (2026 issue; online 2025-02-04), *How Karma Harms and Helps Generosity Toward Those in Need*, *Personality and Social Psychology Bulletin* 52(6), 1410–1431. DOI [10.1177/01461672251313829](https://doi.org/10.1177/01461672251313829). Accessible publisher HTML: https://journals.sagepub.com/doi/10.1177/01461672251313829 ; official PDF: https://journals.sagepub.com/doi/epdf/10.1177/01461672251313829 ; indexed record https://pubmed.ncbi.nlm.nih.gov/39902769/ .

**Status:** targeted independent extraction of the published paper and Table 2 visual verification. This is **not** protocol-executed PRISMA-ScR retrieval or inclusion adjudication, not a preregistration-vs-paper audit, and not independent participant-data reproduction. No PDF or licensed supplementary file is committed. Source DOI and preregistration URLs refer to *one report family*, not extra publications. Study-specific structured records: `protocols/M03/karma_helping_2026_study_units.csv`.

## Critical evidence: outcomes change with blame attribution, not simply religiosity

- **Study 1:** randomized own-karma framing, others-karma framing or neutral control, with a *hypothetical* $100 allocation task. Sample totals from methods: **India 708, Singapore 746, US 1,785 (N=3,239)**. Author reports positive karma-belief associations with legitimizing inequality and, in some settings, donations. US giving to a struggling stranger increased with own-karma cue `b=6.01, p=.001` and others-karma cue `b=5.15, p=.001`; Singapore cue comparisons did **not** pass p<.05 (`p=.053/.106`); no Indian framing effect claimed in this contrast. Source: publisher Study 1 Results (money division). These are **not** observed cash disbursements or evidence of pure altruism.
- **Study 2:** repeated *hypothetical* $100 allocations before/after karma framing to recipients in need from external vs internal causes and to non-needy control recipients. Narrative sample totals **India 236, Singapore 208, US 413 (N=857)**. Only **222 of 413 US participants** were karma believers included in the preregistered focal priming analysis; entire US sample is not the analysis denominator. External-cause recipient overall cue contrast `b=3.76, 95% CI [1.14, 6.08], p=.001` (publisher Table 4), but India `p=.062`, Singapore `p=.068`, US `p=.052` were **individually non-significant**. Internal-cause recipient overall `b=-0.15, 95% CI[-2.47,2.17], p=.90` (null). In the exploratory multivariable Table 5, `karma cue x external attribution b=1.58, p=.001`; `cue x perceived need b=-1.39, p=.002`. These are distinct modeled associations and not a verified mediation estimate. Source: Study 2 Results, Tables 4 and 5.
- **Study 3:** similar repeated recipient conditions, with some randomly selected participants receiving actual bonus lottery payouts conditional on choices; do **not** characterize all allocations as fully incentivized cash donations. Sample totals **India 533, Singapore 527, US 893 (N=1,953)**, but **only 471 US karma believers** were included in focal US analysis, with 422 US nonbelievers omitted from that analysis. Overall, external-cause needy recipient cue contrasts: others-karma `b=3.30, 95% CI [1.33,5.27], p=.001`; own-karma `b=4.77, 95% CI[2.82,6.72], p<.001`. For internal-cause recipient, others cue `b=-1.92, p=.056` and own cue `b=-0.41, p=.682` are **both non-significant**. Neither karma cue was statistically significant for external-need recipient within India (`p=.205/.206`); Singapore cue contrasts `p=.004/<.001`. Authors note that **self vs other focus is confounded with prospective versus retrospective causal focus**, so these dimensions cannot be identified independently. Source: Study 3 Results, Table 6 and methodological caveat.

## New independent inconsistency C011-A1: Study 2 Singapore sample

**The published article contains two incompatible statements**, visually confirmed in the publisher PDF Table 2:

- **Table 2**, publisher p.1414 / PDF page 5: Study 2 India `236`, **Singapore `413`**, USA `413`.
- **Study 2 Participants prose**, publisher around p.1417: India `236`, **Singapore `208`**, USA `413`.
- Abstract and publisher metadata report *all three studies combined* `N=6,049`. Computing from the narrative figures: `S1=708+746+1785=3239`; `S2=236+208+413=857`; `S3=533+527+893=1953`; `3239+857+1953=6049`.
- Substituting Table 2 Singapore `413` yields `S2=1062` and cross-report `N=6254`, **205 more than the published total**.

**Disposition:** `SOURCE_N_TABLE_TEXT_CONFLICT` flagged, unresolved. Although the narrative `208` reproduces the total reported in the abstract, arithmetic is **not sufficient to independently correct the published table or declare true recruited/analysis N**. Exact eligibility and participant denominators require an authentic de-identified data/analysis-file reconciliation or published author correction. This conflict concerns the source as printed, **not** the previous Laurin 2012 `N=25` vs `t(112)` contradiction.

## Eligibility and construct caution

- This source directly addresses **helping people in hardship, causal attributions and moral deservingness**, so it is highly relevant to M03's victim-help branch. Its outcome family is **giving/help allocation**, not punishing offenders or experimentally imposing suffering on unrelated innocent targets. Do not collapse with Zhou's third-party sanctioning results into a common effect.
- Study 2's external- versus internal-cause recipient vignettes alter recipients' *perceived need, deservingness and responsibility together*. The authors independently measure these perceptions and provide exploratory adjusted models, but recipient-level main effects do **not** identify a unique causal effect of moral blame holding all perceived need constant.
- Chronic belief in karma versus an explicit experimental karma cue are separate predictors; correlational inequality-legitimizing attitudes do not prove a causal decrease in helping.
- The theoretical self-versus-other karma contrast in Study 3 also changes prospective/reward versus retrospective/punishment orientation. Avoid attributing effects uniquely to recipient focus.
- Selected US believers are a subset: the final survey N and the focal analytic N differ. Do not use `N=6,049` as if all respondents contributed equally to every modeled estimate.

## Source files and preregistration gates

Publisher declares the article preregistered and supplies OSF links, not independently audited:
- S1 https://osf.io/kbqr5/?view_only=9c4e05a7456847dfa35c6411630345d1
- S2 https://osf.io/fxqgv/?view_only=06c177a4d0b149a185be00ec4e7314f9
- S3 https://osf.io/xa9zy/?view_only=e63da9b28ba84b68be553db51b7436e1
- Study data/code https://osf.io/rjcsz/?view_only=253772ec166b4ad2a9bc5bc0699ab2e7
- Publisher supplementary file (linked on article): `sj-docx-1-psp-10.1177_01461672251313829.docx`.

**Access status:** preregistration-content histories NOT independently checked; direct archive retrieval may be blocked; publisher DOCX supplemental download was attempted but could not be acquired in this runtime, so no supplemental table was verified. Keep actual OSF timestamps/contents, data-derived counts, deviations and correction notices marked **NOT_VERIFIED** rather than inventing them.

## Falsification-oriented model suggestion (not empirical ARC-PAIN result)

Use a factorial evidence map with independent dimensions **supernatural cue (none / own prospective / other retrospective)**, **victim responsibility (externally imposed hardship / plausibly internal causes)**, **perceived severity of need**, **evaluated deservingness**, **actual versus hypothetical helping** and **religious identification**. Treat the signed karma-cue effect on giving as conditional on recipient portrayal and statistical model. Pre-specify sensitivity when including/excluding US nonbelievers and subgroup country estimates. A central falsifying observation would be reliable increased help to internally responsible targets at matched perceived need (or no cue-by-causality interaction) across accessible independently verified studies.

**Gate:** candidate C011 awaits formal eligibility, source contradiction reconciliation, verified preregistered analyses and independent screening; the original M03 evidence question remains open.
