# ARC-PAIN: program dziesięciu artykułów

**Aktualizacja organizacyjna:** 2026-12-16. **Stan historyczny opisany poniżej:** 2026-12-05. Właściciel naukowy: Mateusz Pomianek. Kanoniczny zakres P01–P10; starsza dokumentacja M01–M06 zachowuje proweniencję i odnosi się do podprogramu P01–P06. Brak nowych wyników ludzkich, ukończonej metaanalizy i autoryzacji rekrutacji.

## Układ zasobów

Ten plik jest kanonicznym indeksem dziesięciu artykułów P01–P10, niezależnym od P01. [Archiwum robocze P01–P06](legacy/README.md) zachowuje audyty, wspólne rejestry, procedury oraz wykonywalny kod i dane syntetyczne. Metody, statusy, protokoły i zadania poszczególnych artykułów pozostają w ich odrębnych katalogach `manuscripts/MSC-PAIN-Pxx/`. Bibliografia jest wspólna dla repozytorium. Nie ma drugiej kopii manuskryptów ani nowej kolejki zadań.

Bez zmian w danych, modelach, hipotezach, autorstwie i decyzjach naukowych. Historyczne ścieżki i identyfikatory w rejestrach dowodowych zachowano; rozwiązuje je [audyt ścieżek](legacy/scripts/audit_research.py). Wersje sprzed przeniesienia są dostępne w [migawce Git 3811bce](https://github.com/MatPomGit/arc-neuro/tree/3811bcee84951cb98197af4019de7bd72582c784). Z dawnego katalogu zachowano wszystkie 104 pozostałe pliki; jedyny identyczny duplikat to pełny tekst CC BY 4.0, dostępny w [głównej licencji repozytorium](../../LICENSES/CC-BY-4.0.txt). Testy obu współdzielonych zestawów pozostają w obowiązkowym CI; zob. [runbook](legacy/docs/runbook.md).

## Fundamental question

How can experience or expectation of suffering produce (i) self-punitive norms, (ii) demands for unnecessarily painful treatment of innocent others, (iii) justified justice restoration toward wrongdoers, or (iv) compassion and burden relief? **Self-directed suffering deservingness (SSD) -> moralized hardship (MH) -> interpersonal suffering norms (ISN) -> avoidable suffering imposition (OSI)** is one *untested candidate path*, not a law.

Compare rival pathways: trauma/adversity -> empathy and help; perceived injustice -> justified restitution; moral conviction -> punitive or compassionate outcomes; intolerance of uncertainty -> threat expectation **without** deservingness; religious delegation of punishment -> less human punishment. For every choice outcome distinguish innocent target vs wrongdoer, punishment vs restitution/help, proportional obligation vs avoidable suffering, anger vs aggression and facts vs values.

## Dziesięć artykułów i wyłączność wkładu

Stan odczytany po scaleniu [PR #117](https://github.com/MatPomGit/arc-neuro/pull/117), [main d43f2e3](https://github.com/MatPomGit/arc-neuro/commit/d43f2e3aef192fab60da59d99630e2cfd22632e6). CI HEAD i merge, w tym testy manuskryptów i kompilacja, PASS. P01/P02/P03/P06/P07 mają `research_state: active` z uwagi na rzeczywiście opracowane artefakty; nie oznacza to rozpoczęcia rekrutacji. P07 ma etap `protocol` (projekt, nie zarejestrowany protokół); P01–P06 `draft`, P08–P10 `concept`. P03: ACTIVE z częściową ekstrakcją. Każdy ROADMAP rozlicza konkretne dowody i pozostałe kryteria. Zachowane PDF-y wymagają odrębnego sprawdzenia zgodności ze źródłami.

| ID | Rodzaj | Własny wkład | Stan dowodów |
| --- | --- | --- | --- |
| [P01](../../manuscripts/MSC-PAIN-P01/study.md) | Integracyjna teoria | Taksonomia porównawcza ról, trybów działania i konkurencyjnych wyjaśnień; warunkowy model norm cierpienia | Szerszy szkic teoretyczny; audyt źródeł i odbiór naukowy otwarte |
| [P02](../../manuscripts/MSC-PAIN-P02/study.md) | Symulacja modeli wyboru | Identyfikowalność czterech generatorów i modelu zerowego | 2304 wiersze ledgeru, 1728 dopasowań stresowych; zamrożenie i pełna reprodukcja otwarte |
| [P03](../../manuscripts/MSC-PAIN-P03/study.md) | Przegląd zakresowy PCC | Religijność, treść norm, delegowanie sankcji i role celu | Częściowa ekstrakcja; formalne logi wyszukiwania i selekcji puste |
| [P04](../../manuscripts/MSC-PAIN-P04/study.md) | Warunkowa metaanaliza danych zastanych | Sparowane efekty korekty na fakty i normy | Protokół i pusty schemat ekstrakcji; wykonalność nierozstrzygnięta |
| [P05](../../manuscripts/MSC-PAIN-P05/study.md) | Krytyczna synteza neuronaukowa | Macierz kontrast × konstrukt, granice dowodów o mechanizmach P01 | Krytyczny szkic; macierz dowodowa pusta, bez nowych EEG/fMRI |
| [P06](../../manuscripts/MSC-PAIN-P06/study.md) | Symulacja agentowa | Dynamika sieci i rozróżnianie polityk sankcji, pomocy i naprawy | Sześć polityk, 32 konteksty, sieć 12 agentów/40 rund; odporność otwarta |
| [P07](../../manuscripts/MSC-PAIN-P07/study.md) | Planowany eksperyment wyboru | Interakcja koszt × obserwowalność, uśredniona po korzyści; 24 próby 2×2×2 | PROSPECTIVE / REVISE; projekt prerejestracji i 9000 replikacji mocy; N niezatwierdzone |
| [P08](../../manuscripts/MSC-PAIN-P08/study.md) | Planowany eksperyment korekty | Interakcja warunek × czas × rodzaj oceny | IDEA_REVIEW; przed GO |
| [P09](../../manuscripts/MSC-PAIN-P09/study.md) | Planowany eksperyment winietowy z etapem symulacyjnym | Kontrast intencji przy kontrolowanej szkodzie; możliwość naprawy | IDEA_REVIEW; przed GO |
| [P10](../../manuscripts/MSC-PAIN-P10/study.md) | Planowana walidacja metodologiczna | Różnica alf Krippendorffa dla dwóch instrukcji; trafność na przypadkach kontrolnych | IDEA_REVIEW; przed GO |

P01–P06 zachowują wcześniejsze protokoły i dowody. P07–P10 są pełnoprawnymi pozycjami programu, nie dodatkami do wcześniejszych publikacji. P07–P09 planują udział ludzi, P10 pracę z niezależnymi koderami; wszystkie wymagają właściwych decyzji, zgód i zamrożenia projektu. Nie ma autoryzacji rozpoczęcia rekrutacji. Nie wykazano jeszcze niezależnej nowości wszystkich publikacji.

### Granice wkładów i przepływ wiedzy

- P01 jest właścicielem taksonomii porównawczej oraz warunkowej teorii SSD/MH/ISN/OSI. P02, P03, P05 i P06 rozwijają odrębne komponenty; nie powtarzają jej jako własnego nowego modelu.
- P02 bada cztery generatory wyboru i model zerowy na danych syntetycznych. P07 przejmuje badanie kosztu, obserwowalności i korzyści; nie identyfikuje automatycznie czterech generatorów P02. Dawna opcja badania online P02 jest materiałem wejściowym P07, nie drugim protokołem rekrutacji. Niezbadane kontrasty generatorów pozostają przyszłą możliwością, nie rozszerzeniem P07.
- P03 syntetyzuje religijność i delegowanie sankcji na podstawie literatury; P09 bada intencję, szkodę i naprawę bez globalnych tez o religijności.
- P04 wykorzystuje wyłącznie wyniki opublikowanych badań. P08 przejmuje historyczną opcję eksperymentu online P04. Jeżeli metaanaliza jest niewykonalna, P04 przechodzi do jakościowej syntezy albo NO-GO, nie do duplikowania P08. P08 musi uzasadnić porównywalność skal, nie tylko jednakowy zakres.
- P05 syntetyzuje dowody neuronaukowe; P10 przejmuje formalną walidację rubryki audytu. Macierz P05 może pomóc zdefiniować rubrykę, ale nie jest niezależnym zbiorem walidacyjnym P10.
- P06 bada dynamikę syntetycznych sieci; P09 wykorzystuje reguły jako punkt odniesienia do kontrastów winietowych. Wstępne symulacje P09 są etapem wykonalności, nie powtórną publikacją wyników P06.
- Wspólne konstrukty i źródła należy cytować z identyfikacją właściciela, a ewentualne ponowne wykorzystanie danych i kodu jawnie dokumentować. Roadmapy są kanonicznym rejestrem zadań. Aktualizacja statusu PARTIAL odzwierciedla istniejący artefakt, nie decyzję GO ani ukończone badanie.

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

The historical machine-readable P01–P06 fields are recorded in [the scoped legacy state](legacy/PROJECT_STATE.yaml). Current per-paper metadata and journal plans: `paper.json`, `study.yaml`, `journal-targets.md` in each paper folder. In particular, M04 depends on feasibility of an actual comparable-effect meta-analysis, M05 may require consolidation into M01 if its neural review is not independent, and M02/M06 need robust computational contributions beyond the present toy benchmarks.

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
4. P04: ocena wykonalności sparowanych efektów; synteza ilościowa wyłącznie po GO.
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
