# ROADMAP — MSC-PAIN-P07

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: PROSPECTIVE / REVISE; bez zmiany statusu ani zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Zachować schemat 24 decyzji 2×2×2 i główną interakcję koszt × obserwowalność w warunkowych log-szansach uśrednioną po korzyści; sprawdzić odrębność od P02. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [Manuskrypt](main.tex) i [evidence](evidence.md): zdefiniowany estymand 2×2×2; niezależna ocena nowości i GO otwarte. |
| T02 | Zweryfikować pilotaż rozumienia i ujawnienia, budżet realnych konsekwencji, najmniejszy interesujący efekt oraz symulację precyzji. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | PARTIAL | [power.csv](analysis/power.csv): 30 kombinacji × 300 replikacji (9000), [kod](analysis/power.py), [testy](analysis/test_power.py); pilotaż i budżet otwarte. |
| T03 | Utrzymać REVISE przed rejestracją do spełnienia warunków karty badania; rekrutacja wyłącznie po decyzji etycznej i naukowej. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | PARTIAL | [Projekt prerejestracji](preregistration.md), [słownik danych](data-dictionary.csv); N=320/640 robocze, osobny pilotaż N=20; brak zgody, zamrożenia i rejestracji. |
| T04 | Raportować interakcję z niepewnością i zgodność wzorców z konkurencyjnymi modelami, bez przypisywania ukrytych motywów osobom. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | BLOCKED | Brak danych uczestników; estymand i analiza prospektywne. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI testy i kompilacja PASS; końcowe materiały i decyzja naukowa/etyczna otwarte. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **PROSPECTIVE / REVISE; rozwinięty protokół i symulacja mocy**. Gotowy szkic prerejestracji, instrukcje, słownik danych, 9000 syntetycznych replikacji mocy. N=320 lub 640 pozostaje robocze; osobny pilotaż N=20 nieprzeprowadzony.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P07), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** Zatwierdzić najmniejszy interesujący efekt, wykonalność, budżet i pilotaż N=20 oraz właściwe zgody; dopiero potem zamrozić N i prerejestrować.
