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

Historical P01–P06 [journal selection and publisher sources](../../docs/arc-pain/legacy/docs/JOURNAL_TARGETS_2026-10-08.md). The target does not signify editorial approval or submission readiness.

## Protocol and scientific traceability

- [M06 manuscript-specific draft protocol](protocol.yaml)
- [Evidence and claim ownership registry](../../docs/arc-pain/legacy/research/claim_ledger.yaml)
- [Research governance and publication gates](../../docs/arc-pain/legacy/docs/research_quality_readme.md)
- [Paper submission checklist](../../docs/arc-pain/legacy/docs/publication_release_checklist.md)

The protocol is not externally preregistered and the article is not submission-ready.

## Unique research question

Can one parsimonious agent model reproduce both punishment of offenders and compassionate protection of innocents without assuming that suffering causes aggression?

## Revised methods

Transparent in-silico agent-based model, parameter sweeps, ablations, sensitivity and model comparison; no new dyad recruitment.

## Novelty and boundaries

In-silico patterns alone do not establish behavioral mechanisms in humans; compassion may sometimes increase offender punishment.

See [comprehensive critical evidence map](../../docs/arc-pain/legacy/docs/LITERATURE_REVIEW_2026-10-08.md), [portfolio](../../docs/arc-pain/PROGRAM.md), [LaTeX entrypoint](main.tex), [six separate TeX sections](sections/), and [shared bibliography](../references.bib).

**Approval criterion:** Verify all referenced sources and distinguish established findings from candidate models. A manuscript draft or numerical synthetic experiment must never be described as real-world empirical confirmation.

## Executable preliminary prototype

- [Six rival policy baselines, reproducible code and tests](../../docs/arc-pain/legacy/simulations/README.md)
- [Synthetic diagnostic results](../../docs/arc-pain/legacy/docs/SYNTHETIC_PROTOTYPE_REPORT_2026-10-08.md)

**Scope limitation:** a deterministic-seed synchronous networked-agent toy has now been added, with separate states per synthetic agent and observations of neighbors' previous actions. Interpersonal parameters, agent roles and networks are stipulated, not independently calibrated; this is not evidence about real dyads.

## Shared research resources

The [canonical resource register](../../docs/arc-pain/resource-register.csv) specifies the role, source and provenance of each linked resource. Links provide context or technical traceability, not new empirical results. See the [programme contribution boundaries](../../docs/arc-pain/PROGRAM.md#granice-wkładów-i-przepływ-wiedzy).

- [Programme and contribution boundaries](../../docs/arc-pain/PROGRAM.md) (`PAIN-R001`).
- [Literature and evidence matrix](../../docs/arc-pain/legacy/docs/LITERATURE_REVIEW_2026-10-08_M04_M06_MATRIX.md) (`PAIN-R019`).
- [Exploratory synthetic prototype report](../../docs/arc-pain/legacy/docs/SYNTHETIC_PROTOTYPE_REPORT_2026-10-08.md) (`PAIN-R049`).
- [Reproducibility guidance](../../docs/arc-pain/legacy/docs/reproducibility.md) (`PAIN-R054`).
- [Construct and outcome glossary](../../docs/arc-pain/legacy/docs/terminology_glossary.md) (`PAIN-R063`).
- [Legacy claim ledger](../../docs/arc-pain/legacy/research/claim_ledger.yaml) (`PAIN-R069`).
- [Legacy evidence registry](../../docs/arc-pain/legacy/research/evidence_registry.yaml) (`PAIN-R075`).
- [Deterministic baseline verification](../../docs/arc-pain/legacy/scripts/verify_synthetic_baselines.py) (`PAIN-R090`).
- [Synthetic reproducibility package](../../docs/arc-pain/legacy/simulations/README.md) (`PAIN-R091`).
- [Agent policy model source](../../docs/arc-pain/legacy/simulations/arc_pain/agent_model.py) (`PAIN-R093`).
- [Policy-grid results (synthetic)](../../docs/arc-pain/legacy/simulations/results/m06_policy_grid.csv) (`PAIN-R110`).
- [Synthetic benchmark runner](../../docs/arc-pain/legacy/simulations/run_benchmarks.py) (`PAIN-R111`).
- [Choice/agent regression tests](../../docs/arc-pain/legacy/simulations/tests/test_models.py) (`PAIN-R116`).
- [P01 theory and construct distinctions](../MSC-PAIN-P01/study.md) (`PAIN-R117`).
- [P06 agent-model description (ODD)](ODD.md) (`PAIN-R125`).
- [P09 prospective vignette experiment](../MSC-PAIN-P09/study.md) (`PAIN-R128`).

## Aktualny stan (2026-12-05)

Prototyp sześciu polityk, 32 konteksty, sieć 12 agentów i 40 rund oraz roboczy ODD. Pełne ablacje i walidacja pozostają otwarte. Szczegółowe dowody i pozostałe kryteria: [ROADMAP](ROADMAP.md) i [karta badania](study.md). [Program P01–P10](../../docs/arc-pain/PROGRAM.md). [Czasopisma](journal-targets.md). [Zachowany PDF](MSC-PAIN-P06.pdf) jest migawką roboczą; jego zgodność z bieżącym LaTeX wymaga osobnego sprawdzenia. Izolowana kompilacja źródeł i testy manuskryptów w [CI PR #117](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) zakończyły się PASS; nie oznacza to ukończenia badania lub gotowości do zgłoszenia.
