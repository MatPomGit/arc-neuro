# ARC-PAIN: coherent six-paper research programme

**Updated:** 2026-10-09. **Repository stage:** full M01 conceptual draft, literature mapping and exploratory M02/M06 prototypes. Current per-paper status and TODO: [manuscript index](README.md). **No new participant research is currently planned.** No ARC-PAIN human empirical effect, neural signature, or systematic review completion is claimed. Preliminary software-generated simulation controls are available and explicitly labeled as synthetic.

## Fundamental question

How can experience or expectation of suffering produce (i) self-punitive norms, (ii) demands for unnecessarily painful treatment of innocent others, (iii) justified justice restoration toward wrongdoers, or (iv) compassion and burden relief? **Self-directed suffering deservingness (SSD) -> moralized hardship (MH) -> interpersonal suffering norms (ISN) -> avoidable suffering imposition (OSI)** is one *untested candidate path*, not a law.

Compare rival pathways: trauma/adversity -> empathy and help; perceived injustice -> justified restitution; moral conviction -> punitive or compassionate outcomes; intolerance of uncertainty -> threat expectation **without** deservingness; religious delegation of punishment -> less human punishment. For every choice outcome distinguish innocent target vs wrongdoer, punishment vs restitution/help, proportional obligation vs avoidable suffering, anger vs aggression and facts vs values.

## Exactly six distinct manuscripts and explicit classification

| ID | Working paper | **Classification** | No new human studies | Specific research contribution |
| --- | --- | --- | --- | --- |
| M01 | [Deserved Suffering and Imposed Hardship](01_core_model/README.md) | **NON-EMPIRICAL: integrative psychological theory** | Yes | Competing causal maps, boundary conditions, target culpability and falsification |
| M02 | [Fear of Happiness, Future Anxiety and Suffering](02_future_anxiety/README.md) | **NON-EMPIRICAL: critical synthesis + executable toy in-silico benchmark (not validated)** | Yes | Separate future-threat expectancy, fear of happiness and moral desert; simulated identifiability |
| M03 | [Moral and Religious Pathways to Punishment and Care](03_morality_religiosity/README.md) | **NON-EMPIRICAL: structured scoping synthesis (planned)** | Yes | Punitive/compassionate content, distinct moral/religious convictions, delegation to divine agency |
| M04 | [Fact Correction and Defensive Moral Conviction](04_defensive_beliefs/README.md) | **EMPIRICAL, SECONDARY ONLY (conditional): quantitative synthesis of published data** | Yes | Outcome-separated meta-analytic contrasts of accuracy, norm attitudes, anger and behavioral outcomes |
| M05 | [Neurocognitive Evidence and Inference Limits](05_neurocognitive/README.md) | **NON-EMPIRICAL: critical neuroscience synthesis** | Yes | Threat/morality/religion network overlaps, task differences, reverse-inference barriers |
| M06 | [Punishment versus Compassion in Social Dynamics](06_dyadic_dynamics/README.md) | **NON-EMPIRICAL: computational preliminary policy simulation (full agent-based model planned)** | Yes | Role-specific conflict, helping, justice restoration and punitive norm transfer via simulation |

**EMPIRICAL M04 is a *plan*, not a completed empirical paper.** A numerical meta-analysis is not guaranteed: use preregistration, verified comparable effect sizes, explicit eligibility, heterogeneity and dependence handling. If unsuitable, change M04 to NON-EMPIRICAL systematic qualitative synthesis and remove all claims of a completed meta-analysis. In-silico numerical simulations in M02/M06 produce *model-generated* predictions, not human empirical observations.

## Revised specific research questions and non-overlap

**M01:** Under what assumptions could personal deservingness ever generalize toward people who have done nothing wrong? Compare rival DAGs, not just one chain. The theoretical novelty must be established against research on retribution, deterrence, TIV and shared suffering.

**M02:** Can subjective fear of future loss or happiness explain avoidable self-cost preferences without assuming moral self-punishment? Formalize at least three observationally competing generative mechanisms.

**M03:** Are punitive moral interpretation, general religiosity, compassion, and belief in supernatural responsibility for sanctioning separable? Explain counterintuitive association: believing God punishes may reduce one's own willingness to punish.

