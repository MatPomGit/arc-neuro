# ROADMAP — MSC-PAIN-P03

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan katalogowy: ACTIVE (częściowa ekstrakcja); bez zatwierdzenia GO ani zmiany zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac. Zob. [zasoby wspólne](README.md#shared-research-resources).

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Rozdzielić religijność, normy moralne, karanie i współczucie; ustalić konkurencyjne wyjaśnienia bez stereotypizacji. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [Protokół PCC](protocol.yaml) i [kandydaci](candidate_sources_2026-10-28.csv); odrębność i GO otwarte. |
| T02 | Wykonać wyszukiwanie według PCC i kryteriów kwalifikacji. | Zapisane zapytania, eksporty, metadane i deduplikacja | T01 GO | PARTIAL | [SEARCH_PLAN](SEARCH_PLAN.md), [historyczny rejestr wyszukiwań](../../docs/arc-pain/legacy/research/literature_search_log.yaml), ukierunkowane wyszukiwanie opisane w [TODO](TODO.md); [search_log.csv](search_log.csv) ma tylko nagłówek, brak formalnego przebiegu. |
| T03 | Przeprowadzić selekcję tytułów, abstraktów i pełnych tekstów oraz ekstrakcję. | Audyt decyzji, przyczyny wykluczeń, macierz dowodów i uzgodnione liczebności | T02 | PARTIAL | [Macierz badań](fulltext_study_level_2026-10-28.csv), [ekstrakcje 2025](fulltext_2025_study_units.csv), [rejestr rozbieżności](source_discrepancy_ledger.csv); [screening_decisions.csv](screening_decisions.csv) ma tylko nagłówek. |
| T04 | Opracować syntezę zakresową według treści norm, sprawstwa i roli celu. | Mapa dowodów, rozbieżności, ograniczenia i PRISMA-ScR | T03 | PARTIAL | [Ekstrakcja karma/pomoc](karma_helping_2026_study_units.csv), [oceny ofiary](karma_victim_blame_2024_study_unit.csv); pełna synteza PRISMA-ScR otwarta. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI testy i kompilacja PASS; uzgodnienie rozbieżności i finalne źródła/PDF otwarte. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **Częściowy przegląd zakresowy i ekstrakcja**. Istnieją ukierunkowane ekstrakcje pełnych tekstów i rejestr rozbieżności. Formalne logi wyszukiwania i selekcji nadal puste; PRISMA-ScR nieukończony.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P03), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** T01.2: Odrębność i GO. Kryterium: Uzasadniony wkład względem P01/P09, decyzja zakresowa.

## Podzadania wykonawcze (2026-12-05)

T01–T05 pozostają bramkami nadrzędnymi. Poniżej rozlicza się małe, odrębne rezultaty. PASS oznacza spełnienie wskazanego wąskiego kryterium, także historycznego; nie oznacza zatwierdzenia całego etapu ani aktualnej reprodukcji. NOT_VERIFIED oznacza następny nieodebrany rezultat przy dostępnych zależnościach. BLOCKED oznacza brak zależności lub wymaganej decyzji; po ich spełnieniu należy odczytać status ponownie. Zależności dotyczą dalszej pracy, nie unieważniają wcześniejszych artefaktów. GO/STOP, zgody etyczne, rekrutacja, wydatki, rejestracja i zgłoszenie pozostają odrębnymi decyzjami. Przy NO-GO nie uruchamiać zależnych prac; rozliczyć wariant alternatywny lub STOP w tej roadmapie.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód / ograniczenie |
| --- | --- | --- | --- | --- | --- |
| T01.1 | PCC i definicje | Zakres oraz reguły kwalifikacji opisane | — | PASS | [protokół](protocol.yaml), [manual](SCREENING_MANUAL.md) |
| T01.2 | Odrębność i GO | Uzasadniony wkład względem P01/P09, decyzja zakresowa | T01.1 | NOT_VERIFIED | [kandydaci](candidate_sources_2026-10-28.csv) |
| T02.1 | Plan wyszukiwania | Zapytania robocze, schemat logu i zasady deduplikacji | — | PASS | [plan](SEARCH_PLAN.md), [log](search_log.csv) |
| T02.2 | Wykonanie wyszukiwania | Rzeczywiste zapytania, eksporty, daty, hashe, deduplikacja | T01.2, T02.1 | BLOCKED | Log ma tylko nagłówek; nie wymyślać liczebności |
| T03.1 | Ukierunkowane ekstrakcje | Zachowane wstępne ekstrakcje i rozbieżności źródeł | — | PASS | [ekstrakcje](fulltext_study_level_2026-10-28.csv), [rozbieżności](source_discrepancy_ledger.csv) |
| T03.2 | Formalna selekcja | Decyzje PCC, przyczyny wykluczeń i crosswalk | T02.2 | BLOCKED | [log](screening_decisions.csv) |
| T03.3 | Adjudykacja i pełne charting | Uzgodnione źródła, denominatory, powiązania prób; jawne nierozstrzygnięte pozycje | T03.1, T03.2 | BLOCKED | [TODO](TODO.md), [szablon](charting_schema.csv) |
| T04.1 | Materiały syntezy | Zachowane ekstrakcje o karmie, pomocy i ocenie ofiary | — | PASS | [pomoc](karma_helping_2026_study_units.csv), [oceny](karma_victim_blame_2024_study_unit.csv) |
| T04.2 | Synteza PRISMA-ScR | Uzgodniony flow, macierz dowodów, wyniki negatywne i ograniczenia | T03.3, T04.1 | BLOCKED | Bez nieuzasadnionej metaanalizy |
| T05.1 | Historyczna kontrola techniczna | Testy manuskryptów i izolowana kompilacja na HEAD/merge PR #117 | — | PASS | [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828); nie odbiór naukowy ani bieżącego PDF |
| T05.2 | Odbiór końcowy | Audyt źródeł, raportu, PDF i decyzja autora | T04.2, T05.1 | BLOCKED | Zgłoszenie osobno |

Decyzja projektowa 2026-12-13: Wybrano samodzielny przegląd zakresowy PCC, pod warunkiem wykazania osobnej mapy dowodów o delegowaniu sankcji i treści norm względem P01 i P09. Jednostka ekstrakcji: niezależna próba/kontrast, z powiązaniem wielokrotnych raportów. Oś główna: przypisywana agencja sankcji (osobista/delegowana), treść normy i status celu; rozdzielić zachowania od deklaracji, nie uśredniać globalnej religijności. Synteza opisowa bez wspólnego efektu ilościowego i bez zliczania istotności. Rejestry wyszukiwania/selekcji wymagają rzeczywistego wykonania, uzgodnienia rozbieżności oraz niezależnej kontroli. Jeżeli po pełnym screeningu mapa okaże się nieodrębna, włączyć do P01. Nie deklarować ukończenia PRISMA-ScR.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T05; synteza PRISMA-ScR, macierz dowodów, wyniki negatywne i ograniczenia. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
