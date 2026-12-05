# ROADMAP — MSC-PAIN-P01

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: ACTIVE; bez zmiany statusu ani zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Zdefiniować zasługiwanie na cierpienie, narzucanie wyrzeczeń i konkurencyjne mechanizmy; zbudować mapę twierdzeń teoretycznych. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [READINESS](READINESS.md), [macierz twierdzeń](claim_evidence_matrix.csv), definicje SSD/MH/ISN/OSI; odrębność niezatwierdzona. |
| T02 | Przeprowadzić reprodukowalny audyt źródeł i kontrprzykładów; rozdzielić normy opisowe, moralne i mechanizmy psychologiczne. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | PARTIAL | [Audyt 25 źródeł](SOURCE_CLAIM_AUDIT_2026-10-09.csv) i [27-rekordowy recheck](SOURCE_RECHECK_2026-10-09.csv); pełnotekstowa kontrola i corrigenda otwarte. |
| T03 | Sformalizować falsyfikowalne przewidywania i relacje z P02–P10; nie traktować teorii jako wyniku empirycznego. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | PARTIAL | [Propozycje i kontrprzykłady](sections/04_hypotheses.tex), [operacjonalizacja](sections/09_construct_operationalization.tex), [program P01–P10](PROGRAM.md); niezależna ocena przewidywań otwarta. |
| T04 | Przygotować syntezę i audyt logiczny; weryfikować każde twierdzenie względem źródła. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | PARTIAL | [Szkic](main.tex), [odpowiedzi R1–R7](REVIEW_RESPONSE_R1_R7.md); audyt logiczny i nowość wymagają odbioru. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI kompilacja PASS na scalonym PR #117; końcowa recenzja, PDF i deklaracje otwarte. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **Rozbudowany szkic teoretyczny; audyty wewnętrzne**. Dziesięć sekcji teorii, schemat wektorowy, osiem propozycji, siedem przypadków konceptualnych, 13 wierszy macierzy twierdzeń oraz audyty 25 i 27 źródeł. Niezależna ocena nowości i pełnych tekstów pozostaje otwarta.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P01), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** Ocenić T01 na istniejącej macierzy i rywalach, rozliczyć pełne teksty bez ponawiania udokumentowanych kontroli; decyzja GO/REVISE/STOP.
