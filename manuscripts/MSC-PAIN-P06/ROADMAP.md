# ROADMAP — MSC-PAIN-P06

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: SYNTHETIC_ONLY; bez zmiany statusu ani zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Zdefiniować reguły agentów, topologię sieci i mechanizmy karania oraz współczucia. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [ODD](ODD.md) i [protokół](protocol.yaml): opis reguł i topologii; zakres parametrów i GO otwarte. |
| T02 | Zweryfikować model bazowy i implementację; porównać reguły alternatywne i modele zerowe przy wspólnych seedach. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | PARTIAL | [Siatka polityk](../MSC-PAIN-P01/all_pain_manuscripts/simulations/results/m06_policy_grid.csv), [kod i testy](../MSC-PAIN-P01/all_pain_manuscripts/simulations/README.md); sześć polityk, 32 konteksty, sieć pierścieniowa i pełna. |
| T03 | Przeprowadzić analizę wrażliwości na parametry, topologię, warunki początkowe i stochastyczność; walidacja syntetyczna. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | PARTIAL | [ODD](ODD.md) dokumentuje ograniczenia; wieloseedowe ablacje, niepewność i identyfikowalność otwarte. |
| T04 | Raportować rozkłady wyników, nieidentyfikowalność i ograniczenia; nie przypisywać wynikom statusu zachowań ludzi. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | PARTIAL | [Szkic](main.tex) rozróżnia polityki i ograniczenia prototypu; pełny raport wymaga T03. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI testy i kompilacja PASS; reprodukcja pełna, manifest i odbiór naukowy otwarte. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **Wykonany prototyp agentowy; walidacja syntetyczna częściowa**. Syntetyczna siatka 32 kontekstów i sześciu polityk, prototyp sieci 12 agentów/40 rund oraz roboczy ODD. Brak pełnego wieloseedowego badania i kalibracji ludzkiej.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P06), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** Rozliczyć T01 i istniejące testy T02, następnie uzupełnić brakujące ablacje i analizę wrażliwości; nie powtarzać siatki bez potrzeby.
