# MSC-PAIN-P06 | From Punishment to Care: Agent-Based Dynamics of Suffering Norms, Justice, and Compassion

**Tytuł katalogowy:** Model agentowy karania i współczucia w sieciach społecznych

**Właściciel naukowy i autor szkicu:** Mateusz Pomianek.

**Etap katalogowy:** SYNTHETIC_ONLY. **Rodzaj:** MANUSCRIPT.


**Publication classification:** **NON-EMPIRICAL — exploratory computational agent-based modeling**.  
**Current stage:** Exploratory policy-grid and networked-agent prototype with draft ODD; complete robustness analysis pending. Not submitted.  
**Human participant recruitment:** **NO**.  
**New human empirical results in this paper:** **NONE**.

## Target journal and submission gate

**Primary:** [Journal of Artificial Societies and Social Simulation](https://www.jasss.org/).  
**Alternative:** [Journal of Computational Social Science](https://link.springer.com/journal/42001/aims-and-scope).  
**Article format:** Computational social simulation / original agent-based modelling research.  
**Status:** target_selected_not_submitted; no submission has been made.

**Rationale:** JASSS specifically focuses on social processes investigated via simulation. The paper must explain when punitive transfer and compassionate/social-restorative pathways emerge under shared competing-agent environments, not merely illustrate chosen reward functions.

**Submission gate:** Document model using ODD (Overview, Design concepts, Details); supply fully reproducible multi-agent code, substantive baselines, parameter recovery/equivalence, multi-seed uncertainty, alternative interaction networks, ablations and social relevance. Compare against established generalized compensation and avoid treating hard-coded social contagion as a finding.

Historical P01–P06 [journal selection and publisher sources](../MSC-PAIN-P01/all_pain_manuscripts/docs/JOURNAL_TARGETS_2026-10-08.md). The target does not signify editorial approval or submission readiness.

## Protocol and scientific traceability

- [M06 manuscript-specific draft protocol](protocol.yaml)
- [Evidence and claim ownership registry](../MSC-PAIN-P01/all_pain_manuscripts/research/claim_ledger.yaml)
- [Research governance and publication gates](../MSC-PAIN-P01/all_pain_manuscripts/docs/research_quality_readme.md)
- [Paper submission checklist](../MSC-PAIN-P01/all_pain_manuscripts/docs/publication_release_checklist.md)

The protocol is not externally preregistered and the article is not submission-ready.

## Unique research question

Can one parsimonious agent model reproduce both punishment of offenders and compassionate protection of innocents without assuming that suffering causes aggression?

## Revised methods

Transparent in-silico agent-based model, parameter sweeps, ablations, sensitivity and model comparison; no new dyad recruitment.

## Novelty and boundaries

In-silico patterns alone do not establish behavioral mechanisms in humans; compassion may sometimes increase offender punishment.

See [comprehensive critical evidence map](../MSC-PAIN-P01/all_pain_manuscripts/docs/LITERATURE_REVIEW_2026-10-08.md), [portfolio](../MSC-PAIN-P01/PROGRAM.md), [LaTeX entrypoint](main.tex), [six separate TeX sections](sections/), and [shared bibliography](../references.bib).

**Approval criterion:** Verify all referenced sources and distinguish established findings from candidate models. A manuscript draft or numerical synthetic experiment must never be described as real-world empirical confirmation.

## Executable preliminary prototype

- [Six rival policy baselines, reproducible code and tests](../MSC-PAIN-P01/all_pain_manuscripts/simulations/README.md)
- [Synthetic diagnostic results](../MSC-PAIN-P01/all_pain_manuscripts/docs/SYNTHETIC_PROTOTYPE_REPORT_2026-10-08.md)

**Scope limitation:** a deterministic-seed synchronous networked-agent toy has now been added, with separate states per synthetic agent and observations of neighbors' previous actions. Interpersonal parameters, agent roles and networks are stipulated, not independently calibrated; this is not evidence about real dyads.

## Aktualny stan (2026-12-05)

Prototyp sześciu polityk, 32 konteksty, sieć 12 agentów i 40 rund oraz roboczy ODD. Pełne ablacje i walidacja pozostają otwarte. Szczegółowe dowody i pozostałe kryteria: [ROADMAP](ROADMAP.md) i [karta badania](study.md). [Program P01–P10](../MSC-PAIN-P01/PROGRAM.md). [Czasopisma](journal-targets.md). [Zachowany PDF](MSC-PAIN-P06.pdf) jest migawką roboczą; jego zgodność z bieżącym LaTeX wymaga osobnego sprawdzenia. Izolowana kompilacja źródeł i testy manuskryptów w [CI PR #117](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) zakończyły się PASS; nie oznacza to ukończenia badania lub gotowości do zgłoszenia.
