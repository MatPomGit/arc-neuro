# ROADMAP — MSC-PAIN-P08

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: IDEA_REVIEW; bez zmiany statusu ani zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac. Zob. [zasoby wspólne](README.md#shared-research-resources).

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Utrzymać IDEA_REVIEW, wykazać odrębność od syntezy P04 i zdefiniować osobne miary aktualizacji faktów i norm. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [Manuskrypt](main.tex), [karta](study.md) i [dawna opcja P04](../MSC-PAIN-P04/ONLINE_CORRECTION_STUDY_OPTION.md) wyznaczają zakres interakcji warunek × czas × rodzaj oceny oraz odrębność od P04; GO otwarte. |
| T02 | Przygotować sparowane bodźce z korektą faktów i kontrolą, niezależnie zweryfikować zrozumiałość oraz pomiar norm. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | BLOCKED | Brak gotowego zestawu sparowanych bodźców, walidacji skal i zamrożonego protokołu. |
| T03 | Po GO i zgodach przeprowadzić pilotaż i zatwierdzony eksperyment; kontrolować efekt kolejności i reaktancję. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | BLOCKED | Brak pilotażu, zgody i rekrutacji. |
| T04 | Oszacować rozbieżność aktualizacji z uwzględnieniem skali pomiaru, niepewności i alternatywnych wyjaśnień. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | BLOCKED | Brak danych i estymacji. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI kompilacja szkicu PASS; odbiór merytoryczny pozostaje po badaniu. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **IDEA_REVIEW; szkic badawczy bez bodźców i protokołu**. Szkic definiuje główny kontrast korekta × czas × rodzaj oceny. Brak materiałów, walidacji skal i danych; odrębny od metaanalizy P04.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P08), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** T01.2: Nowość, porównywalność i GO. Kryterium: Uzasadniona wspólna metryka, ograniczenia rzetelności i efektów sufitowych; decyzja GO/DEFER/STOP.

## Podzadania wykonawcze (2026-12-05)

T01–T05 pozostają bramkami nadrzędnymi. Poniżej rozlicza się małe, odrębne rezultaty. PASS oznacza spełnienie wskazanego wąskiego kryterium, także historycznego; nie oznacza zatwierdzenia całego etapu ani aktualnej reprodukcji. NOT_VERIFIED oznacza następny nieodebrany rezultat przy dostępnych zależnościach. BLOCKED oznacza brak zależności lub wymaganej decyzji; po ich spełnieniu należy odczytać status ponownie. Zależności dotyczą dalszej pracy, nie unieważniają wcześniejszych artefaktów. GO/STOP, zgody etyczne, rekrutacja, wydatki, rejestracja i zgłoszenie pozostają odrębnymi decyzjami. Przy NO-GO nie uruchamiać zależnych prac; rozliczyć wariant alternatywny lub STOP w tej roadmapie.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód / ograniczenie |
| --- | --- | --- | --- | --- | --- |
| T01.1 | Definicja pytania i kontrastu | Projekt korekta × czas × rodzaj oceny; odrębność P04 zapisana | — | PASS | [main.tex](main.tex), [study](study.md) |
| T01.2 | Nowość, porównywalność i GO | Uzasadniona wspólna metryka, ograniczenia rzetelności i efektów sufitowych; decyzja GO/DEFER/STOP | T01.1 | NOT_VERIFIED | Bez założenia równoważności samych zakresów skal |
| T02.1 | Bodźce i instrukcje | Sparowane materiały korekta/kontrola oraz reguły prezentacji | T01.2 | BLOCKED | Brak gotowego zestawu |
| T02.2 | Plan pomiaru i walidacji | Reguły porównywalności, zrozumiałości i zamrożony projekt pilotażu | T02.1 | BLOCKED | Bez udziału osób przed zgodami |
| T03.1 | Zgody i pilotaż | Właściwe zgody, autoryzacja i ocena materiałów/skal | T02.2 | BLOCKED | Brak pilotażu |
| T03.2 | Zamrożenie i realizacja | Zatwierdzony protokół, N i rejestracja; eksperyment po odrębnej zgodzie | T03.1 | BLOCKED | Brak danych |
| T04.1 | Analiza | Interakcja potrójna, PU, alternatywne wyjaśnienia i analiza wrażliwości | T03.2 | BLOCKED | Prospektywna |
| T05.1 | Historyczna kontrola techniczna | Testy manuskryptów i izolowana kompilacja na HEAD/merge PR #117 | — | PASS | [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828); nie odbiór naukowy ani bieżącego PDF |
| T05.2 | Odbiór publikacyjny | Zgodność wyników, źródeł, PDF i decyzja autora | T04.1, T05.1 | BLOCKED | Zgłoszenie osobno |

Decyzja projektowa 2026-12-13: Wybrano wspólne odniesienie do SD bazowego osobno dla domen, sparowany kontrast zmian i różnicę średnich według przydziału; 20 pilotażowych, kontrola rzetelności/sufitu, surowe skale i ANCOVA jako wrażliwość. Bez moralnej etykiety błędu. T01 PARTIAL do niezależnego audytu bodźców i porównywalności.

E4.0 R03: propagacja niepewności SD bazowych do CI i jawne założenia braków; [plan analizy](main.tex). Bez nowych danych i kwalifikacji pokrycia.
