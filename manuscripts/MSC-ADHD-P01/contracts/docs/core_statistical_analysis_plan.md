# ARC-ADHD core statistical analysis plan

Status: pre-pilot framework. This is not yet a locked SAP because the external primary outcome and assessment schedule are not frozen.

## Analysis hierarchy

The programme separates:

1. feasibility estimands;
2. mechanistic recovery estimands;
3. independent near-transfer outcomes;
4. the future confirmatory far-transfer endpoint.

The pilot must not be reinterpreted as confirmatory because a nominal p value is small.

## Analysis populations

### Intention-to-treat

All randomized participants are analysed according to randomized allocation for external pilot outcomes, regardless of adherence.

### Safety population

All participants who start at least one assigned session contribute to safety summaries according to the intervention actually received.

### Mechanistic event population

All prespecified eligible challenge events contribute to recovery analysis when a valid recovery or censoring status can be determined. Events are not removed because recovery was slow or absent.

## Pilot clinical estimand

The provisional pilot estimand is the between-group difference at post-intervention on the selected external regulation/dysregulation outcome, conditional on baseline value and prespecified design factors.

The purpose is to estimate:

- direction and magnitude;
- confidence interval;
- variance;
- baseline-follow-up correlation;
- missingness;
- clustering/repeated-measure structure needed for the future confirmatory calculation.

No binary efficacy declaration is based on this pilot estimand.

## Longitudinal model

If baseline, post and follow-up measurements are available, a repeated-measures model can include:

- treatment group;
- time;
- treatment-by-time interaction;
- baseline stratification variables;
- participant-level repeated observations.

The exact covariance structure must be selected without outcome-driven fishing and documented before the pilot database is locked.

## Recovery estimand

For eligible challenge event e, define three ordered process times:

- `T_pre`: challenge onset to entry into `RECOVERY_MONITORING`;
- `T_rec`: recovery-monitoring onset to the first score update beginning a fully confirmed qualifying stability run;
- `T_total = T_pre + T_rec`: challenge onset to the same stable-return threshold entry.

T_rec isolates measurable post-regulation performance recovery from strategy duration. The proposed primary mechanistic endpoint is the bounded operational time Y at common horizon tau = c_e: T_rec if the run is confirmed strictly before tau, tau if a valid and fully observed probe ends without confirmation, and missing otherwise. The horizon contribution is not an observed recovery latency. `T_pre` and `T_total` are secondary process variables and must be reported rather than silently folded into `T_rec`.

The event record marks administrative nonconfirmation at the monitoring limit. The clock begins at `RECOVERY_MONITORING` onset. An uncomputable update breaks a consecutive stability run; confirmation exactly at the limit is not qualifying. Backdated latent threshold entry is not independently right-censored at that limit. Apply the [calibration plan, Section 11.1](recovery_metric_calibration_plan.md) to endpoint availability: intact structural gaps break the run; in the absence of confirmation, the final w scheduled updates strictly before the horizon must be computable to assign tau. Early closure, insufficient tail or loss of required measurement before the candidate's decision means unavailable, not administrative censoring.

The event-level analysis should account for:

- repeated events within sessions;
- repeated sessions within participants;
- challenge type;
- session number;
- prespecified difficulty/sensory state;
- censoring.

Each recovery event also has a locked measurement context containing the active task rule, cognitive-difficulty state, sensory configuration, response-window timing, stimulus distribution and any prespecified event-level cue assignment. Ordinary adaptation is suspended while recovery is measured. A score-relevant context change invalidates the mechanistic event; it is not recoded as faster recovery or ordinary right-censoring. Scientific recovery validity is therefore modeled separately from telemetry completeness.

Use identical scheduled assessment probes in both randomized arms. For complete scheduled probes, average Y within each child, then estimate the baseline-adjusted between-arm mean difference with participant-level uncertainty. Report observed-probe contrasts separately if probes are unavailable; sensitivity analyses vary missing probe values within [0, tau] under explicit assumptions. Do not assign children without valid probes zero or tau. Use time to actual confirmation, without backdating, for a censoring-aware participant-weighted survival sensitivity analysis. Freeze the final estimation and missingness procedure before pilot inference. Report gate computability and timing coverage on all core-eligible events, with a separate common timing-qualified subset for candidate comparisons.

### Scheduled-probe denominator and missingness bounds

