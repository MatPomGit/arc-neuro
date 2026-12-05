# ROADMAP — MSC-PAIN-P03

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan katalogowy: ACTIVE (częściowa ekstrakcja); bez zatwierdzenia GO ani zmiany zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Rozdzielić religijność, normy moralne, karanie i współczucie; ustalić konkurencyjne wyjaśnienia bez stereotypizacji. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [Protokół PCC](protocol.yaml) i [kandydaci](candidate_sources_2026-10-28.csv); odrębność i GO otwarte. |
| T02 | Wykonać wyszukiwanie według PCC i kryteriów kwalifikacji. | Zapisane zapytania, eksporty, metadane i deduplikacja | T01 GO | PARTIAL | [SEARCH_PLAN](SEARCH_PLAN.md), ukierunkowane wyszukiwanie opisane w [TODO](TODO.md); [search_log.csv](search_log.csv) ma tylko nagłówek, brak formalnego przebiegu. |
| T03 | Przeprowadzić selekcję tytułów, abstraktów i pełnych tekstów oraz ekstrakcję. | Audyt decyzji, przyczyny wykluczeń, macierz dowodów i uzgodnione liczebności | T02 | PARTIAL | [Macierz badań](fulltext_study_level_2026-10-28.csv), [ekstrakcje 2025](fulltext_2025_study_units.csv), [rejestr rozbieżności](source_discrepancy_ledger.csv); [screening_decisions.csv](screening_decisions.csv) ma tylko nagłówek. |
| T04 | Opracować syntezę zakresową według treści norm, sprawstwa i roli celu. | Mapa dowodów, rozbieżności, ograniczenia i PRISMA-ScR | T03 | PARTIAL | [Ekstrakcja karma/pomoc](karma_helping_2026_study_units.csv), [oceny ofiary](karma_victim_blame_2024_study_unit.csv); pełna synteza PRISMA-ScR otwarta. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI testy i kompilacja PASS; uzgodnienie rozbieżności i finalne źródła/PDF otwarte. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **Częściowy przegląd zakresowy i ekstrakcja**. Istnieją ukierunkowane ekstrakcje pełnych tekstów i rejestr rozbieżności. Formalne logi wyszukiwania i selekcji nadal puste; PRISMA-ScR nieukończony.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P03), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** Rozliczyć T01, następnie przeprowadzić formalne wyszukiwanie i screening T02–T03, wykorzystując istniejące ekstrakcje bez powielania.
