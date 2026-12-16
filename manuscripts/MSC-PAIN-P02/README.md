# MSC-PAIN-P02 | Fear of Happiness, Anticipatory Anxiety, and Deserved Suffering: Competing Models of Avoidable Self-Cost

**Tytuł katalogowy:** Lęk przed szczęściem, przyszłością i unikanie osobistego kosztu

**Właściciel naukowy i autor szkicu:** Mateusz Pomianek.

**Etap katalogowy:** SYNTHETIC_ONLY. **Rodzaj:** MANUSCRIPT.


**Publication classification:** **NON-EMPIRICAL — critical theoretical synthesis and exploratory in-silico modeling**.  
**Current stage:** Executable exploratory simulations, multiseed recovery and covariate stress audit; full model freeze and independent reproduction pending. Not submitted.  
**Human participant recruitment:** **NO**.  
**New human empirical results in this paper:** **NONE**.

## Target journal and submission gate

**Primary:** [Journal of Mathematical Psychology](https://shop.elsevier.com/journals/journal-of-mathematical-psychology/0022-2496).  
**Alternative:** [Computational Brain & Behavior](https://link.springer.com/journal/42113/aims-and-scope).  
**Article format:** Formal mathematical / computational psychology article.  
**Status:** target_selected_not_submitted; no submission has been made.

**Rationale:** Explicit focus on formal psychological models, quantitative predictions, and rigorous theoretical/methodological advances. Identifiability and observational equivalence across four choice mechanisms are the real paper, not generic correlations between FoH and anxiety.

**Submission gate:** Reuse the executed finite-grid recovery and stress analyses (temperature, utility-scale nonidentifiability, correlated cue error and out-of-family mixture). Remaining gates: justified normalization, necessary broader sensitivity and uncertainty-interval coverage, clear novelty, complete reporting and reproducibility on the release revision. Never describe programmatic recovery as human validation.

Historical P01–P06 [journal selection and publisher sources](../../docs/arc-pain/legacy/docs/JOURNAL_TARGETS_2026-10-08.md). The target does not signify editorial approval or submission readiness.

## Protocol and scientific traceability

- [M02 manuscript-specific draft protocol](protocol.yaml)
- [Evidence and claim ownership registry](../../docs/arc-pain/legacy/research/claim_ledger.yaml)
- [Research governance and publication gates](../../docs/arc-pain/legacy/docs/research_quality_readme.md)
- [Paper submission checklist](../../docs/arc-pain/legacy/docs/publication_release_checklist.md)

The protocol is not externally preregistered and the article is not submission-ready.

## Unique research question

Can fear of losing happiness or uncertainty avoidance mimic what appears to be moral self-punishment?

## Revised methods

Focused critical synthesis and reproducible comparison of mathematical choice models on synthetic examples; no new human data.

## Novelty and boundaries

Do not present a simulation as confirmation of a psychological mechanism; examine cultural variance in aversion to happiness.

See [comprehensive critical evidence map](../../docs/arc-pain/legacy/docs/LITERATURE_REVIEW_2026-10-08.md), [portfolio](../../docs/arc-pain/PROGRAM.md), [LaTeX entrypoint](main.tex), [six separate TeX sections](sections/), and [shared bibliography](../references.bib).

**Approval criterion:** Verify all referenced sources and distinguish established findings from candidate models. A manuscript draft or numerical synthetic experiment must never be described as real-world empirical confirmation.

## Reproducible computational prototype

- [Competing choice models and unit tests](../../docs/arc-pain/legacy/simulations/README.md)
- [Synthetic, non-human benchmark report](../../docs/arc-pain/legacy/docs/SYNTHETIC_PROTOTYPE_REPORT_2026-10-08.md)
- [Deterministic design-rank and observational-equivalence audit (2026-10-10)](../../docs/arc-pain/legacy/docs/M02_AUDIT_NOTE_2026-10-10.md)
- [Executable audit source](../../docs/arc-pain/legacy/simulations/m02_identifiability_audit.py)

This is an executable model-identifiability control, not validation of psychological causation. The [2026-10-19 stress audit](../../docs/arc-pain/legacy/docs/M02_COVARIATE_STRESS_2026-10-19.md) reports six temperature values on a finite grid, 1728 fits, a mixture generator, correlated measurement error and byte-identical historical replay. It does not establish continuous-parameter identification or interval coverage.

## Weryfikacja liczbowa

- [Przegląd FoH, lęku i nietolerancji niepewności](../../docs/arc-pain/legacy/docs/statistics/FOH_ANXIETY_DEEP_DIVE.md)
- [Dane źródłowe do sześciu manuskryptów](../../docs/arc-pain/legacy/docs/statistics/EVIDENCE_STATISTICS.csv)

**Ostrożność:** FoH ≠ niezasługiwanie na szczęście; korelacje przekrojowe nie ustalają kierunku. Wynik g=.999 pochodzi z preprintu, I²=97.13%, po korekcie efektów małych prób nieistotny. Nastolatkowie w Kock et al. (2023) nie wykazali niezależnej prospektywnej predykcji depresji.

## Shared research resources

The [canonical resource register](../../docs/arc-pain/resource-register.csv) specifies the role, source and provenance of each linked resource. Links provide context or technical traceability, not new empirical results. See the [programme contribution boundaries](../../docs/arc-pain/PROGRAM.md#granice-wkładów-i-przepływ-wiedzy).

- [Programme and contribution boundaries](../../docs/arc-pain/PROGRAM.md) (`PAIN-R001`).
- [Design-rank and identifiability audit](../../docs/arc-pain/legacy/docs/M02_AUDIT_NOTE_2026-10-10.md) (`PAIN-R029`).
- [Covariate stress audit](../../docs/arc-pain/legacy/docs/M02_COVARIATE_STRESS_2026-10-19.md) (`PAIN-R030`).
- [Multiseed recovery report](../../docs/arc-pain/legacy/docs/M02_MULTISEED_RECOVERY_2026-10-12.md) (`PAIN-R031`).
- [Profiled rival audit](../../docs/arc-pain/legacy/docs/M02_PROFILED_RIVAL_AUDIT_2026-10-11.md) (`PAIN-R032`).
- [Exploratory synthetic prototype report](../../docs/arc-pain/legacy/docs/SYNTHETIC_PROTOTYPE_REPORT_2026-10-08.md) (`PAIN-R049`).
- [Historical source statistics](../../docs/arc-pain/legacy/docs/statistics/EVIDENCE_STATISTICS.csv) (`PAIN-R060`).
- [Fear of happiness, anxiety and uncertainty](../../docs/arc-pain/legacy/docs/statistics/FOH_ANXIETY_DEEP_DIVE.md) (`PAIN-R061`).
- [Construct and outcome glossary](../../docs/arc-pain/legacy/docs/terminology_glossary.md) (`PAIN-R063`).
- [Legacy claim ledger](../../docs/arc-pain/legacy/research/claim_ledger.yaml) (`PAIN-R069`).
- [Legacy evidence registry](../../docs/arc-pain/legacy/research/evidence_registry.yaml) (`PAIN-R075`).
- [Deterministic baseline verification](../../docs/arc-pain/legacy/scripts/verify_synthetic_baselines.py) (`PAIN-R090`).
- [Synthetic reproducibility package](../../docs/arc-pain/legacy/simulations/README.md) (`PAIN-R091`).
- [Choice model source](../../docs/arc-pain/legacy/simulations/arc_pain/choice_models.py) (`PAIN-R094`).
- [Covariate stress generator](../../docs/arc-pain/legacy/simulations/m02_covariate_stress.py) (`PAIN-R095`).
- [Identifiability audit code](../../docs/arc-pain/legacy/simulations/m02_identifiability_audit.py) (`PAIN-R096`).
- [Multiseed recovery code](../../docs/arc-pain/legacy/simulations/m02_multiseed_recovery.py) (`PAIN-R097`).
- [Profiled rival code](../../docs/arc-pain/legacy/simulations/m02_profiled_rival_audit.py) (`PAIN-R098`).
- [Multiseed recovery ledger (synthetic)](../../docs/arc-pain/legacy/simulations/results/m02_multiseed_ledger.csv) (`PAIN-R100`).
- [Multiseed recovery summary (synthetic)](../../docs/arc-pain/legacy/simulations/results/m02_multiseed_summary.json) (`PAIN-R101`).
- [Stress-run provenance manifest](../../docs/arc-pain/legacy/simulations/results/m02_stress/manifest.json) (`PAIN-R108`).
- [Stress-run summary (synthetic)](../../docs/arc-pain/legacy/simulations/results/m02_stress/summary.json) (`PAIN-R109`).
- [P01 theory and construct distinctions](../MSC-PAIN-P01/study.md) (`PAIN-R117`).
- [P02 historical choice-study option](ONLINE_CHOICE_STUDY_OPTION.md) (`PAIN-R118`).
- [P07 prospective choice experiment](../MSC-PAIN-P07/study.md) (`PAIN-R126`).

## Aktualny stan (2026-12-05)

Zachowano eksploracyjne wyniki modelowania: ledger 2304 wierszy i audyt stresowy 1728 dopasowań. Brak pełnego zamrożenia i ludzkiej walidacji. Szczegółowe dowody i pozostałe kryteria: [ROADMAP](ROADMAP.md) i [karta badania](study.md). [Program P01–P10](../../docs/arc-pain/PROGRAM.md). [Czasopisma](journal-targets.md). [Zachowany PDF](MSC-PAIN-P02.pdf) jest migawką roboczą; jego zgodność z bieżącym LaTeX wymaga osobnego sprawdzenia. Izolowana kompilacja źródeł i testy manuskryptów w [CI PR #117](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) zakończyły się PASS; nie oznacza to ukończenia badania lub gotowości do zgłoszenia.