**M04:** Why can corrected factual beliefs coexist with unchanged moral values? Does measuring actual aggression versus anger change conclusions about reactance and correction? Use published experiments and **no participant recruitment**.

**M05:** What does overlap between neural systems for threat, religious cognition and moral evaluation actually establish? Test logical sufficiency of neural interpretations and mark unsupported causal leaps.

**M06:** When can compassion increase helping the victim *and* punishing the transgressor? Use agent simulations with target culpability, responsibility, fairness, severity, alternative restitution and power.

## Chosen journal destinations (2026-10-08)

Detailed [publisher-backed rationale, backup choices and submission gates](../docs/JOURNAL_TARGETS_2026-10-08.md). These are **planning targets, not editorial approval or current submission readiness**.

| ID | Primary target | Alternative target |
| --- | --- | --- |
| M01 | [New Ideas in Psychology](https://shop.elsevier.com/journals/new-ideas-in-psychology/0732-118X) | [Theory & Psychology](https://journals.sagepub.com/author-instructions/tap) |
| M02 | [Journal of Mathematical Psychology](https://shop.elsevier.com/journals/journal-of-mathematical-psychology/0022-2496) | [Computational Brain & Behavior](https://link.springer.com/journal/42113/aims-and-scope) |
| M03 | [Psychology of Religion and Spirituality](https://www.apa.org/pubs/journals/rel) | [The International Journal for the Psychology of Religion](https://www.tandfonline.com/journals/hjpr20/about-this-journal) |
| M04 | [Human Communication Research](https://academic.oup.com/hcr/pages/General_Instructions) | [Communication Monographs](https://www.tandfonline.com/journals/rcmm20/about-this-journal) |
| M05 | [Neuroscience & Biobehavioral Reviews](https://shop.elsevier.com/journals/neuroscience-and-biobehavioral-reviews/0149-7634) | [Brain and Cognition](https://shop.elsevier.com/journals/brain-and-cognition/0278-2626) |
| M06 | [Journal of Artificial Societies and Social Simulation](https://www.jasss.org/) | [Journal of Computational Social Science](https://link.springer.com/journal/42001/aims-and-scope) |

The machine-readable canonical fields are recorded in `../PROJECT_STATE.yaml`. In particular, M04 depends on feasibility of an actual comparable-effect meta-analysis, M05 may require consolidation into M01 if its neural review is not independent, and M02/M06 need robust computational contributions beyond the present toy benchmarks.

## Main literature findings that forced revisions

- **Suffering -> empathy/help:** Lim & DeSteno (2016), Bastian et al. (2014).
- **Compassion can increase punishment of an offender:** Pfattheicher et al. (2019), contrasting with Weng et al. (2015) on helping.
- **Religion can decrease self-performed punishment via delegated sanction responsibility:** Laurin et al. (2012), notwithstanding other associations. Moral and religious conviction are empirically distinguishable (Skitka et al., 2018).
- **Religiosity meta-analysis:** Kelly et al. (2024) r=.13 for prosociality overall, stronger self-report than behavioral measurement.
- **Factual correction commonly improves accuracy; normative downstream effects are weaker:** Porter & Wood (2024). Suspected backfire can depend on test-retest reliability (Swire-Thompson et al., 2022).
- **Fear of happiness is an established separate research construct:** Joshanloo & Weijers (2014).
- **Neuroimaging is distributed and task-specific:** Garrigan et al. (2016) and Wen et al. (2024); co-activation does not infer an unconscious motive.

[Critical literature review and evidence matrix](../docs/LITERATURE_REVIEW_2026-10-08.md) · [SciSpace search log and formal upgrade protocol](../docs/SEARCH_LOG_2026-10-08.md) · [Original conceptual scope, retained as historical starting point](../docs/ARTICLE_SCOPE.md)

## Zweryfikowane statystyki z literatury (2026-10-08)

[Przegląd FoH i lęku](../docs/statistics/FOH_ANXIETY_DEEP_DIVE.md) · [Statystyki M01–M06](../docs/statistics/STATISTICS_BY_MANUSCRIPT.md) · [45 rekordów CSV](../docs/statistics/EVIDENCE_STATISTICS.csv).

**Korekta nowości:** Wang et al. (2023; 5 badań, N=1107) już analizują przenoszenie krzywdy na niewinne osoby w ramach kompensacji moralnej. M01 musi wykazać odrębność *self-directed deservingness* i norm cierpienia ponad ten mechanizm. M02 nie może deklarować efektu przyczynowego FoH na lęk na podstawie korelacji (r=.33–.38). Metaanaliza Collins i Coster pozostaje preprintem o wysokiej heterogeniczności (I²>97%) i nieistotnym wyniku po korekcie małych prób.

## Research governance, evidence and protocols

- [Research artifact matrix](../docs/research_quality_readme.md)
- [Manuscript-specific draft protocols](../protocols/README.md)
- [Unique primary claim ownership](publication_matrix.yaml)
- [Claim and evidence provenance](../research/README.md)
- [Release checklist](../docs/publication_release_checklist.md)

All six protocols are DRAFT and NOT externally registered. M03–M05 review/extraction datasets remain empty templates. Existing M02/M06 model outputs are synthetic only; ledger IDs are not proof of human validity.

## APA 7 and evidence integrity

The full manuscripts live in distinct folders. Every heading remains in a separate `sections/*.tex` source, included from `main.tex`. Shared DOI-tracked BibLaTeX references live in [references.bib](references.bib), built using `apa7` and `biblatex` (APA style).

**Status gate:** critical targeted review ≠ complete PRISMA systematic review. Theory ≠ observed finding. Synthetic-agent output ≠ human evidence. Meta-analysis requires actual effect extraction. No newly induced pain or aggressive interaction is justified by these concepts.

### Priority plan without new participants

1. M01 conceptual theory and terminological audit.
2. M03 replicable scoping review of religion/morality content; eligibility and screening transparency.
3. M02 computational alternative-model formalization using synthetic data.
4. M04 assess feasibility of a secondary-only meta-analysis; preregister and execute if data are comparable.
5. M05 integrate published neuroimaging meta-analyses and identify *non-inferences*.
6. M06 preregister simulation rules, parameter sensitivity and robustness against opposite outcomes.

## Anticipatory peer-review response (2026-10-08)

[Detailed critique, manuscript edits, publication separation and go/no-go decisions](../docs/REVIEWER_READINESS_2026-10-08.md).

**Editorial recommendation:** do not assume that six outlines equal six sufficiently independent publishable papers. Advance M01, M02 and M06 as the primary complementary line; proceed with M03, M04 and M05 only after the documented novelty and evidence gates. M04 may need to become an independent communication-science paper if no hardship-norm correction contrasts are extractable.

## Executable prototyping milestone

A first [standard-library Python research package](../simulations/README.md) now implements M02 rival utilities and M06 nontrivial policy baselines. See the [clearly labeled synthetic report](../docs/SYNTHETIC_PROTOTYPE_REPORT_2026-10-08.md). These tests show internal implementation behavior under stipulated parameters; M06 additionally includes a synchronous ring/complete-network toy model with neighborhood observation of previous actions; it is not an empirically calibrated multi-agent social simulation. Neither manuscript is supported by newly observed human evidence.

## Deliverables and acceptance criteria

- [x] Six separated LaTeX projects with independent chapter files.
- [x] Critical SciSpace/PubMed evidence map with contradictory findings and methodological caveats.
- [x] Types explicitly assigned; human-study plans replaced or deferred.
- [ ] Complete reproducible database search (strings, dates, filters, deduplication, screening, full-text review).
- [ ] Validate every bibliography entry against official metadata before submission; resolve corrigenda.
- [ ] Finish publication-length original prose and conceptual graphics.
- [ ] Run and validate model simulations in M02/M06; do not invent numerical outcomes.
- [ ] Establish extractable studies for M04, then register a transparent quantitative synthesis.
- [ ] Independent substantive peer review to ensure distinctive contributions and prevent salami slicing.

**No completed new studies or meta-analysis results are represented by the current LaTeX outlines.**
