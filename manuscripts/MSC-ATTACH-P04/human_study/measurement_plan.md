# M04: ecological measurement and bridge protocol

Version 0.1.1, 2026-12-01. Status: candidate plan; no human observations and no new validated instrument. This document describes measurement, not controller diagnosis. It does not change the authoritative H1 instrument.

## Construct-to-observation mapping

| Construct | Candidate source / scale | Timing and interpretation |
|---|---|---|
| Perceived closeness r_hat | H1 A1, 0–100, no closeness/bond to very strong closeness/bond | Current state; self-report, not objective partner behavior |
| Desired closeness r_star | H1 A2, same 0–100 anchors | Current wish, not ideal relationship; keep separately from A1 |
| Discrepancy e | r_star − r_hat, −100 to 100 | Derived value; retain both components and their measurement error |
| Approach | H1 C1, 0–100 | Actions since preceding prompt; not a trait or PID gain |
| Distancing | H1 C2, 0–100 | Separate from autonomy satisfaction and trait avoidance |
| Internal regulation | H1 C3, 0–100 | Suppression/disengagement; separate from overt distancing |
| Signed action | C1 − C2, −100 to 100 | Secondary summary; simultaneous high actions can cancel |
| Negative affect | H1 A3, 0–100 | Momentary distress; not a clinical symptom diagnosis |
| Stressor and impact | H1 B1 yes/no; B1a 0–100 if yes | Context; no identifying narrative of the event |
| Meaningful contact | H1 B2 yes/no | In-person or remote; not message content or contact monitoring |
| Perceived responsiveness | H1 D1, 0–100 if contact occurred | Participant's perception; not verified partner intent |
| Attachment anxiety L / avoidance U | Candidate ECR-R, authorized language version pending | Baseline contextual dimensions; comparator for M04, not generator ground truth |
| Observation process | Scheduled/delivered/opened/submitted timestamps, timezone, item timing and missingness reason when available | Distinguish actual elapsed time, skipped item, nonresponse and technical failure |

Full item wording and conditional logic: [H1 Polish candidate](../../../studies/pilot_h1/survey_items_pl.md). Avoid duplicating or silently changing that instrument. A1 precedes A2; C1/C2 can both be high. Daily first prompts have a different reference period. The M04 design must prespecify admissible lags and overnight handling; do not transfer H1 exclusions without checking the actual schedule.

## Existing questionnaire versus experimental items

The original ECR-R has two 18-item subscales, anxiety and avoidance. Follow the documented original response format, reverse coding and subscale means; do not score a global controller or security index. Its original documentation does not establish the validity, rights or scoring details of any particular Polish translation. Before deployment, name the exact adaptation, primary validation source, permission/license, reference relationship, item order, response anchors, scoring key and missing-item rule. Do not improvise a shortened translation or reproduce protected item banks in Git.

ECR-R is a possible comparator for incremental prediction, never a label for P/PI/PID. Momentary H1 items remain experimental; single items have no internal-consistency coefficient. For multi-item trait scales report sample-specific reliability and its uncertainty, and avoid treating a high coefficient as discriminant validity. Do not add S/M/F, dominance or disorganization batteries without an independently justified question and burden budget.

## Measurement quality and burden

Interview participants about the meaning of desired versus perceived closeness, internal regulation versus distancing, and simultaneous approach/distance. Record item-specific misunderstanding categories and decisions. Feasibility reporting includes completion time median/IQR/90th percentile, item skipping, prompt completion, floor/ceiling proportions, within-person variance and notification failures. These are observed quality outcomes, not selection filters designed to favor a model.

Perceived and desired scores share response method and can have correlated errors. Difference scores can amplify or conceal error. The simulator's analyst-noise SD 0.04 must not be described as questionnaire reliability. Temporal aggregates and estimated derivatives/integrals depend on elapsed time, missingness and smoothing. Fit preprocessing on development data only, then freeze it. Distinguish within-person change from between-person mean differences.

Missingness is not zero action. Conditional nonadministration is not nonresponse. No forward filling or interpolation is assumed; any such processing requires a prospective justification, maximum gap and a sensitivity analysis. Participant reports of partner behavior do not establish dyadic causality. Do not request EEG, video, audio, location, message logs or wearable data in this proposed observational package.

## Verified sources and unresolved details

- Original ECR-R documentation: https://labs.psychology.illinois.edu/~rcfraley/measures/ecrr.htm (checked 2026-10-07). This supports the original instrument structure only; Polish adaptation remains unresolved.
- ARC definitions: `model/specification.json`, version 0.9.0. No model semantic revision is introduced here.
- H1 candidate instrument: `studies/pilot_h1/survey_items_pl.md`, version 0.2-pl-cognitive. Its preparation does not establish validity in humans.


