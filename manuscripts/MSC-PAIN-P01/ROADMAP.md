# ROADMAP — MSC-PAIN-P01

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: ACTIVE; bez zmiany statusu ani zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac. Zob. [zasoby wspólne](README.md#shared-research-resources).

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Zdefiniować zasługiwanie na cierpienie, narzucanie wyrzeczeń i konkurencyjne mechanizmy; zbudować mapę twierdzeń teoretycznych. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [READINESS](READINESS.md), [macierz twierdzeń](claim_evidence_matrix.csv), definicje SSD/MH/ISN/OSI; odrębność niezatwierdzona. |
| T02 | Przeprowadzić reprodukowalny audyt źródeł i kontrprzykładów; rozdzielić normy opisowe, moralne i mechanizmy psychologiczne. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | PARTIAL | [Audyt 25 źródeł](SOURCE_CLAIM_AUDIT_2026-10-09.csv), [27-rekordowy recheck](SOURCE_RECHECK_2026-10-09.csv) i [rejestr dowodów](../../docs/arc-pain/legacy/research/evidence_registry.yaml); pełnotekstowa kontrola i corrigenda otwarte. |
| T03 | Sformalizować falsyfikowalne przewidywania i relacje z P02–P10; nie traktować teorii jako wyniku empirycznego. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | PARTIAL | [Propozycje i kontrprzykłady](sections/04_hypotheses.tex), [operacjonalizacja](sections/09_construct_operationalization.tex), [program P01–P10](../../docs/arc-pain/PROGRAM.md); niezależna ocena przewidywań otwarta. |
| T04 | Przygotować syntezę i audyt logiczny; weryfikować każde twierdzenie względem źródła. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | PARTIAL | [Szkic](main.tex), [odpowiedzi R1–R7](REVIEW_RESPONSE_R1_R7.md); audyt logiczny i nowość wymagają odbioru. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI kompilacja PASS na scalonym PR #117; końcowa recenzja, PDF i deklaracje otwarte. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **Rozbudowany szkic teoretyczny; audyty wewnętrzne**. Dziesięć sekcji teorii, schemat wektorowy, osiem propozycji, siedem przypadków konceptualnych, 13 wierszy macierzy twierdzeń oraz audyty 25 i 27 źródeł. Niezależna ocena nowości i pełnych tekstów pozostaje otwarta.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P01), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** T01.3: niezależna ocena zawężonego wkładu po audycie z 2026-12-05. Kryterium: udokumentowane rozstrzygnięcie GO/DEFER/STOP; bez automatycznego odblokowania T02.2.

## Podzadania wykonawcze (2026-12-05)

T01–T05 pozostają bramkami nadrzędnymi. Poniżej rozlicza się małe, odrębne rezultaty. PASS oznacza spełnienie wskazanego wąskiego kryterium, także historycznego; nie oznacza zatwierdzenia całego etapu ani aktualnej reprodukcji. NOT_VERIFIED oznacza następny nieodebrany rezultat przy dostępnych zależnościach. BLOCKED oznacza brak zależności lub wymaganej decyzji; po ich spełnieniu należy odczytać status ponownie. Zależności dotyczą dalszej pracy, nie unieważniają wcześniejszych artefaktów. GO/STOP, zgody etyczne, rekrutacja, wydatki, rejestracja i zgłoszenie pozostają odrębnymi decyzjami. Przy NO-GO nie uruchamiać zależnych prac; rozliczyć wariant alternatywny lub STOP w tej roadmapie.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód / ograniczenie |
| --- | --- | --- | --- | --- | --- |
| T01.1 | Definicje konstruktów i konkurencyjne ścieżki | Definicje SSD/MH/ISN/OSI oraz rywale opisane | — | PASS | [READINESS](READINESS.md), [graf](figures/conditional_paths.tex) |
| T01.2 | Macierz twierdzeń | 13 wierszy twierdzenie–źródło/hipoteza | T01.1 | PASS | [CSV](claim_evidence_matrix.csv) |
| T01.3 | Ocena odrębności i decyzja naukowa | Udokumentowana ocena nowości, GO/DEFER/STOP | T01.2 | PARTIAL | [Audyt 2026-12-05](../../docs/arc-pain/legacy/docs/M01_NOVELTY_SOURCE_RECHECK_2026-12-05.md): REVISE/DEFER; pięć źródeł i kontrasty zintegrowane w LaTeX; niezależna ocena naukowa otwarta. |
| T02.1 | Historyczny audyt źródeł | Zachowane audyty 25 i 27 rekordów z poziomami dostępu | — | PASS | [Audyt](SOURCE_CLAIM_AUDIT_2026-10-09.csv), [recheck](SOURCE_RECHECK_2026-10-09.csv) |
| T02.2 | Pozostała kontrola źródeł | Pełne teksty, corrigenda, decyzje dla każdego aktualnego cytowania | T01.3 | BLOCKED | [READINESS](READINESS.md); nie ponawiać zaliczonych kontroli |
| T03.1 | Przewidywania i kontrprzykłady | 8 propozycji, 7 przypadków i definicje operacyjne w szkicu | — | PASS | [Propozycje](sections/04_hypotheses.tex), [przypadki](sections/07_discriminating_cases.tex), [operacjonalizacja](sections/09_construct_operationalization.tex) |
| T03.2 | Odbiór rozróżnialności | Recenzja przewidywań wobec kompensacji, sprawiedliwości i wysiłku | T01.3, T02.2, T03.1 | BLOCKED | Otwarta ocena naukowa |
| T04.1 | Szkic integracyjny i odpowiedzi na uwagi | Argumentacja, ograniczenia i odpowiedzi R1–R7 zachowane | — | PASS | [Szkic](main.tex), [R1–R7](REVIEW_RESPONSE_R1_R7.md) |
| T04.2 | Domknięcie syntezy | Każde twierdzenie rozliczone, audyt logiki i nowości | T03.2, T04.1 | BLOCKED | Wynik T02–T03 |
| T05.1 | Historyczna kontrola techniczna | Testy manuskryptów i izolowana kompilacja na HEAD/merge PR #117 | — | PASS | [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828); nie odbiór naukowy ani bieżącego PDF |
| T05.2 | Odbiór redakcyjny i pakiet do zgłoszenia | Finalna korekta PDF, bibliografii, deklaracji i akceptacja autora | T04.2, T05.1 | BLOCKED | [READINESS](READINESS.md); zgłoszenie osobno |


## Decyzja audytu 2026-12-13

Decyzja zakresowa: preferować porównawczy artykuł teoretyczny/taksonomię zamiast zgłaszać SSD–MH–ISN–OSI jako nowy mechanizm przyczynowy. Zachować rozdzielenie osobistej moralnej stosowności kosztu, wymogu wysiłku, normatywnej preskrypcji i niezależnie kodowanego wyboru dodatkowego kosztu. Rdzeń porównania: model znanych mechanizmów (kompensacja, ochrona wartości osiągnięcia, sprawiedliwość, trudność/kontrolowalność, wina, ogólna sztywność norm) versus rozszerzenie o SSD i ISN mierzone niezależnie od OSI. Kluczowy kontrprzykład: identyczny cel, korzyść, sprawiedliwość, reputacja i brak winy, ale dostępna alternatywa bez dodatkowego kosztu; jeśli różnica wynika wyłącznie z rywali lub normę zdefiniowano przez wybór, odrzucić dodatkowy konstrukt. Nie dodawać własnego eksperymentu do tego artykułu teoretycznego. P02/P07/P08/P09 mogą testować wybrane odrębne kontrasty, nie dowodzą całego łańcucha. GO dla pracy nad porównawczą taksonomią, REVISE/DEFER dla roszczenia o odrębnym mechanizmie i publikacji; niezależna recenzja i pełnotekstowy audyt pozostają wymagane. Jeśli taksonomia nie wnosi samodzielnej wartości porządkującej, skonsolidować, zamiast wymuszać nowy konstrukt.


## Realizacja decyzji zakresowej 2026-12-15 (szkic 0.1.0)

Rozbudowano źródło LaTeX w granicach T01/T02/T03/T04: taksonomia i kod niepewności klasyfikacji, macierz konkurentów, kontrast M0–M1, osobny poziom identyfikacji przyczynowej, ukierunkowany recheck 5 publikacji oraz macierz twierdzeń. Zachowano wszystkie dotychczasowe bramki naukowe; nie nadano odrębności SSD ani zgody na badania lub publikację. Dowody: sekcje 02, 03, 05, 07, 09, 10 i [macierz twierdzeń](claim_evidence_matrix.csv).

**Następne zadanie:** niezależny odbiór T01.3 (wartość porządkująca taksonomii i zasadność dodatkowych konstruktów); dalsza kontrola pełnych tekstów i corrigendów T02.2 zgodnie z zależnościami. Statusy nadrzędne PARTIAL zachowane.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł teoretyczny. Bramka wejściowa: T05; taksonomia, konkurencyjne wyjaśnienia, audyt logiczny i pełne źródła; bez dodatkowego eksperymentu w tym artykule. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
