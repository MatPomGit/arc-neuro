# ARC-ADHD recovery-metric calibration plan

Status: pre-Phase 0 measurement plan.

This document defines how the prespecified candidate feature models, recovery threshold \(\delta\), stability-window count \(w\), and censoring limit \(c_e\) are stabilized before inferential use.

The exact primitive feature definitions are maintained in:

- \`docs/recovery_feature_operationalization.md\`;
- \`config/recovery_feature_candidates.phase0.json\`.

The core rule is that calibration is based on measurement behavior, task structure, device validity, safety, and interpretability. It must **not** optimize association with a later clinical endpoint.

## 1. Measurement objective

For a controlled rule-switch challenge event \(e\), the recovery metric estimates how long it takes the participant to return to a stable, goal-directed performance state relative to that participant's own immutable target-rule calibration reference.

The metric should be:

- computable from preregistered Signal Gate behavior;
- robust to a single lucky or unlucky trial;
- explicit about non-recovery;
- separable from technical missingness and scientific invalidity;
- reproducible from stored telemetry;
- minimally dependent on mobile timing when a behavior-only model is sufficient.

## 2. Fixed pre-Phase 0 feature space

The candidate primitive features are:

- \(B\): balanced rule success;
- \(S\): correct-GO slowing;
- \(V\): correct-GO variability increase.

The only allowed candidate models are:

1. \(B\);
2. \(B+S\);
3. \(B+V\);
4. \(B+S+V\).

The behavioral feature is mandatory in every model.

This candidate space is restricted to the first Signal Gate rule-switch challenge. Other challenge families require a separate invariance argument before sharing the same primary recovery definition.

## 3. Deficit coding

Each primitive feature is transformed into a non-negative deficit

\[
d_j(t)\ge 0.
\]

Component scores are

\[
z_j(t)=-d_j(t),
\]

and therefore cannot exceed zero.

The composite score is

\[
q_e(t)=\sum_j w_j z_j(t),
\qquad
\sum_j w_j=1,
\]

so

\[
q_e(t)\le 0.
\]

Above-reference performance in one component is clipped to zero deficit. It cannot compensate for a remaining deficit in another component.

This non-compensatory direction rule is part of the measurement definition and must not be changed after outcome inspection.

## 4. Behavioral feature

\(B\) uses equal conditional weighting of GO hits and NO-GO correct rejections, with Jeffreys Beta\((1/2,1/2)\) smoothing.

This replaces the earlier idea of entering accuracy, commission errors, omission errors and rule-error rate as separate components. Those variables remain available as descriptive telemetry but are not independent candidate dimensions of \(q_e(t)\).

## 5. Timing features

\(S\) and \(V\) use only correct GO responses.

A rule switch changes the GO mapping, so timing does not use the immediate pre-switch trials as its reference. Before eligible timing-based recovery events, both rule mappings must have a stable calibration exposure. For each event, the timing reference must match the target post-switch rule and GO-stimulus identity.

Timing features are eligible only on a timing-qualified device/profile. Their reference scale is bounded below by the qualified-device timing floor so that a near-zero within-child MAD does not create an arbitrarily large standardized deficit.

Faster correct responses do not count as a deficit. Increased variability and slowing are one-sided deficits.

If timing qualification is unavailable, \(B\) remains computable while timing-enriched candidates are marked unavailable rather than silently substituting another timing rule.

## 6. Reference and rolling windows

The current candidate engineering values are:

- 12 valid trials in each of the separate current-rule eligibility and target-rule calibration references;
- 8 valid trials in the rolling recovery window;
- update stride of one valid trial.

Minimum class/sample composition is defined in the machine-readable candidate-space file.

These values are explicit Phase 0 hypotheses. They can be rejected by insufficient computability or robustness, but they must not be changed opportunistically after examining favorable external outcomes.

## 7. Phase 0 feature-model gates

Candidate feature models are evaluated using measurement properties only.

Current hard project gates are:

- at least 90% computability among otherwise eligible rule-switch events;
- no more than 20% of applicable reference windows dominated by a numerical/device scale floor;
- no more than 20% of terminal recovery classifications changed under the prespecified leave-one-trial perturbation analysis;
- for timing-enriched models, at least 90% timing-qualified event coverage.

Computability and timing coverage use all core-eligible events; additional comparisons use the common timing-qualified subset.

Right-censoring fraction, median recovery latency, and mean \(q\) are reported as diagnostics but are not optimization targets for feature-set selection.

## 8. Parsimony rule

The post-Phase 0 model-selection rule is lexicographic.

1. Reject any model that fails a hard gate.
2. If \(B\) passes all hard gates, retain \(B\) unless a prespecified measurement failure specifically requires an enriched model and the enriched model resolves that failure.
3. If \(B\) fails and multiple enriched models pass, prefer the lowest complexity rank.
4. For equal complexity, prefer lower feature missingness, then lower worst-case leave-one-trial instability; resolve an exact B+S/B+V tie in favor of B+S because fewer correct GO observations are required. Mandatory B computability failure requires redesign.
5. Report all four candidates in the freeze record.

This prevents timing features from being retained merely because they make the score look more responsive.

## 9. Forbidden model-selection signals

Do not choose a feature model because it yields the strongest association with:

- EDI;
- caregiver symptom ratings;
- teacher ratings;
- functional outcomes;
- treatment-group differences;
- any later clinical endpoint.

Those relationships are tests of construct relevance after the mechanistic measure is frozen.

## 10. Recovery threshold and time origin

For the selected candidate model, recovery occurs when

\[
q_e(t)\ge -\delta
\]

for \(w\) consecutive score updates. A single transient crossing is insufficient. An uncomputable update breaks the consecutive run; confirmation must occur strictly before the monitoring horizon.

The primary recovery clock begins on entry into `RECOVERY_MONITORING`, after the configured pause/orient/strategy sequence. Let \(T_{\mathrm{pre}}\) denote challenge-to-monitoring time and \(T_{\mathrm{rec}}\) denote monitoring-to-threshold-entry time. The complete challenge-to-return process is reported separately as

\[
T_{\mathrm{total}}=T_{\mathrm{pre}}+T_{\mathrm{rec}}.
\]

If a complete qualifying run is not confirmed before \(c_e\) milliseconds after recovery-monitoring onset, a fully observed valid event contributes the horizon to the bounded operational endpoint, not an observed recovery latency. Only time to actual confirmation is administratively right-censored in the survival sensitivity analysis.

## 11. Separate calibration dimensions

Feature-model selection is separated from the small threshold grid for:

- \(\delta\);
- stability-window count \(w\);
- censoring limit \(c_e\).

The Phase 0 freeze procedure should avoid unrestricted joint optimization across feature sets and thresholds. Report the prespecified grid and all tested definitions.


### 11.1 Prospective comparison without candidate-dependent observation

Use the same immutable target-rule reference, ordered trial stream, elapsed-time origin, observation opportunities and locked context for all four candidates. Recompute the entire prespecified grid from trial records, not from the controller's terminal label. The first eight valid trials are window warm-up; subsequent updates with insufficient class composition or correct-GO counts are structurally uncomputable and break the run. Distinguish such intact-record updates from a lost or corrupted trial record, which makes the affected endpoint unavailable. Do not silently skip an uncomputable update, borrow pre-monitoring trials or impute timing features.

A candidate's confirmation may be observed before an early closure under another candidate, provided its own measurement context and required records remained valid through confirmation. Absence of confirmation at early closure is unavailable, not administrative nonconfirmation. Lost/corrupted required records, loss of a required feature source (including timing qualification), safety interruption or a score-relevant context change before the candidate's terminal decision make that endpoint unavailable; record the reason and retain safety data independently. An intact window with too few required trials is instead a structural uncomputable update, breaking the stability run without inventing a score.

For a valid common interval without confirmation, assign the horizon only if the final w scheduled post-warm-up score updates strictly before the horizon are all computable. Otherwise the endpoint is unavailable, even if an earlier score was computable. This conservative tail criterion provides a complete final opportunity for stability; earlier intact structural gaps do not count as successful updates and do not by themselves invalidate a later complete tail. No update at or beyond the horizon is used. Do not infer a counterfactual continuation from subsequent ordinary adaptive gameplay.

For candidate comparison, the prospective Phase 0 protocol should therefore specify a common observation interval independent of candidate threshold crossings, using offline/shadow candidate scoring. This is a design requirement, not authorization to prolong a child's task. The interval must fit the independently approved safety and session budget; child-requested stopping and safety always override observation. If a common interval cannot be delivered safely, report candidate-specific availability and early closure; do not claim comparable calibration from truncated streams. Do not change the intervention controller or extend a participant session on the basis of this document.

For each candidate and threshold pair retain one row per core-eligible event: computable-update count, first qualifying entry and confirmation timestamps if observed, terminal classification, reason, and whether the full common interval was observed. The computability numerator consists of observed confirmations or valid administrative nonconfirmations; the denominator is all core-eligible events, including prematurely closed or unavailable candidates. Report the same quantities on the common timing-qualified subset without replacing the primary denominator. Count zero denominators as not evaluable, not as passing. Gate fractions are event-level descriptive quantities, with participant-level dependence acknowledged.

### 11.1.1 Aggregation of measurement gates

For each model and each of the six threshold pairs, compute availability as (observed + valid administrative nonconfirmation) / N, where N is all core-eligible events. The model's computability gate uses the minimum of these six fractions (at least 0.90); do not select a favorable pair. Use one fixed eligible-event roster throughout; timing coverage has the same denominator. Report all six numerators and N.

For leave-one-trial robustness, keep the target-rule reference, eligibility roster, monitoring origin, horizon and context fixed. For each event, independently omit each valid monitoring trial in turn, rebuild the rolling windows from the remaining ordered trials, preserve original timestamps, and recompute the candidate terminal state; this is a synthetic deletion, not a real telemetry failure. Reference uncertainty is handled separately by the reference-scale diagnostics. For each threshold pair count an event as adverse if its baseline endpoint is unavailable, no deletion can be evaluated, any deletion is unavailable, or any deletion changes observed versus administrative nonconfirmation. Count each event at most once. The adverse-event fraction uses the same N; the maximum across the six pairs must be at most 0.20. Report actual observed/nonconfirmation flips and unavailable baseline/deletion cases separately as diagnostics. This conservative upper bound on terminal-state flips prevents absent observations from making the robustness gate pass. No eligible events means not evaluable, never PASS. See the synthetic decision tests in ../../tests/test_recovery_calibration_contract.py (not a trial replay).

### 11.2 Prospective threshold decision

Keep the existing six-pair delta/stability robustness grid. Nominate delta = 0.50 and w = 3 as the initial engineering candidate, consistent with the existing synthetic example, not a validated threshold. Evaluate all six pairs and the worst leave-one-trial terminal-state flip fraction before choosing any model; report all grid results. No threshold is selected by minimizing recovery latency, nonconfirmation, or by maximizing a treatment or external-outcome association.

Retain the nominated pair only if measurement gates, task comprehension, perturbation specificity and safety evidence support its use. If it is not defensible, record the measurement failure and a prospective amended candidate pair before an independent calibration round; do not search the same data for a passing replacement. In the absence of a defensible pair, do not freeze. The 20-second limit in the synthetic example is solely a technical test value. The human-data common horizon must be ratified with the task timing, complete event budget and safety protocol before a calibration round, ensuring that the rolling window and consecutive-update requirement can in principle be observed strictly before closure. Do not estimate a preferred horizon from favorable recovery results. Keep that horizon unchanged within the round.

These are prospective T02 analysis rules. No participant-facing configuration, Phase 1 freeze or ethical approval is implied.

## 12. Scientific invalidity versus censoring

An event is administratively unconfirmed (and time to actual confirmation is right-censored) only when:

- the recovery process remains observable;
- the recovery measurement context remains unchanged;
- the criterion is not met before \(c_e\).

A context change, corrupted event timing, lost task state, or unavailable required feature is not ordinary right-censoring. Apply the explicit availability and final-w-update rules in Section 11.1. Structural window insufficiency is not equivalent to losing the required feature source; an unresolved insufficient tail cannot be administratively censored. For a confirmed endpoint only the record through its own terminal decision must satisfy the validity requirement; subsequent safety events still count in safety summaries.

The recovery-event schema explicitly separates:

- observed recovery;
- right-censoring;
- scientifically invalid recovery data;
- telemetry completeness.

## 13. Measurement-context lock

During an open recovery event, the active rule, cognitive difficulty, sensory configuration, response-window timing, stimulus distribution and event-level cue assignment are frozen.

Safety and explicit child requests always take priority. If they require a score-relevant context change, the event becomes scientifically invalid rather than artificially appearing to recover under easier conditions.

## 14. Phase 0 freeze decision

Before Phase 1, freeze:

- selected model ID;
- primitive feature definitions;
- reference and rolling-window definitions;
- feature weights;
- device timing-floor rule;
- \(\delta\);
- stability-window count \(w\);
- censor limit \(c_e\);
- missing-feature policy;
- measurement-context lock version;
- censoring and invalidity reasons;
- implementation/repository hash.

The decision record must show all four candidate models, including rejected ones.

## 15. Technical validation before human data

Synthetic tests must distinguish at least:

- reference-like performance;
- isolated behavioral deterioration;
- isolated correct-response slowing;
- isolated reaction-time variability increase;
- timing unavailability;
- immediate stable recovery;
- delayed recovery;
- no recovery before censor limit;
- scientific invalidation caused by measurement-context change.

Synthetic tests validate implementation behavior only. They do not establish psychological validity or clinical efficacy.


## Decyzja audytu 2026-12-13

Retain B as the default behavioral feature model, delta=0.50 and w=3 as the nominated engineering candidate; the existing six-pair and four-model gates remain authoritative, not a freeze. Timing enrichment requires a demonstrated measurement failure that it resolves. Nominate a 30 s monitoring-anchored horizon, conditional on a dry-run proving eight valid trials and three consecutive computable updates can occur strictly before closure, the common probe budget and safety approval. If timing cannot be supported, revise the horizon prospectively before an independent round, not based on observed recovery. Plan 20 child-caregiver dyads in Phase 0 (two rounds of 10, subject to safety stop), 40 children for Phase 1 feasibility, neither an efficacy sample. Select caregiver-rated EDI Reactivity as the single provisional external endpoint for later trial planning, with independent teacher or blinded behavioral corroboration where feasible; not ERICA, BRIEF2 ERI or broad CBCL dysregulation as interchangeable substitutes. The published EDI evidence supports the candidate (10.1002/aur.1947; 10.1080/15374416.2019.1703710); Polish ADHD-specific measurement and longitudinal responsiveness are not established by those studies. Before endpoint freeze verify rights, exact version, scoring, Polish adaptation, age-specific validity, responsiveness and burden; absent adequate evidence defer definitive trial rather than substitute a score after seeing outcomes. Phase 2/3 N depends on endpoint qualification and precision. No recruitment or freeze.

## 16. T02: synthetic timing-envelope check (2026-12-14)

This is a deterministic contract-level calculation, not an application replay, device test or participant observation. Inputs: `core_task.signal_gate.example.json` blob `621e07a2dbabe3eb0bc9155d25a45e2ae7fc69fa` at base `c12b8232d636cf45b60ac387959f4cf346fd4dfc`; 1000 ms stimulus, 500 ms intertrial interval, 1200/1500/1800 ms response windows; candidate horizon 30000 ms from monitoring onset. The configuration does not settle whether stimulus and response intervals overlap. Evaluate both interpretations rather than assume the favorable one. Assume first trial starts at monitoring onset, fixed full windows and no overhead, missing records or interruption.

| Response window (ms) | Timing | 10th close (ms) | 11th close (ms) | Closed trials strictly before horizon |
| --- | --- | ---: | ---: | ---: |
| 1200 | overlap | 16500 | 18200 | 17 |
| 1200 | sequential | 26500 | 29200 | 11 |
| 1500 | overlap | 19500 | 21500 | 15 |
| 1500 | sequential | 29500 | 32500 | 10 |
| 1800 | overlap | 22500 | 24800 | 13 |
| 1800 | sequential | 32500 | 35800 | 9 |

Eight valid trials, stride one and w=3 imply at least ten valid trials for three computable updates; eleven are necessary for the same opportunity after any single valid-trial deletion. Neither count is sufficient for valid class composition, timing-feature coverage or recovery. For example, an alternating synthetic GO/NO-GO stream of 11 valid trials has three remaining windows after any single deletion and each has at least three GO and three NO-GO trials, so B has a structural opportunity; V may still lack four correct GO observations. Alternation is a test fixture, not a proposed change to stimulus distribution.

Reproduce with Python 3.13.5 (no randomness or seed required):
```python
H = 30000
for response in (1200, 1500, 1800):
    for mode in ("overlap", "sequential"):
        duration = (max(1000, response) if mode == "overlap"
                    else 1000 + response)
        period = duration + 500
        close = [duration + i * period for i in range(30)]
        n = sum(t < H for t in close)
        assert all(t < H for t in close[:n]) and close[n] >= H
        print(response, mode, close[9], close[10], n)