## M04-specific prospective question and endpoints

The baseline predictor is the frozen M03 score/subscale definition, with a fixed version and validation status. The primary planned endpoint is prospectively recorded initiation of a relational action at a later prompt, distinguishing opportunity and context. This is a candidate endpoint requiring final wording, scale and analysis freeze; it is not H1's discrepancy coefficient. Self-reported daily action remains subject to shared-method bias. Private partner reports, if adopted, supplement rather than replace this endpoint and require separate consent; partner agreement is not objective mechanistic ground truth.

The main association is between-person incremental predictive value of baseline propensity, beyond authorized adjacent-trait measures and prespecified context/opportunity terms. Within-person state-to-action associations are separately labeled secondary and cannot be read as effects of a stable person-level score. Define lag windows, overnight gaps, reverse temporal checks, missingness, dependence and a model-appropriate primary metric prospectively. No causal interpretation follows from observational prediction.

Validation: reserve entire unseen people/couples for generalization, keeping all dyad members together; additionally distinguish later-time performance in known people. Freeze scoring, preprocessing, comparator set and tuning on development only. Simulation-calibrate participants, repeated observations, missingness and effect/precision assumptions; prompts are not independent participants. Retain skipped items as missing, not zero actions.

Any relationship of scale scores to fitted dynamic parameters is a separate secondary question, contingent on identifiability under observation conditions. Report parameter uncertainty and predictive ambiguity; an apparent gain correlation does not validate a P/PI/PID psychological type. If M03 does not yield defensible distinct scores, pause confirmation or prospectively revise M04 around an established trait with a new protocol/version. Do not recover the candidate construct by changing M04's final-test scoring.

No M03 EFA/CFA is repeated as a primary M04 result; no ARC H1/H2/H3 test is duplicated as a primary bridge result. Exact duration, prompts, sample N, burden, compensation and any dyadic module remain pending; do not adopt the H1 14 × 6 schedule without calibration.


## T01: candidate estimands, observation windows and identification

### Primary prediction target

For person i and consecutive observations j and j+1, let Y(i,j+1) denote self-reported initiation of at least one intentional relational change during the explicitly defined interval following prompt j. Use the draft M04-specific binary initiation item below; do not threshold H1 approach/distancing scores to manufacture this outcome. Record opportunity separately. The primary target is conditional on a reported opportunity, with joint opportunity/action prediction as a secondary sensitivity analysis. No opportunity, skipped response and technical failure are not negative action labels.

Compare a baseline probabilistic model using authorized adjacent traits, known context and elapsed/scheduled exposure with an augmented model adding the independently validated frozen M03 score. Primary candidate estimand is the difference in expected Brier loss, baseline minus augmented, on previously unseen people, averaged first over eligible windows within person and then equally over people. Positive values favour augmentation. Report participant-cluster bootstrap confidence intervals (dyad clusters if explicitly linked), calibration and log loss as secondary metrics. Predictor availability must match the intended prediction time: actual future opportunity is used only to define the conditional evaluation population, not as a prospective input. Post-window stress, contact or responsiveness cannot be predictors of the same window. Fit a separate two-stage opportunity/action model for unconditional prediction. No participant-level random effects estimated from held-out outcomes in the unseen-person evaluation; marginalize over their distribution. Later-time predictions for known people are separate.

Formal estimand: for each test participant i with m_i eligible opportunity windows, define d_i = (1/m_i) sum_j [(Y_ij - p_base,ij)^2 - (Y_ij - p_aug,ij)^2]. Delta_B = E_i[d_i | m_i > 0]; estimate by the arithmetic mean across eligible test participants. Both models predict exactly the same windows; report the number of people excluded for zero eligible windows. Positive Delta_B indicates better prediction. This is a conditional, participant-weighted prediction estimand, not a population-wide causal effect.

A provisional minimum practically interesting Brier improvement of 0.01 is a design assumption, not an established clinical threshold. Report baseline prevalence and baseline Brier loss, absolute Delta_B and relative improvement Delta_B/Brier_base when the denominator is positive; compare against the prevalence-only predictor trained in development. Simulate improvements of 0, 0.005, 0.01 and 0.02 and judge practical value against measurement burden before freeze; no threshold is selected from final test outcomes.

### Draft M04 items and opportunity selection

