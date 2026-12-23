# ROADMAP — MSC-PAIN-P02

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan katalogowy: SYNTHETIC_ONLY; research_state: active; bez zmiany zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac. Zob. [zasoby wspólne](README.md#shared-research-resources).

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Zdefiniować lęk przed szczęściem, przyszłością i unikanie kosztu; rozdzielić konstrukty i audytować odrębność od P07. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [Protokół](protocol.yaml), [model](sections/03_model.tex), [odrębność P07](../../docs/arc-pain/PROGRAM.md); GO naukowe otwarte. |
| T02 | Zweryfikować istniejące syntetyczne scenariusze i implementację; symulować nakładanie konstruktów, zakłócenia oraz niepewność. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | PARTIAL | [TODO](TODO.md): [odzyskany ledger](../../docs/arc-pain/legacy/simulations/results/m02_multiseed_ledger.csv) 2304 wierszy, 36 grup, 64 seedy; stres 1728 dopasowań, 32 seedy. Historyczne odtworzenia udokumentowane. |
| T03 | Raportować identyfikowalność modeli i ograniczenia syntetycznych wyników; nie rozpoczynać badania z udziałem ludzi bez odrębnego GO. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | PARTIAL | [Audyt identyfikowalności](../../docs/arc-pain/legacy/docs/M02_COVARIATE_STRESS_2026-10-19.md); Wykonano skończoną siatkę sześciu temperatur, analizę nieidentyfikowalności skali, generator mieszany spoza rodziny i skorelowany błąd cech. Otwarte: uzasadnienie normalizacji, szersza identyfikowalność poza siatką, pokrycie przedziałów i niezależny odbiór aktualnego wydania. |
| T04 | Opracować jawne kryteria przyszłej walidacji i zaktualizować manuskrypt bez twierdzeń empirycznych. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | PARTIAL | [Projekt modelu](sections/05_research_design.tex), [TODO](TODO.md); zamrożenie kontraktu i końcowy raport otwarte. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI testy i kompilacja PASS; pełna reprodukcja historycznych ledgerów i finalne Results/PDF otwarte. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **Eksploracyjne wyniki syntetyczne; rozwijany model**. Cztery generatory wyboru i model zerowy, istniejące audyty identyfikowalności, ledger 2304 wierszy (64 seedy) oraz stres 1728 dopasowań (32 seedy). Dowody syntetyczne, bez walidacji u ludzi.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P02), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** T01.2: Odrębność od P07 i nowość. Kryterium: Macierz rywali i decyzja GO/DEFER/STOP.

## Podzadania wykonawcze (2026-12-05)

