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

Historical P01–P06 [journal selection and publisher sources](../MSC-PAIN-P01/all_pain_manuscripts/docs/JOURNAL_TARGETS_2026-10-08.md). The target does not signify editorial approval or submission readiness.

## Protocol and scientific traceability

- [M02 manuscript-specific draft protocol](protocol.yaml)
- [Evidence and claim ownership registry](../MSC-PAIN-P01/all_pain_manuscripts/research/claim_ledger.yaml)
- [Research governance and publication gates](../MSC-PAIN-P01/all_pain_manuscripts/docs/research_quality_readme.md)
- [Paper submission checklist](../MSC-PAIN-P01/all_pain_manuscripts/docs/publication_release_checklist.md)

The protocol is not externally preregistered and the article is not submission-ready.

## Unique research question

Can fear of losing happiness or uncertainty avoidance mimic what appears to be moral self-punishment?

## Revised methods

Focused critical synthesis and reproducible comparison of mathematical choice models on synthetic examples; no new human data.

## Novelty and boundaries

Do not present a simulation as confirmation of a psychological mechanism; examine cultural variance in aversion to happiness.

See [comprehensive critical evidence map](../MSC-PAIN-P01/all_pain_manuscripts/docs/LITERATURE_REVIEW_2026-10-08.md), [portfolio](../MSC-PAIN-P01/PROGRAM.md), [LaTeX entrypoint](main.tex), [six separate TeX sections](sections/), and [shared bibliography](../references.bib).

**Approval criterion:** Verify all referenced sources and distinguish established findings from candidate models. A manuscript draft or numerical synthetic experiment must never be described as real-world empirical confirmation.

## Reproducible computational prototype

- [Competing choice models and unit tests](../MSC-PAIN-P01/all_pain_manuscripts/simulations/README.md)
- [Synthetic, non-human benchmark report](../MSC-PAIN-P01/all_pain_manuscripts/docs/SYNTHETIC_PROTOTYPE_REPORT_2026-10-08.md)
- [Deterministic design-rank and observational-equivalence audit (2026-10-10)](../MSC-PAIN-P01/all_pain_manuscripts/docs/M02_AUDIT_NOTE_2026-10-10.md)
- [Executable audit source](../MSC-PAIN-P01/all_pain_manuscripts/simulations/m02_identifiability_audit.py)

This is an executable model-identifiability control, not validation of psychological causation. The [2026-10-19 stress audit](../MSC-PAIN-P01/all_pain_manuscripts/docs/M02_COVARIATE_STRESS_2026-10-19.md) reports six temperature values on a finite grid, 1728 fits, a mixture generator, correlated measurement error and byte-identical historical replay. It does not establish continuous-parameter identification or interval coverage.

## Weryfikacja liczbowa

- [Przegląd FoH, lęku i nietolerancji niepewności](../MSC-PAIN-P01/all_pain_manuscripts/docs/statistics/FOH_ANXIETY_DEEP_DIVE.md)
- [Dane źródłowe do sześciu manuskryptów](../MSC-PAIN-P01/all_pain_manuscripts/docs/statistics/EVIDENCE_STATISTICS.csv)

**Ostrożność:** FoH ≠ niezasługiwanie na szczęście; korelacje przekrojowe nie ustalają kierunku. Wynik g=.999 pochodzi z preprintu, I²=97.13%, po korekcie efektów małych prób nieistotny. Nastolatkowie w Kock et al. (2023) nie wykazali niezależnej prospektywnej predykcji depresji.

## Aktualny stan (2026-12-05)

Zachowano eksploracyjne wyniki modelowania: ledger 2304 wierszy i audyt stresowy 1728 dopasowań. Brak pełnego zamrożenia i ludzkiej walidacji. Szczegółowe dowody i pozostałe kryteria: [ROADMAP](ROADMAP.md) i [karta badania](study.md). [Program P01–P10](../MSC-PAIN-P01/PROGRAM.md). [Czasopisma](journal-targets.md). [Zachowany PDF](MSC-PAIN-P02.pdf) jest migawką roboczą; jego zgodność z bieżącym LaTeX wymaga osobnego sprawdzenia. Izolowana kompilacja źródeł i testy manuskryptów w [CI PR #117](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) zakończyły się PASS; nie oznacza to ukończenia badania lub gotowości do zgłoszenia.