Display the exact start and end of the eligible recall interval (date and time), starting after completion of the previous eligible prompt. O1: „Czy między [początek] a [koniec] pojawiła się sytuacja, w której możliwe było podjęcie działania mającego zmienić sposób funkcjonowania Waszej relacji, niezależnie od tego, czy podjęłaś/podjąłeś takie działanie?” (tak / nie / nie wiem / wolę nie odpowiadać). Y1: „Czy w tym samym czasie podjęłaś/podjąłeś co najmniej jedną próbę celowej zmiany sposobu funkcjonowania Waszej relacji, np. zainicjowałaś/zainicjowałeś nowe ustalenie dotyczące kontaktu, wspólnego czasu lub granic?” (tak / nie / nie wiem / wolę nie odpowiadać). Ask both independently; flag Y1=yes and O1=no for cognitive review, do not silently relabel. Missing or uncertain responses are not zero. Neither wording nor anchor is validated; no change to H1.

Candidate cognitive probes after the unprompted answers: ask the person to paraphrase O1 and Y1 and identify both interval boundaries. Contrast a possible conversation not initiated (opportunity without attempt), an initiated conversation without agreement (attempt without achievement), and a wish without action. Ask whether an opportunity is recognised independently of later action, whether a reported attempt requires success, and whether an event outside the interval was included. Record uncertainty and disagreements; do not score these examples as empirical responses or silently recode them. No human cognitive review has been run.

Conditioning on O1=yes can select participants and intervals by trait, context or action itself. Report opportunity rates, contradictions, zero-eligible people and selection by baseline traits and pre-window context; compare conditional estimates with the all-window two-stage model and sensitivity scenarios where latent opportunity depends on action propensity. The conditional score alone cannot establish predictive utility for all windows. Do not treat inverse observation weighting as a cure for unmeasured opportunity selection.

### Grouped model development and evaluation

Provisional split: 70% development and 30% locked test by participant (by dyad if an authorized linked module exists), using a recorded random seed before fitting. Within development use grouped five-fold cross-validation, reduced only if feasibility requires a prospectively documented change. Use identical folds and preprocessing for baseline and augmented models. Standardize continuous predictors using training-fold statistics; inspect correlations and condition number on training only. Use ridge logistic prediction as a regularized comparator with penalty selected by grouped CV; for mixed models specify and validate numerical integration of random effects and use comparable model families for both arms. No selection by final-test coefficients or performance. Report held-out calibration and group sizes; bootstrap held-out groups for conditional uncertainty of the frozen models, separately assess training variability by simulation or nested resampling. A baseline trait association or in-sample coefficient is not evidence of incremental prediction.

### Temporal contract and secondary coupling

Candidate schedule: 14 days, four daytime prompts per day, with individualized waking-hour scheduling. This is a feasibility scenario, not an approved schedule. Primary analysis admits consecutive scheduled prompts completed on the same local calendar day with actual elapsed time 1 to 4 hours. Define the start at completion of prompt j after all predictor items, and the end at opening of prompt j+1; record both times. Apply the 1–4 hour rule to this exact interval. The next prompt asks only about actions within those displayed bounds; predictor availability is fixed at the start. Exclude windows with ambiguous temporal ordering, and report sensitivity to response duration. Actual realized interval duration is an evaluation eligibility variable, not a prospective feature; use scheduled duration in predictions. Missing intervening scheduled prompts break the primary sequence. Overnight, first daily prompt and longer gaps are excluded from lag analysis, not from descriptive burden reporting. Store UTC timestamps and timezone; handle daylight-saving changes using actual UTC elapsed time. Evaluate alternative windows 1–3 and 1–6 hours separately without selecting a window on held-out performance. Calibrate schedule and burden before freeze; the H1 protocol is unchanged.

Let e(i,j) = desired closeness minus perceived closeness, measured at prompt j. Secondary coupling is the conditional association of within-person discrepancy with subsequent action initiation, distinct from between-person mean discrepancy. A candidate logistic mixed model includes a person intercept, baseline traits, elapsed time and time-of-day, prior observed action, and prespecified pre-window stress/context. Decompose e into person mean and deviation; in prospective evaluation estimate means from past observations only, never future held-out data. Distinguish retrospective descriptive within-person decomposition from prospective prediction. Approach and distancing remain separate exploratory outcomes; signed action is a secondary summary only. Allow nonlinear discrepancy and lag interaction as prespecified sensitivity models. Reverse temporal association is a falsification check, not causal identification.

### Identification and evidence matrix

