# ARC-PAIN — wspólne zasoby P01–P06

**Zakres:** zachowana dokumentacja starszego podprogramu M01–M06 (= P01–P06), nie aktualna lista wszystkich artykułów. [Kanoniczny program P01–P10](../PROGRAM.md) uwzględnia P07–P10. Brak nowych uczestników odnosi się do P01–P06; plany P07–P10 pozostają prospektywne i wymagają zgód.

**Migawka historyczna z 09.10.2026:** M01 ma pełny szkic teoretyczny po wewnętrznych audytach. M02 i M06 mają prototypy symulacyjne; M03–M05 wymagają przeglądów lub oceny wykonalności. Żaden artykuł nie jest zgłoszony ani gotowy do wysłania.

**Zacznij tutaj:** [stan projektu](PROJECT_STATE.yaml) · [artykuły i TODO](../../../manuscripts/README.md) · [indeks dokumentacji](docs/README.md).

**Working title (APA 7):** *From Deserved Suffering to Imposed Suffering: A Psychological Model of Self-Punishment and Interpersonal Suffering Norms*

**Tytuł roboczy (PL):** *Od przekonania o zasługiwaniu na cierpienie do narzucania cierpienia innym: model psychologiczny samokarania i interpersonalnych norm cierpienia*.

## Cel

Projekt dotyczy hipotezy, że uwewnętrznione przekonanie „zasługuję na cierpienie” może współwystępować z (1) akceptacją cierpienia własnego i zachowaniami samokarzącymi oraz (2) przekonaniem, że inni również powinni ponosić koszty, doświadczać wyrzeczeń lub cierpieć. **Druga zależność pozostaje hipotezą wymagającą testów**; nie jest bezpośrednim, koniecznym następstwem pierwszej.

Przyjmujemy interdyscyplinarne ramy psychologii osobowości, poznania społecznego, psychologii moralności i psychologii relacji. Odróżniamy niejawne przekonania od świadomie deklarowanych poglądów, wyjaśnianie cierpienia od jego pochwalania oraz wymaganie wysiłku od wyrządzania szkody.

## Historyczny podprogram sześciu artykułów

**Po krytycznym przeglądzie literatury (08.10.2026): 5 prac nieempirycznych i 1 planowana empiryczna metaanaliza wyłącznie na danych zastanych. Bez rekrutacji nowych uczestników.**

- [Wyniki przeglądu SciSpace i korekta hipotez](docs/LITERATURE_REVIEW_2026-10-08.md)
- [Rejestr 12 zapytań SciSpace i protokół dalszej selekcji](docs/SEARCH_LOG_2026-10-08.md)

- [Mapa programu ARC-PAIN, dziesięć manuskryptów i status prac](../PROGRAM.md)
- [M01: rozbudowany pełny manuskrypt teoretyczny (LaTeX)](../../../manuscripts/MSC-PAIN-P01/main.tex), [dokumentacja literatury SciSpace](docs/M01_SCISPACE_LITERATURE_2026-10-08.md), [bramki gotowości](../../../manuscripts/MSC-PAIN-P01/READINESS.md)
- [Bibliografia APA 7 w BibLaTeX](../../../manuscripts/references.bib)

## Jakość i odtwarzalność badań

- [Mapa artefaktów naukowych i poziomy gotowości](docs/research_quality_readme.md)
- [Rejestr dowodów, twierdzeń, ryzyk, decyzji i odstępstw](research/README.md)
- [Rejestr weryfikacji DOI, sprostowań i zgodności źródeł z cytowanymi twierdzeniami](research/CITATION_AUDIT.md)
- [Sześć roboczych protokołów M01–M06](protocols/README.md)
- [Warunki ukończenia i zgłoszenia publikacji](docs/publication_release_checklist.md)
- [Zasady odtwarzalności i kontroli danych](docs/reproducibility.md)
- [Zasady przechowywania danych i rozróżnienia danych syntetycznych](data/README.md)
- [Ścieżka od źródła do wyniku, testy odtwarzalności i manifesty SHA-256](docs/result_artifact_pipeline.md)
- [Macierz odpowiedzialności za wkład sześciu prac](manuscripts/publication_matrix.yaml)

**Wszystkie protokoły pozostają robocze.** Dane symulowane nie potwierdzają mechanizmów psychologicznych, a przeglądy systematyczne i metaanaliza nie zostały ukończone.

## Docelowe czasopisma

- [Wybór czasopism dla M01–M06, warianty rezerwowe i wymagania przed zgłoszeniem](docs/JOURNAL_TARGETS_2026-10-08.md)

Każdy z P01–P06 ma też czasopismo główne i rezerwowe zapisane w `PROJECT_STATE.yaml`; wszystkie wybory pozostają propozycjami, bez wysłanych zgłoszeń.

## Statystyki literaturowe (2026-10-08)

- [Analiza unikania szczęścia i lęku](docs/statistics/FOH_ANXIETY_DEEP_DIVE.md)
- [Statystyki sześciu artykułów](docs/statistics/STATISTICS_BY_MANUSCRIPT.md)
- [Baza 45 wskaźników i efektów (CSV)](docs/statistics/EVIDENCE_STATISTICS.csv)

## Recenzja metodologiczna i ryzyko publikacyjne

- [Audyt potencjalnych uwag recenzenckich, zmian w M01–M06 i bramek go/no-go](docs/REVIEWER_READINESS_2026-10-08.md)

Zmiany merytoryczne dotyczą modeli, kryteriów odrzucenia hipotez i planów analitycznych. Prototypy M02/M06 zostały uruchomione na danych syntetycznych. Metaanaliza i przeglądy systematyczne pozostają nieukończone.

## Reproducible in-silico prototypes

- [M02 and M06 Python simulations, tests and execution instructions](simulations/README.md)
- [Synthetic model-recovery and agent-policy results](docs/SYNTHETIC_PROTOTYPE_REPORT_2026-10-08.md)

Prototypes are designed sanity checks. They do not validate human psychological mechanisms, and M06 now also includes a synchronous networked-agent toy demonstration, but no empirically calibrated multi-agent causal model.

## Dokumentacja

- [Zakres, model teoretyczny, hipotezy, projekt badań i bibliografia APA 7](docs/ARTICLE_SCOPE.md)

## Research integrity

- Theoretical synthesis, **not** a validated diagnostic theory, established causal law, or empirical result.
- No original human data or human effects are claimed; tracked computational outputs are explicitly synthetic.
- Future human-subject research requires ethics review, informed consent, a non-harmful protocol, preregistration, and a transparent statistical analysis plan.
- The English manuscript should follow the *APA Publication Manual* (7th ed.) and the reporting standard appropriate to its article type.

## Szybka weryfikacja techniczna

Python 3.10+ i PyYAML; modele używają biblioteki standardowej Pythona. Polecenia odtwarzania i aktualne ścieżki podaje [runbook](docs/runbook.md). Przejście testów nie potwierdza wkładu naukowego ani gotowości do zgłoszenia.

Pełny tekst licencji CC BY 4.0 znajduje się w [kanonicznym pliku repozytorium](../../../LICENSES/CC-BY-4.0.txt). Usunięto jedynie identyczną bajtowo kopię tekstu licencji; wcześniejsze licencje i powiązane zawiadomienia zachowują moc. Zob. [zasady licencjonowania](../../../LICENSING.md).

_Historyczny zakres: 2026-10-09. Ścieżki i instrukcje: 2026-12-16._

Praca agentów: [AGENTS.md](AGENTS.md), [procedura autonomiczna](docs/development/agent-workflow.md).
