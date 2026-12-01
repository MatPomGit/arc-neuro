# F-ATT-01 | evidence matrix (2026-10-12)

**Decision: include in M02/H1.** No new article, no changes to registered analyses. Publisher/academic abstracts and DOI checked, full-text validation pending.

| Work | Year | DOI | Question | Method | Reported result / limit | Similarity |
|---|---:|---|---|---|---|---|
| ctsem, Driver et al. | 2017 | [DOI](https://doi.org/10.18637/jss.v077.i05) | Irregular time | SDE SEM | Handles time gaps, not MNAR | high |
| Regularized CTSEM | 2023 | [DOI](https://doi.org/10.1037/met0000550) | Complex dynamics | LASSO CTSEM | Addresses unequal intervals | high |
| Luo & Hu, Temporal Misalignment | 2024 | [DOI](https://doi.org/10.1080/10705511.2023.2207749) | Lag bias | DSEM simulation | Model adjustment beats naive | very high |
| Fang & Wang, DSEM Missing Data | 2024 | [DOI](https://doi.org/10.1080/10705511.2023.2287967) | N/T requirements | Simulation | Precision affected; full text needed | high |
| Slipetz et al., Missing Data in EMA | 2025 | [DOI](https://doi.org/10.1080/00273171.2025.2469055) | MAR/MNAR | Kalman vs imputation | Kalman strong; MNAR harder | very high |
| Losardo et al., Planned Missingness | 2024 | [DOI](https://doi.org/10.1007/978-3-031-56318-8_26) | Sampling plans | Monte Carlo | Placement matters | high |
| Reiter & Schoedel, Never miss a beep | 2024 | [DOI](https://doi.org/10.3758/s13428-023-02252-9) | Nonresponse | Mobile sensing | Context predicts compliance | very high |
| Tammilehto et al., Attachment Dynamics | 2025 | [DOI](https://doi.org/10.1177/01461672251333472) | Attachment states | EMA/DSEM | Security predicts lower insecurity | high |
| Attachment and Emotion Regulation | 2022 | [DOI](https://doi.org/10.1080/02699931.2022.2081534) | Lag associations | EMA | Psychological precedent | medium |
| Schneider et al., EMA Auxiliary Variables | 2026 | [DOI](https://doi.org/10.1177/25152459261479197) | Prompt nonresponse | Tutorial and code | Observed covariate corrections | very high |
| Wan & Liu, Mixed Missing Mechanisms | 2026 | [DOI](https://doi.org/10.1080/00273171.2026.2700050) | Mixed missingness | Longitudinal models | Direct overlap; full text pending | very high |
| Cho et al., Nonignorable Daily Diary | 2026 | [DOI](https://doi.org/10.1017/psy.2026.10120) | MNAR | Bayesian selection | Direct precedent | very high |
| Benson et al., Time-Related EMA | 2026 | [DOI](https://doi.org/10.1177/25152459251401191) | Event timing | Survival review | Time modeling established | high |
| Attachment Manifestations in Daily Life | 2022 | [DOI](https://doi.org/10.1007/s42761-022-00117-6) | Context | Ambulatory N=263 | Context-linked states | medium |

## Estimand and design
Independent estimand candidate: identified set of continuous-time lag parameters under specified missingness mechanisms, its diameter and coverage. Without assumptions, unconstrained MNAR does not identify a point value. Test with two observationally equivalent generators, irregular timestamps and explicit response models. Baselines: complete-case lag, DSEM, ctsem, Kalman MAR, auxiliary-variable MAR, IPW and Bayesian selection. Metrics: bias, coverage, false sign and effective lags. CPU simulation only, no recruitment.

## Novelty and ownership
M02 owns identifiability; H1 owns substantive lag hypotheses. Generic EMA missingness comparisons already exist (Slipetz 2025, Schneider/Wan/Cho 2026). New standalone work requires a distinct partial-identification result and independent non-ARC generator. Otherwise sensitivity appendix.

## Search and next actions
2026-10-12. Queries: `EMA missingness MNAR 2026`, `prompt nonresponse auxiliary variables`, `continuous time SEM irregular sampling`, `attachment dynamics EMA`. Sources: PubMed, APS, Wiley, Springer, JSS. [Proposal](../FUTURE_RESEARCH_PROPOSALS.md).

- [ ] Verify full texts of 2025–2026 closest methods.
- [ ] Formalize observational equivalence and sensitivity bounds.
- [ ] Run held-out non-ARC simulation and standard baselines.
- [ ] Reassess only after overlap/novelty gate.


## 2026-12-01 update — T01 feasibility, v0.1.0

Scientific owner: Mateusz Pomianek. Status IDEA_REVIEW unchanged. The earlier recommendation to include the topic in M02/H1 remains the default unless an independent contribution is demonstrated.

### Literature overlap recheck

Targeted web search, not a systematic review. Publisher or indexed text/abstract checked on 2026-12-01; no claim of complete full-text audit.

| Source | Verified scope | Implication |
| --- | --- | --- |
| [Slipetz et al. (2025)](https://pubmed.ncbi.nlm.nih.gov/40091737/) | Discrete-time state-space EMA imputation simulation; Kalman filtering generally performs well | Generic imputation comparison is not novel |
| [Schneider et al. (2026)](https://doi.org/10.1177/25152459261479197) | Prompt noncompliance and auxiliary variables; MAR assumptions and MNAR model limitations | Auxiliary-variable adjustment is an established baseline |
| [Wan & Liu (2026)](https://doi.org/10.1080/00273171.2026.2700050) | Kalman and Bayesian selection models under mixtures of missingness in DSEM | Strong direct overlap; verify full methods before independent paper |
| [Cho et al. (2026)](https://doi.org/10.1017/psy.2026.10120) | Bayesian selection for rare binary diary events and nonignorable missing predictors/outcomes | Joint nonresponse modeling alone is not novel |
| [Benson et al. (2026)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13133541/) | Timing and missing-event issues in event-based EMA | Timing alone is not novel |

### Candidate independent estimand

Define the population law P_obs of all scheduled prompt times, recorded response indicators, recorded completion times and observed measurements, together with observed covariates. Let theta be a continuous-time state coupling parameter per hour, gamma a nonresponse/timing mechanism in an explicitly specified sensitivity class Gamma, and eta other nuisance parameters. Candidate identified set:

Theta_I(P_obs,Gamma) = {theta : there exist gamma in Gamma and eta such that P_obs(theta,gamma,eta) equals P_obs}.

The target is the projection onto a prespecified coupling component, its diameter (in units per hour) and whether its entire set lies above or below zero. This population identified set differs from a finite-sample confidence region; report sampling uncertainty separately. The slope endpoint in the current manuscript is a competing draft endpoint, not silently replaced or frozen here. Reconcile it before T02. Under an unbounded MNAR class point identification is not generally guaranteed; do not claim every parameter is nonidentifiable.

Candidate independent non-ARC generator: stable bivariate Ornstein–Uhlenbeck process dX(t)=A X(t) dt + L dW(t), measured with independent or correlated measurement noise. A21 is coupling from X1 to X2 per hour; stability and scale constraints are fixed prospectively. Exact transition exp(A*delta) and integrated diffusion covariance depend on actual elapsed time. Include a nonlinear or time-varying holdout generator to assess misspecification, not as evidence of correct OU identification.

### Observation mechanism and separation

Record all scheduled prompts including failures; distinguish design-driven intervals, actual measurement delays and response omissions. MCAR: response independent of latent states and observed history under the stated schedule. MAR: response conditional on observed schedule/history/covariates only, not current unseen state. MNAR: response additionally depends on current latent state or unobserved action. Candidate logit response = alpha + b*h_obs + gamma*x_latent, with latent state standardized on a fixed generator scale, gamma expressed as log odds ratio per SD. Sweep gamma over symmetric candidate intervals [-0.5,0.5], [-1,1], [-2,2]; these are simulation assumptions, not empirically justified human bounds. Independently vary exogenous jitter and state-dependent delay; record latent/actual timing separately and do not conflate missingness with irregularity. Include positivity failure and overnight intervals as stress cases.

Analytic sanity counterexample (not a proof about OU coupling): with binary Y and response R, observed masses P(R=1,Y=1)=0.2 and P(R=1,Y=0)=0.3 leave P(R=0)=0.5. Complete-data prevalence q can range from 0.2 to 0.7 with response probabilities 0.2/q and 0.3/(1-q), giving identical observed law. At q=0.4 both response probabilities equal 0.5; at q=0.6 they equal 1/3 and 0.75. This illustrates observational equivalence, not sign reversal of a dynamic parameter. T02 must establish a coupling-specific counterexample or honestly report failure. Finite-sample near-equivalence is not exact population equivalence.

### Evidence and ownership gates

| Requirement | Evidence now | Decision |
| --- | --- | --- |
| Distinction from P02 controller recovery | P02 roadmap and issue #75 concern competing mechanisms and recovery, including missingness | Conditional: no duplicate controller benchmark as primary result |
| Distinction from H1 substantive lag tests | Existing proposal and historical matrix | Conditional: no repeated H1 hypothesis test |
| Independent observation-process contribution | Candidate identified set and non-ARC generator defined above | Not established; require formal result or demonstrably useful boundary |
| Closest literature | Targeted source recheck above | High overlap; full-text and broader partial-identification search pending |
| Computational feasibility | Proposed CPU Python only, no simulations run | GO for bounded specification and diagnostic counterexample development |
| Standalone article | Historical recommendation M02/H1; no new novelty proof | DEFER; STOP standalone if no distinct result |
| Human data | None required | NO-GO without separate decision |

T02 readiness: freeze estimand after reconciling slope versus coupling, verify assumptions and strongest baselines, implement known-truth non-ARC generator and tests, and explicitly distinguish model-based sensitivity regions from sharp identified sets. Compare actual-time Gaussian state-space likelihood under ignorable missingness, naive index-time and complete-case methods, auxiliary-variable/IPW under MAR where justified, and selection-model sensitivity under MNAR. If computationally feasible, profile the observed likelihood across fixed sensitivity parameters; a union of fitted estimates is not automatically a sharp set. Evaluate bias/RMSE for point methods only where appropriate, interval/set coverage, width, false sign, failure rate and runtime. No claimed results, no new protocol approval or scientific status promotion.