| Question | Required observation | Current evidence / limit |
| --- | --- | --- |
| Baseline propensity adds prediction | Frozen validated M03 score, later initiation, adjacent traits and grouped holdout | M03 still planned; no human evidence |
| Within-person coupling | Ordered state and subsequent action with timestamps and repeated variation | Candidate H1 items; no verified M04 observations |
| Opportunity-conditioned action | Distinct opportunity and initiation variables | Candidate new items require cognitive review |
| Partner-to-partner coupling | Both partners linked with consent, synchronized measurements and sufficient variation | Not identified in default individual design; optional separate module |
| Causal effect or P/PI/PID identification | Additional assumptions, design and independent identifiability evidence | Not identified by observational prediction alone |

Potential confounders include relationship duration, shared schedules, stress, prior actions, time of day, stable response tendencies and unmeasured partner behaviour. Distinguish pre-window confounders from post-window mediators/colliders. Shared-method bias, measurement error in discrepancy, informative nonresponse, irregular timing and unobserved opportunities may distort associations. Use complete eligible windows as a transparent reference analysis, then compare inverse-probability observation weighting under explicit MAR assumptions and MNAR pattern-mixture sensitivity; never assume missing means zero. Assess positivity and weight instability. No causal interpretation or inferred partner intent.

### T02 simulation and feasibility gates (not executed)

Use seeded Python synthetic data with independent participant-level development/test splits, optionally linked dyad scenarios. Candidate N = 100, 200, 300, 400, 500; days = 7, 14, 21; prompts/day = 3, 4, 6; response loss = 10%, 25%, 40%; vary opportunity prevalence, baseline action rate, clustering, lag jitter, correlated measurement errors and null/small incremental effects. Include MAR and MNAR dropout, misspecified nonlinear dynamics and absent coupling. Generate true opportunity and action separately; retain provenance and distinguish synthetic truth from observations. Use a staged design instead of the full factorial: (1) smoke test 20 replicates at N=200, 14 days, four prompts/day, 25% loss, null and non-null scenarios; (2) screen N=100–500 at the reference schedule and loss, then vary schedule and missingness one factor at a time with 100 replicates per scenario; (3) retain plausible designs and adverse combinations chosen by prespecified feasibility criteria, using at least 1000 replicates per retained scenario with independent seed streams. Include joint high-loss/low-opportunity and MNAR stress tests; screening results are not final precision evidence. Define null rejection as the lower endpoint of the two-sided 95% interval exceeding zero; report Monte Carlo binomial uncertainty around rejection and coverage. Evaluate attainable Brier effects using an independent large synthetic reference population and distinguish conditional frozen-model performance from training variability. Candidate gates: model convergence >= 95%, nominal 95% interval coverage 93–97%, type-I error <= 7% under the null, and adequate precision for the primary Brier difference (candidate CI width <= 0.02). Report Monte Carlo uncertainty and failure rates; no sample size is approved. Select feasible designs without changing the final test set. Pilot burden/compliance and opportunity frequency must be evaluated before any confirmatory recruitment.

Historical dataset screening remains in the existing secondary_data document; its annual panel and daily diary NO-GO decisions are historical metadata findings, not fresh access verification. Issue #76 must establish current release, construct mapping, timing and lawful access before secondary analysis. Issue #78 remains open. T01 disposition: GO for bounded design and synthetic feasibility work, DEFER for human data collection and confirmatory M04 until M03 validation or an independently justified prospective fallback, secondary-data assessment and ethics/governance decisions. No claim of completed simulation, human validation, recruitment or authorization.

## Decyzja projektowa 2026-12-13
Wybrano prospektywne ESM jako warunkową ścieżkę główną; żaden z pięciu przebadanych zasobów nie ma zwalidowanego M03 i docelowych późniejszych okien O1/Y1. S1 wyłącznie odrębny benchmark, bez wnioskowania o głównym estymandzie. Zachować 14 dni × 4 zaplanowane okna dzienne, 1–4 h, Delta_B, próg projektowy 0,01, ridge logistic z grupowym 70/30 i wspólnymi foldami. Scenariusz do kwalifikacji 300 osób (90 test) + odrębny pilotaż 20; nie jest potwierdzoną liczebnością. Uruchomić istniejącą siatkę symulacji i wybrać najmniejszą wystarczającą wielokrotność 20; utrzymać wrażliwość na selekcję okazji i MNAR. Bez zmiany H1, pobierania danych czy rekrutacji. Gdy M03 nie przejdzie walidacji, DEFER M04 zamiast użycia zastępczej cechy jako M03.