Before the pilot, specify the planned probe slots for each child independently of post-randomization performance. Let m_i > 0 be the number of such slots, n_i the number with observed valid Y, and S_i the sum of those Y values. Retain all scheduled slots in the denominator, including nonqualifying, interrupted, technically missing or scientifically invalid probes; record their reasons separately. For the scheduled-probe target, the child-level bounds are L_i = S_i / m_i and U_i = (S_i + (m_i - n_i) * tau) / m_i. Average L_i and U_i separately across all randomized children in each arm, with equal child weights. The unadjusted between-arm mean contrast is bounded by [mean(L_1) - mean(U_0), mean(U_1) - mean(L_0)]. These are worst-case sensitivity bounds under a bounded hypothetical endpoint for unavailable slots, not confidence intervals or observed recovery times; they do not establish that the endpoint is defined after an unsafe or impossible probe. If that hypothetical target is not scientifically defensible, report observed valid probes and availability separately without a causal recovery claim. Do not treat either extreme completion as the primary estimate. These unadjusted bounds complement, rather than bound, the baseline-adjusted regression coefficient. Freeze the slot schedule, horizon and baseline adjustment before the pilot; no retrospective changes to eligibility or the denominator.

## Recovery-score sensitivity analysis

The primary values of delta, stability-window count w (in consecutive score updates) and monitoring censor limit c_e are fixed before pilot outcome inspection.

Sensitivity analyses can examine a small preregistered grid around these values. They are robustness checks and cannot replace the primary definition if the primary analysis is inconvenient.

## Micro-randomized cue analysis

If cue events are randomized within participants, the proximal estimand is the average effect of the assigned cue condition on the prespecified immediate outcome among events eligible for randomization.

The analysis must include:

- eligibility rule;
- randomization probability;
- carryover window;
- proximal outcome window;
- repeated-event dependence;
- missing-event handling;
- prespecified moderators only.

This component is mechanistic and does not create additional clinical primary endpoints.

## Missing data

Missingness should be reported by arm, time point and reason.

For the future confirmatory outcome:

- complete-case analysis alone is insufficient if missingness is material;
- a prespecified multiple-imputation or likelihood-based approach should be used when assumptions are plausible;
- sensitivity analysis should examine departures from the primary missing-at-random assumption when dropout may depend on unobserved outcome severity.

Mechanistic event missingness is handled separately from right-censoring. A missing telemetry event is not equivalent to a participant who failed to recover. A complete telemetry record can also be scientifically invalid when the recovery measurement context changes before event closure; this third state must remain separate from both missingness and censoring.

## Multiplicity

The core programme has one future confirmatory primary clinical endpoint.

Secondary outcomes, recovery analyses and cue-level experiments are labelled accordingly. Companion papers on facial feedback, bilateral audio and embodied/AR interaction are independent research questions and do not become evidence for the core primary endpoint.

## Effect reporting

Report effect estimates with confidence intervals and clinically interpretable units.

Avoid:

- declaring equivalence from a nonsignificant superiority test;
- converting censored recovery times into maximum observed values;
- selecting favorable delta/w values after seeing results;
- subgroup claims based only on nominal interaction patterns;
- treating in-game improvement as a clinical endpoint.

## Pilot-to-confirmatory handoff

The pilot should provide the inputs needed to design the definitive trial:

- standard deviation or other scale parameter for the selected primary endpoint;
- baseline-post correlation;
- follow-up retention;
- expected adherence;
- active-control response;
- recruitment rate per site and month;
- expected missingness;
- plausible minimally important effect, justified clinically rather than chosen from the pilot point estimate alone.

The confirmatory trial should then be prospectively registered, described using SPIRIT 2025 and TIDieR, and reported using CONSORT 2025.

## BYOD device heterogeneity

The intervention is delivered on participant/caregiver private Android phones under a frozen compatibility/qualification policy.

Before the pilot analysis is locked, prespecify:

- the coarse capability/performance fields retained for analysis;
- how installation/device-profile changes are identified;
- whether timing-sensitive task features are reset, stratified or otherwise handled after a material profile change;
- sensitivity analyses for capability/performance class when reaction-time-derived variables materially contribute to a mechanistic outcome;
- reporting of qualification, fallback and nonqualification rates.

Exact manufacturer/model should not be introduced post hoc as an unrestricted moderator simply because it is available. Device-related analyses must be limited to prespecified research-relevant capability dimensions.

BYOD qualification outcome is a feasibility/process variable, not a clinical endpoint.