for n in (10, 11):
    counts = []
    for dropped in range(n):
        kept = [i for i in range(n) if i != dropped]
        windows = [kept[i-8:i] for i in range(8, len(kept)+1)]
        assert all(sum(i % 2 == 0 for i in w) >= 3 and
                   sum(i % 2 == 1 for i in w) >= 3 for w in windows)
        counts.append(len(windows))
    assert min(counts) == n - 8
```

Local arithmetic and structural assertions PASS on synthetic inputs. At 1500 ms sequential pacing the tenth close has only 500 ms ideal slack, and the deletion opportunity fails; at 1800 ms sequential pacing even the nominal opportunity fails. For overlap pacing at 1800 ms the eleventh close has 5200 ms ideal slack. These are upper-bound capacities under the assumptions, not guaranteed measured opportunities.

Before ratifying the 30 s candidate, obtain an authorized technical dry-run trace with monitoring onset, trial start, response-window close, feature-update availability and closure timestamps under the locked task profile. Check actual response-window semantics, initial latency, overhead, class composition, valid-record counts, the final w computable updates, and opportunities after deletion on the common interval. Require the third computable update (not merely the tenth response close) strictly before closure; report all grid pairs under the existing gates. Record budget for regulation sequence plus common observation plus persistence/transition, and independent safety approval. No extension of child-facing exposure is authorized. If the technical opportunity is absent, prospectively revise pacing/horizon and requalify before data collection, not after outcome inspection. T02 remains PARTIAL; actual dry-run, empirical calibration, endpoint rights/validation and freeze remain unverified.
