# ROADMAP — MSC-PAIN-P06

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: SYNTHETIC_ONLY; bez zmiany statusu ani zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac. Zob. [zasoby wspólne](README.md#shared-research-resources).

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Zdefiniować reguły agentów, topologię sieci i mechanizmy karania oraz współczucia. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [ODD](ODD.md) i [protokół](protocol.yaml): opis reguł i topologii; zakres parametrów i GO otwarte. |
| T02 | Zweryfikować model bazowy i implementację; porównać reguły alternatywne i modele zerowe przy wspólnych seedach. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | PARTIAL | [Siatka polityk](../../docs/arc-pain/legacy/simulations/results/m06_policy_grid.csv), [kod i testy](../../docs/arc-pain/legacy/simulations/README.md), [weryfikacja bazowa](../../docs/arc-pain/legacy/scripts/verify_synthetic_baselines.py); sześć polityk, 32 konteksty, sieć pierścieniowa i pełna. |
| T03 | Przeprowadzić analizę wrażliwości na parametry, topologię, warunki początkowe i stochastyczność; walidacja syntetyczna. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | PARTIAL | [ODD](ODD.md) dokumentuje ograniczenia; wieloseedowe ablacje, niepewność i identyfikowalność otwarte. |
| T04 | Raportować rozkłady wyników, nieidentyfikowalność i ograniczenia; nie przypisywać wynikom statusu zachowań ludzi. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | PARTIAL | [Szkic](main.tex) rozróżnia polityki i ograniczenia prototypu; pełny raport wymaga T03. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI testy i kompilacja PASS; reprodukcja pełna, manifest i odbiór naukowy otwarte. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **Wykonany prototyp agentowy; walidacja syntetyczna częściowa**. Syntetyczna siatka 32 kontekstów i sześciu polityk, prototyp sieci 12 agentów/40 rund oraz roboczy ODD. Brak pełnego wieloseedowego badania i kalibracji ludzkiej.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P06), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** T01.2: Odrębność i decyzja naukowa. Kryterium: Zakres parametrów, rywale, GO/DEFER/STOP.

## Podzadania wykonawcze (2026-12-05)

T01–T05 pozostają bramkami nadrzędnymi. Poniżej rozlicza się małe, odrębne rezultaty. PASS oznacza spełnienie wskazanego wąskiego kryterium, także historycznego; nie oznacza zatwierdzenia całego etapu ani aktualnej reprodukcji. NOT_VERIFIED oznacza następny nieodebrany rezultat przy dostępnych zależnościach. BLOCKED oznacza brak zależności lub wymaganej decyzji; po ich spełnieniu należy odczytać status ponownie. Zależności dotyczą dalszej pracy, nie unieważniają wcześniejszych artefaktów. GO/STOP, zgody etyczne, rekrutacja, wydatki, rejestracja i zgłoszenie pozostają odrębnymi decyzjami. Przy NO-GO nie uruchamiać zależnych prac; rozliczyć wariant alternatywny lub STOP w tej roadmapie.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód / ograniczenie |
| --- | --- | --- | --- | --- | --- |
| T01.1 | Opis modelu i topologii | Roboczy ODD i reguły bazowe opisane | — | PASS | [ODD](ODD.md), [protokół](protocol.yaml) |
| T01.2 | Odrębność i decyzja naukowa | Zakres parametrów, rywale, GO/DEFER/STOP | T01.1 | NOT_VERIFIED | [TODO](TODO.md); nie powtarzać P09 |
| T02.1 | Historyczna siatka polityk | 6 polityk × 32 konteksty, zachowane wyniki syntetyczne | — | PASS | [CSV](../../docs/arc-pain/legacy/simulations/results/m06_policy_grid.csv) |
| T02.2 | Implementacja sieci | Kod reguł i opis synchronicznej sieci pierścieniowej/pełnej | — | PASS | [ODD](ODD.md), [kod](../../docs/arc-pain/legacy/simulations/arc_pain/agent_model.py) |
| T02.3 | Weryfikacja wydaniowa i kontrakt | Sprawdzone bazowe artefakty, zamrożone brakujące scenariusze i seedy | T01.2, T02.1, T02.2 | BLOCKED | Odtworzenie nie jest nowym wynikiem |
| T03.1 | Brakujące ablacje | Wieloseedowe porównanie bez obserwacji, topologii, parametrów i dynamiki | T02.3 | BLOCKED | [ODD](ODD.md); wykorzystać siatkę bazową |
| T03.2 | Analiza odporności | Niepewność, alternatywne mechanizmy i granice identyfikacji | T03.1 | BLOCKED | Raport z wynikami i nieudanymi próbami |
| T04.1 | Opis ograniczeń prototypu | Szkic polityk, nieempiryczność i ograniczenia dynamiki | — | PASS | [main.tex](main.tex), [ODD](ODD.md) |
| T04.2 | Raport końcowy i manifest | Wyniki ablacji, rozkłady, niepewność i manifest odtwarzania | T03.2, T04.1 | BLOCKED | Bez kalibracji ludzkiej |
| T05.1 | Historyczna kontrola techniczna | Testy manuskryptów i izolowana kompilacja na HEAD/merge PR #117 | — | PASS | [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828); nie odbiór naukowy ani bieżącego PDF |
| T05.2 | Odbiór artykułu | Zgodność dowodów, manuskryptu, PDF i decyzja autora | T04.2, T05.1 | BLOCKED | Zgłoszenie osobno |

Decyzja T01.2 (2026-12-13): warunkowe GO dla syntetycznej weryfikacji projektu z [ODD](ODD.md), bez deklaracji wyniku i bez kalibracji ludzkiej. Odbiór T01/T02.3 i implementacja kontroli nadal wymagane; P09 pozostaje odrębne.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** symulacja agentowa. Bramka wejściowa: T05; reprodukowalna reguła, topologia, scenariusze i analiza wrażliwości; tylko wyniki modelowe. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