T01–T05 pozostają bramkami nadrzędnymi. Poniżej rozlicza się małe, odrębne rezultaty. PASS oznacza spełnienie wskazanego wąskiego kryterium, także historycznego; nie oznacza zatwierdzenia całego etapu ani aktualnej reprodukcji. NOT_VERIFIED oznacza następny nieodebrany rezultat przy dostępnych zależnościach. BLOCKED oznacza brak zależności lub wymaganej decyzji; po ich spełnieniu należy odczytać status ponownie. Zależności dotyczą dalszej pracy, nie unieważniają wcześniejszych artefaktów. GO/STOP, zgody etyczne, rekrutacja, wydatki, rejestracja i zgłoszenie pozostają odrębnymi decyzjami. Przy NO-GO nie uruchamiać zależnych prac; rozliczyć wariant alternatywny lub STOP w tej roadmapie.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód / ograniczenie |
| --- | --- | --- | --- | --- | --- |
| T01.1 | Specyfikacja modeli | Cztery generatory, model zerowy i kontrasty zapisane | — | PASS | [Protokół](protocol.yaml), [model](sections/03_model.tex) |
| T01.2 | Odrębność od P07 i nowość | Macierz rywali i decyzja GO/DEFER/STOP | T01.1 | NOT_VERIFIED | [PROGRAM](../../docs/arc-pain/PROGRAM.md), [TODO](TODO.md) |
| T02.1 | Historyczna analiza multiseed | 2304 wiersze, 36 grup, 64 ziarna; historyczne odtworzenie bajtowe | — | PASS | [ledger](../../docs/arc-pain/legacy/simulations/results/m02_multiseed_ledger.csv), [TODO](TODO.md) |
| T02.2 | Historyczny audyt stresowy | 1728 dopasowań, 32 ziarna, 6 temperatur na siatce, mieszanka i skorelowane błędy | — | PASS | [raport](../../docs/arc-pain/legacy/docs/M02_COVARIATE_STRESS_2026-10-19.md), [manifest](../../docs/arc-pain/legacy/simulations/results/m02_stress/manifest.json) |
| T02.3 | Weryfikacja wydaniowa | Wyniki i manifest odtworzone na przypiętej rewizji, odnotowane odchylenia | T01.2, T02.1, T02.2 | BLOCKED | Odtworzyć tylko wymagane artefakty; nie nowy eksperyment |
| T03.1 | Nieidentyfikowalność skali i ograniczenia | Udokumentowana równoważność skala–temperatura i nieudane odzyskania | — | PASS | [audyt](../../docs/arc-pain/legacy/docs/M02_COVARIATE_STRESS_2026-10-19.md) |
| T03.2 | Normalizacja i decyzja o pozostałych kontrolach | Uzasadniona normalizacja; określone niezbędne warunki/coverage albo formalny NO-GO | T01.2, T03.1 | BLOCKED | Zachować skończoną siatkę; nie wymagać niemożliwej identyfikacji obu skal |
| T03.3 | Brakujące analizy i raport | Wykonać wyłącznie warunki uznane za konieczne; niepewność, ograniczenia | T02.3, T04.2 | BLOCKED | [TODO](TODO.md); bez ponawiania zamkniętego audytu |
| T04.1 | Projekt metod i kryteriów | Metody, kontrasty, ograniczenia walidacji zapisane w szkicu | — | PASS | [Projekt](sections/05_research_design.tex) |
| T04.2 | Zamrożenie kontraktu dalszych analiz | Prospektywny kontrakt wyłącznie dla brakujących warunków lub uzasadniona decyzja o ich niewykonywaniu | T03.2 | BLOCKED | Przed jakimikolwiek nowymi obliczeniami |
| T04.3 | Finalny raport | Results zgodne z istniejącymi i ewentualnymi nowymi dowodami | T03.3, T04.1 | BLOCKED | Bez nowych twierdzeń empirycznych |
| T05.1 | Historyczna kontrola techniczna | Testy manuskryptów i izolowana kompilacja na HEAD/merge PR #117 | — | PASS | [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828); nie odbiór naukowy ani bieżącego PDF |
| T05.2 | Odbiór artykułu | Zgodność wyników, źródeł i PDF z wydaniem; decyzja autora | T04.3, T05.1 | BLOCKED | Bez walidacji ludzkiej ani zgłoszenia |

Decyzja projektowa 2026-12-13: Wybrano normalizację skali użyteczności s=1 przez jednostkę bazową reward-minus-cost, przy zachowaniu estymowanej temperatury odwrotnej warunkowo względem tej normalizacji. Nie estymować osobno swobodnego s i beta: identyfikowalny jest ich iloczyn. Zachować istniejące cztery rodziny i zerową, jawne remisy, generator mieszany poza rodziną, podział kontekstów oraz niezależne seedy. Następna kontrola: błędy również cech deservingness i effort, pokrycie przedziałów dla identyfikowalnych parametrów i wrażliwość poza skończoną siatką. Odrębność od P07: P02 dotyczy rozróżnialności mechanizmów kosztu własnego, P07 kosztu społecznie obserwowalnego; warunkowe GO dla syntetycznej pracy, bez nowej deklaracji empirycznej.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T05; raport zgodny z istniejącymi i ewentualnymi nowymi dowodami, bez nowych twierdzeń empirycznych bez danych. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
