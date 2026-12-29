# Kontekst literaturowy, czasopisma, zadania i kryteria odbioru

Część 2 z 2: [dokument główny](PROGRAM.md). Zachowano oryginalną treść tej części.

## Historyczne cele czasopism P01–P06 (2026-10-08)

Detailed [publisher-backed rationale, backup choices and submission gates](legacy/docs/JOURNAL_TARGETS_2026-10-08.md). These are **planning targets, not editorial approval or current submission readiness**.

| ID | Primary target | Alternative target |
| --- | --- | --- |
| M01 | [New Ideas in Psychology](https://shop.elsevier.com/journals/new-ideas-in-psychology/0732-118X) | [Theory & Psychology](https://journals.sagepub.com/author-instructions/tap) |
| M02 | [Journal of Mathematical Psychology](https://shop.elsevier.com/journals/journal-of-mathematical-psychology/0022-2496) | [Computational Brain & Behavior](https://link.springer.com/journal/42113/aims-and-scope) |
| M03 | [Psychology of Religion and Spirituality](https://www.apa.org/pubs/journals/rel) | [The International Journal for the Psychology of Religion](https://www.tandfonline.com/journals/hjpr20/about-this-journal) |
| M04 | [Human Communication Research](https://academic.oup.com/hcr/pages/General_Instructions) | [Communication Monographs](https://www.tandfonline.com/journals/rcmm20/about-this-journal) |
| M05 | [Neuroscience & Biobehavioral Reviews](https://shop.elsevier.com/journals/neuroscience-and-biobehavioral-reviews/0149-7634) | [Brain and Cognition](https://shop.elsevier.com/journals/brain-and-cognition/0278-2626) |
| M06 | [Journal of Artificial Societies and Social Simulation](https://www.jasss.org/) | [Journal of Computational Social Science](https://link.springer.com/journal/42001/aims-and-scope) |

The historical machine-readable P01–P06 fields are recorded in [the scoped legacy state](legacy/PROJECT_STATE.yaml). Current per-paper metadata and journal plans are in `article.yaml` in each paper folder (metadata, study, publication). In particular, M04 depends on feasibility of an actual comparable-effect meta-analysis, M05 may require consolidation into M01 if its neural review is not independent, and M02/M06 need robust computational contributions beyond the present toy benchmarks.

## Main literature findings that forced revisions

- **Suffering -> empathy/help:** Lim & DeSteno (2016), Bastian et al. (2014).
- **Compassion can increase punishment of an offender:** Pfattheicher et al. (2019), contrasting with Weng et al. (2015) on helping.
- **Religion can decrease self-performed punishment via delegated sanction responsibility:** Laurin et al. (2012), notwithstanding other associations. Moral and religious conviction are empirically distinguishable (Skitka et al., 2018).
- **Religiosity meta-analysis:** Kelly et al. (2024) r=.13 for prosociality overall, stronger self-report than behavioral measurement.
- **Factual correction commonly improves accuracy; normative downstream effects are weaker:** Porter & Wood (2024). Suspected backfire can depend on test-retest reliability (Swire-Thompson et al., 2022).
- **Fear of happiness is an established separate research construct:** Joshanloo & Weijers (2014).
- **Neuroimaging is distributed and task-specific:** Garrigan et al. (2016) and Wen et al. (2024); co-activation does not infer an unconscious motive.

[Critical literature review and evidence matrix](legacy/docs/LITERATURE_REVIEW_2026-10-08.md) · [SciSpace search log and formal upgrade protocol](legacy/docs/SEARCH_LOG_2026-10-08.md) · [Original conceptual scope, retained as historical starting point](legacy/docs/ARTICLE_SCOPE.md)

## Zweryfikowane statystyki z literatury (2026-10-08)

[Przegląd FoH i lęku](legacy/docs/statistics/FOH_ANXIETY_DEEP_DIVE.md) · [Statystyki M01–M06](legacy/docs/statistics/STATISTICS_BY_MANUSCRIPT.md) · [45 rekordów CSV](legacy/docs/statistics/EVIDENCE_STATISTICS.csv).

**Korekta nowości:** Wang et al. (2023; 5 badań, N=1107) już analizują przenoszenie krzywdy na niewinne osoby w ramach kompensacji moralnej. M01 musi wykazać odrębność *self-directed deservingness* i norm cierpienia ponad ten mechanizm. M02 nie może deklarować efektu przyczynowego FoH na lęk na podstawie korelacji (r=.33–.38). Metaanaliza Collins i Coster pozostaje preprintem o wysokiej heterogeniczności (I²>97%) i nieistotnym wyniku po korekcie małych prób.

## Research governance, evidence and protocols

- [Research artifact matrix](legacy/docs/research_quality_readme.md)
- [P01–P06 draft protocols](legacy/protocols/README.md)
- [Historical P01–P06 claim ownership](legacy/manuscripts/publication_matrix.yaml)
- [Claim and evidence provenance](legacy/research/README.md)
- [Release checklist](legacy/docs/publication_release_checklist.md)

P01–P06 protocols remain DRAFT and NOT externally registered. P03 has targeted provisional extractions; full screening remains open. P04 and P05 extraction/synthesis gates remain open. P07 has a draft preregistration; P08–P10 require protocol development and approval. Existing M02/M06 model outputs are synthetic only; ledger IDs are not proof of human validity.

## APA 7 and evidence integrity

The full manuscripts live in distinct folders. P01–P06 use separate LaTeX section sources; P07–P10 retain their own manuscript layouts. Shared DOI-tracked BibLaTeX references live in [references.bib](../../manuscripts/references.bib), built using `apa7` and `biblatex` (APA style).

**Status gate:** critical targeted review ≠ complete PRISMA systematic review. Theory ≠ observed finding. Synthetic-agent output ≠ human evidence. Meta-analysis requires actual effect extraction. No newly induced pain or aggressive interaction is justified by these concepts.

### Aktualne zadania P01–P06 bez rekrutacji

1. P01: odbiór istniejącej teorii, niezależna nowość i pozostałe pełne teksty.
2. P02: odbiór wykonanych audytów i normalizacji, tylko brakujące kontrole oraz reprodukcja wydaniowa.
3. P03: formalne wyszukiwanie i selekcja, wykorzystanie wykonanych ekstrakcji.
4. P04: synteza jakościowa zgodnie z decyzją 2026-12-13; ocena wykonalności sparowanych efektów i ewentualna synteza ilościowa wyłącznie po GO.
5. P05: wypełnienie macierzy dowodowej i odbiór krytycznej syntezy.
6. P06: wykorzystanie istniejącej siatki polityk i prototypu; ODD, brakujące ablacje i odporność.

### Prospektywne plany P07–P10 (bez autoryzacji wykonania)

- P07: rozliczenie symulacji mocy, warunki REVISE, zgody i pilotaż, następnie zamrożenie liczebności i rejestracja.
- P08: psychometryczna porównywalność, materiały i odrębny protokół przed GO.
- P09: ocena rozróżnialności polityk i wykonalności przed winietami.
- P10: korpus, prawa do materiałów, rubryka i niezależny klucz przed walidacją.

## Anticipatory peer-review response (2026-10-08)

[Detailed critique, manuscript edits, publication separation and go/no-go decisions](legacy/docs/REVIEWER_READINESS_2026-10-08.md).

**Historical editorial recommendation (P01–P06, 2026-10-08):** do not assume that six outlines equal six sufficiently independent publishable papers. The current ten-paper programme retains distinct novelty gates for every article. Advance M01, M02 and M06 as the primary complementary line; proceed with M03, M04 and M05 only after the documented novelty and evidence gates. M04 may need to become an independent communication-science paper if no hardship-norm correction contrasts are extractable.

## Executable prototyping milestone

A first [standard-library Python research package](legacy/simulations/README.md) now implements M02 rival utilities and M06 nontrivial policy baselines. See the [clearly labeled synthetic report](legacy/docs/SYNTHETIC_PROTOTYPE_REPORT_2026-10-08.md). These tests show internal implementation behavior under stipulated parameters; M06 additionally includes a synchronous ring/complete-network toy model with neighborhood observation of previous actions; it is not an empirically calibrated multi-agent social simulation. Neither manuscript is supported by newly observed human evidence.

## Deliverables and acceptance criteria

- [x] Ten separated LaTeX projects; P01–P06 retain separate section files.
- [x] Critical SciSpace/PubMed evidence map with contradictory findings and methodological caveats.
- [x] Types explicitly assigned; primary experimental plans belong to P07–P09 and methodological validation to P10.
- [ ] Complete reproducible database search (strings, dates, filters, deduplication, screening, full-text review).
- [ ] Validate every bibliography entry against official metadata before submission; resolve corrigenda.
- [ ] Finish publication-length original prose and conceptual graphics.
- [x] Executed exploratory P02 recovery/stress analyses and P06 policy-grid/network prototypes; preserved results and limitations.
- [ ] Complete only unresolved P02 normalization/coverage and P06 robustness gates, and independently verify release reproduction.
- [ ] Establish extractable studies for M04, then register a transparent quantitative synthesis.
- [ ] Independent substantive peer review to ensure distinctive contributions and prevent salami slicing.

**No completed new human studies or meta-analysis results are represented by the current LaTeX manuscripts.**
