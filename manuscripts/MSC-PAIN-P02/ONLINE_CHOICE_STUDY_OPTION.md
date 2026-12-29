# Historical M02 online choice option — input to P07

**Disposition (2026-12-05):** the active human-choice plan is [MSC-PAIN-P07](../MSC-PAIN-P07/article.yaml), with its own [draft preregistration](../MSC-PAIN-P07/preregistration.md). This historical option is retained for rationale, not a second executable study. P07 tests cost × visibility × beneficiary benefit; it does not identify all four M02 generator families. Uncovered generator contrasts remain deferred, not additional P07 requirements.

**2026-10-09 · CONDITIONAL ADD-ON, NOT A CURRENT HUMAN RESEARCH PROTOCOL.** M02 remains a **nonempirical computational identifiability paper** (see `protocol.yaml`). This option must **not** be treated as an authorized experiment, a completed human validation, or a prerequisite to releasing the original simulation. Separate ethics decision, preregistration, manuscript scope and evidence registration would be required.

## Question
Can actual choices between otherwise comparable options distinguish four candidate explanations for accepting avoidable personal cost: uncertainty aversion, anticipated loss following positive outcomes, moral deservingness, and general effort/cost valuation? The published simulation’s parameter-recovery behavior alone cannot answer this human question.

## Candidate randomized web experiment
| Block | Candidate variables / content | Role |
| --- | --- | --- |
| Eligibility/consent | Adults, language comprehension, confidentiality and voluntary stop | Prospective institutional/ethics decision |
| Baseline | Minimal demographics, perceived control/fear-of-happiness covariates **only with independently justified measures** | Prespecified moderation, not diagnostic cutoffs |
| Calibration | 2–3 comprehension/practice trials with explanations, not outcome-based selection | Verify understanding |
| Main choice trials | Two options A/B, vary reward, immediate personal effort/cost, outcome uncertainty, possible later loss tied to happiness, and experimentally assigned deservingness framing | Factorially discriminating conditions; counterbalance A/B and trial order |
| Per-trial | A/B choice (primary), subjective probability estimate (if justified), preference strength/confidence and response time | Behaviour-in-scenario proxy and latent-model fit |
| Closing | Hypothesis-awareness probe, burden, full debrief | Risk/demand checks |

**Candidate illustrative vignette (not a validated stimulus):** “Opcja A: niewielka nagroda bez dodatkowego wysiłku. Opcja B: większa nagroda wymagająca wysiłku, ale z określonym ryzykiem późniejszej straty.” Cross scenario dimensions so later loss is not identical to variance/effort or moral undeservingness. Avoid real induced distress and stigmatizing clinical interpretations.

## Primary comparison and falsification
Prespecify identifiability diagnostics, common feasible action set, model likelihood/recovery for the human choice matrix, held-out **scenario-disjoint** predictive log loss, parameter uncertainty and nearest-rival/null models. Include response-scale and order artifacts, participant heterogeneity and calibration checks. If models remain observationally equivalent, report that negative result. Self-report of a fear-of-happiness belief does not establish a specific choice mechanism; avoid causality from uncontrolled correlates.

## Gates / TODO
- [ ] **P0** Independent novelty and necessity decision: does a new human study merit a separate paper/extension?
- [ ] **P0** Obtain prospective ethics route, consent, stimulus safety review and full factorial counterbalancing.
- [ ] **P0** Power/precision simulation and **pre-data** analysis freeze, pilot factor orthogonality/comprehension.
- [ ] **P1** Prepare versioned web instrument, logging schema, randomizer, export tests and reproducible analysis.
- [ ] **P2** Recruit only after authorization; compare measured choices, never present toy results as human evidence.
