# ROADMAP — MSC-PAIN-P07

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: PROSPECTIVE / REVISE; bez zmiany statusu ani zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac. Zob. [zasoby wspólne](README.md#shared-research-resources).

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Zachować schemat 24 decyzji 2×2×2 i główną interakcję koszt × obserwowalność w warunkowych log-szansach uśrednioną po korzyści; sprawdzić odrębność od P02. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [Manuskrypt](main.tex) i [evidence](evidence.md): zdefiniowany estymand 2×2×2; GO dokumentacyjne po porównaniu modeli P02; realizacja REVISE. |
| T02 | Zweryfikować pilotaż rozumienia i ujawnienia, budżet realnych konsekwencji, najmniejszy interesujący efekt oraz symulację precyzji. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | PARTIAL | [power.csv](analysis/power.csv): 30 kombinacji × 300 replikacji (9000), [kod](analysis/power.py), [testy](analysis/test_power.py); pilotaż i budżet otwarte. |
| T03 | Utrzymać REVISE przed rejestracją do spełnienia warunków karty badania; rekrutacja wyłącznie po decyzji etycznej i naukowej. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | PARTIAL | [Projekt prerejestracji](preregistration.md), [słownik danych](data-dictionary.csv); warunkowo N=640, osobny pilotaż N=20; brak zgody, zamrożenia i rejestracji. |
| T04 | Raportować interakcję z niepewnością i zgodność wzorców z konkurencyjnymi modelami, bez przypisywania ukrytych motywów osobom. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | BLOCKED | Brak danych uczestników; estymand i analiza prospektywne. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI testy i kompilacja PASS; końcowe materiały i decyzja naukowa/etyczna otwarte. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **PROSPECTIVE / REVISE; rozwinięty protokół i symulacja mocy**. Gotowy szkic prerejestracji, instrukcje, słownik danych, 9000 syntetycznych replikacji mocy. N=640 wybrano warunkowo dla efektu 0,25; osobny pilotaż N=20 nieprzeprowadzony.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P07), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** T02.2: sprawdzić moc dla efektu 0,25 przy 20% rezygnacji i heterogeniczności oraz wykonalność budżetową. GO dokumentacyjne dla odrębnego P07, REVISE dla realizacji.

## Podzadania wykonawcze (2026-12-05)

T01–T05 pozostają bramkami nadrzędnymi. Poniżej rozlicza się małe, odrębne rezultaty. PASS oznacza spełnienie wskazanego wąskiego kryterium, także historycznego; nie oznacza zatwierdzenia całego etapu ani aktualnej reprodukcji. NOT_VERIFIED oznacza następny nieodebrany rezultat przy dostępnych zależnościach. BLOCKED oznacza brak zależności lub wymaganej decyzji; po ich spełnieniu należy odczytać status ponownie. Zależności dotyczą dalszej pracy, nie unieważniają wcześniejszych artefaktów. GO/STOP, zgody etyczne, rekrutacja, wydatki, rejestracja i zgłoszenie pozostają odrębnymi decyzjami. Przy NO-GO nie uruchamiać zależnych prac; rozliczyć wariant alternatywny lub STOP w tej roadmapie.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód / ograniczenie |
| --- | --- | --- | --- | --- | --- |
| T01.1 | Projekt i estymand | 24 próby 2×2×2, interakcja koszt × widoczność uśredniona po korzyści | — | PASS | [main.tex](main.tex), [study](study.md) |
| T01.2 | Ocena nowości i wykonalności | Odrębność od P02 i decyzja GO/REVISE/STOP | T01.1 | PASS | [evidence](evidence.md), [model P02](../MSC-PAIN-P02/sections/03_model.tex), [historyczna opcja P02](../MSC-PAIN-P02/ONLINE_CHOICE_STUDY_OPTION.md): inne manipulacje i estymand; GO dokumentacyjne, bez GO do rekrutacji |
| T02.1 | Symulacja mocy | 30 kombinacji × 300 replikacji, wynik 9000 i kod | — | PASS | [CSV](analysis/power.csv), [kod](analysis/power.py), [README](README.md) |
| T02.2 | Wybór efektu i budżet | Uzasadniony najmniejszy efekt, koszty, wariant finansowy/hipotetyczny i wstępne N | T01.2, T02.1 | PARTIAL | N=640 + 20 warunkowo, efekt 0,25, realne konsekwencje; dodatkowa moc i budżet otwarte ([study](study.md), [preregistration](preregistration.md)) |
| T02.3 | Zgody na pilotaż i materiały | Właściwa decyzja etyczna, instrukcje i ochrona danych | T02.2 | BLOCKED | Bez kontaktu z uczestnikami przed zgodami |
| T02.4 | Pilotaż użyteczności | Osobny N=20; rozumienie i ukończenie co najmniej 16/20, rozliczenie ujawnienia | T02.3 | BLOCKED | [preregistration](preregistration.md); odrębna autoryzacja |
| T03.1 | Projekt prerejestracji i słownik | Szkic procedury, hipotez, estymandu i danych | — | PASS | [preregistration](preregistration.md), [słownik](data-dictionary.csv) |
| T03.2 | Zamrożenie i rejestracja | Ostateczne N, data, protokół, wymagane zgody i potwierdzona rejestracja | T02.4, T03.1 | BLOCKED | REVISE do zatwierdzenia; rejestracja osobno |
| T03.3 | Realizacja badania | Autoryzowana rekrutacja, 24 próby i kontrola jakości | T03.2 | BLOCKED | Dane poza Git; brak autoryzacji |
| T04.1 | Analiza danych | H1, niepewność, braki i analizy wrażliwości według zamrożonego planu | T03.3 | BLOCKED | Brak danych; nie mylić z symulacją mocy |
| T05.1 | Historyczna kontrola techniczna | Testy manuskryptów i izolowana kompilacja na HEAD/merge PR #117 | — | PASS | [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828); nie odbiór naukowy ani bieżącego PDF |
| T05.2 | Odbiór publikacyjny | Zgodność wyników, deklaracji, PDF i decyzja autora | T04.1, T05.1 | BLOCKED | Zgłoszenie osobno |


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T05; H1, niepewność, braki i wrażliwość według zamrożonego planu; symulacja mocy to nie dane. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
