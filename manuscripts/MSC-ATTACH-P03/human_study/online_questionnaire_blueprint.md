# M03: historical online questionnaire implementation blueprint

**SUPERSEDED 2027-01-01.** The owner selected existing instruments. Retain the former blueprint as historical evidence only. Do not implement its experimental item bank or recruitment plan. A revised blueprint must follow the qualified battery in [the current measurement plan](measurement_plan.md) and obtain separate ethics and deployment approval.

**Version 0.1.1, 2026-12-04. PROPOSAL, NOT APPROVED/DEPLOYED.** Extends `measurement_plan.md` without modifying its construct definitions or replacing the ethics application. M03 measures **relational-control propensity**; this is neither attachment anxiety/avoidance nor a computational P/PI/PID gain.

## Sampling and phase separation
Target: adults 18+, Polish-language competence, currently in a romantic relationship; final relationship-duration rule must be set before recruitment. Recruit **individuals**, not required couples. Independent expert/content review, cognitive interviews, EFA development, **new-sample** CFA confirmation and an optional retest are **distinct phases**. Do not reuse EFA cases for independent CFA. Sample sizes follow precision/Monte Carlo on plausible ordinal distributions, not arbitrary counts.

## Candidate web form
| Order | Module | Variables / examples | Purpose |
| --- | --- | --- | --- |
| 0 | Information, consent, age and current-relationship eligibility | consent_version, 18+, relationship status, explicit opt-out | Ethics/governance |
| 1 | Context and exposure | Relationship duration band, cohabitation (if justified); item-specific opportunity recorded in module 2 | Context is not a substitute for item-specific opportunity |
| 2 | Candidate relational action items | For each candidate item, first record opportunity in the previous four weeks in the current relationship; ask frequency of **attempts**, not success, only after a positive opportunity response. Wording and item IDs follow `measurement_plan.md` | Separate no opportunity, missing opportunity and no action; screen overlap with coercive control and communication |
| 3 | Proposed construct facets | Negotiating contact, autonomy/time, disagreement, initiation; ask whether partner consent was present only where scientifically necessary | Factor/item discovery, not predetermined additive sum |
| 4 | Established comparator batteries | Relationship Power Inventory (RPI), particularly its process dimension, as a mandatory candidate comparator; authorized Polish ECR-R and selected adjacent measures | Compare authorized full instruments before scientific GO; verify Polish versions, permissions, scoring and burden before inclusion |
| 5 | Independent brief criterion | Neutral hypothetical vignette: short nonidentifying free response coded independently using the rubric in the measurement plan; no forced-choice substitute | Hypothetical intended behavior only; blinded coding rubric |
| 6 | Burden/quality and closing | Meaning clarity, response effort, sensitive-item skip, optional separate retest invitation | Feasibility, missingness, respect for privacy |

The candidate anchors and response process are defined in [measurement_plan.md](measurement_plan.md#opportunity-and-response-process). Opportunity categories are 0 none, 1 once, 2 several, 3 many; uncertainty, non-applicability, refusal and unanswered opportunity remain distinct. Frequency 0 never to 4 very often is conditional on positive opportunity. These categories are provisional and must undergo cognitive review; do not divide the ordinal responses to estimate an action rate. The item’s action, intention, consent and outcome must not be conflated.

## Dataset and analysis
`participant_id`, `phase`, `instrument_version`, `item_version`, `item_id`, `opportunity`, `opportunity_missing_reason`, `response`, `response_missing_reason`, `consent_version`, `duration_seconds`, `vignette_id`, `retest_wave`, `randomization_version`; personally identifying invite/contact data stored elsewhere. Store one record per planned item and participant/phase/wave, including skipped items, subject to consent and retention rules. Version item wording and missing codes; never commit identifiable relationship narratives.

Draft export contract: `opportunity` is an integer 0–3 or null; when null, `opportunity_missing_reason` is one of `uncertain`, `not_applicable`, `declined`, `unanswered`. Otherwise that reason is null. `response` is an integer 0–4 only for opportunity 1–3; otherwise it is null, with `response_missing_reason` distinguishing `no_opportunity`, `opportunity_unknown` (the specific reason remains in the opportunity field), and for positive opportunity `declined`, `unanswered`, `not_applicable` or `uncertain`. For an observed response the reason is null. Never coerce null to zero; only a positive opportunity with observed frequency zero represents no reported action. Reject out-of-range values and inconsistent state combinations.

### Synthetic acceptance cases before deployment

| Opportunity | Frequency | Expected export |
| --- | --- | --- |
| 0 | not displayed | 0, null; null, no_opportunity |
| 1 | 0 | 1, null; 0, null |
| 2 | 4 | 2, null; 4, null (flag anchor consistency for cognitive review, not an automatic exclusion) |
| 3 | declined | 3, null; null, declined |
| uncertain / not_applicable / declined / unanswered | not displayed | null, respective reason; null, opportunity_unknown |
| 0 or unknown | 1–4 | reject inconsistent payload |
| 4 or fractional opportunity; frequency outside 0–4 or fractional | any | reject invalid payload |

Columns in the expected export are opportunity, opportunity missing reason; response, response missing reason. Verify each missing-reason variant and independent item IDs, as well as export/skip logic, with synthetic fixtures before deployment. No application implementation or executed application tests are claimed. Analysis must retain opportunity distributions separately from conditional frequency; no structural missing values are imputed as low propensity.

EFA: polychoric/ordinal-appropriate estimator and rotation prespecified; competing factor models documented. CFA: independent participant sample; ordinal estimator and preregistered fit/diagnostics. Reliability: coefficients with uncertainty, retest at prespecified interval. Validity: factor correlation vs comparators, incremental prediction for held-out vignettes; assess invariance only for adequately powered justified groups. Report failed differentiation and all discarded items.

## TODO / gates
- [ ] **P0** Expert review and cognitive interview plan; document item-to-construct rationale and comprehension.
- [ ] **P0** Compare authorized full RPI (process dimension) and candidate construct before scientific GO; verify exact Polish comparator translations, permissions, licensed items, scoring and minimum burden.
- [ ] **P0** Resolve ethics, privacy, withdrawal, recruitment and respondent eligibility; simulate numerical sample-size/precision.
- [ ] **P1** Freeze development form and independent confirmatory form as separate versions.
- [ ] **P1** Deploy/test skip logic and export on synthetic fixtures; then recruit only after authorization.
- [ ] **P2** Run retest and prospective criterion work after the main validation gate.

A successful online factor analysis **does not establish** clinical/diagnostic utility.
