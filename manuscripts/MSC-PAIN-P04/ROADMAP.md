# ROADMAP — MSC-PAIN-P04

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: CONDITIONAL; bez zmiany statusu ani zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac. Zob. [zasoby wspólne](README.md#shared-research-resources).

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Przeprowadzić scoping i ocenić odrębność od P08; zdefiniować aktualizację faktów i norm oraz porównywalny kontrast. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [Bramka wykonalności](feasibility_gate.md) dokumentuje wybór jakościowy; [macierz literatury](../../docs/arc-pain/legacy/docs/LITERATURE_REVIEW_2026-10-08_M04_M06_MATRIX.md) jest materiałem wejściowym, nie ukończonym scopingiem ani GO ilościowym. |
| T02 | Przygotować protokół wyszukiwania, niezależnej kwalifikacji, kodowania efektów, ryzyka błędu i zależności efektów. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | PARTIAL | [Protokół](protocol.yaml), [schemat ekstrakcji](extraction_schema.csv) z samym nagłówkiem; brak zweryfikowanych par efektów. |
| T03 | Przeprowadzić metaanalizę tylko po potwierdzeniu wystarczającej porównywalności; w przeciwnym razie synteza narracyjna lub NO-GO. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | BLOCKED | Brak kwalifikowanych, porównywalnych efektów i decyzji GO. |
| T04 | Raportować heterogeniczność, przedziały niepewności, wrażliwość i ograniczenia dostępnych badań. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | BLOCKED | Brak estymacji, heterogeniczności i analizy wrażliwości; przy NO-GO synteza jakościowa. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI kompilacja szkicu PASS; brak analizy i końcowego odbioru. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **Protokół metaanalizy warunkowej; bez zbioru efektów**. Protokół i bramka wykonalności dostępne, schemat ekstrakcji nie zawiera danych. Metaanaliza pozostaje warunkowa, brak efektów zbiorczych.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P04), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** T01.2: potwierdzenie zakresu systematycznej selekcji i kryteriów kwalifikacji dla wybranej syntezy jakościowej; następnie T02.2 (kodowanie i ocena ryzyka). Kwalifikację ilościową odroczyć do audytu porównywalnych efektów.

## Podzadania wykonawcze (2026-12-05)

T01–T05 pozostają bramkami nadrzędnymi. Poniżej rozlicza się małe, odrębne rezultaty. PASS oznacza spełnienie wskazanego wąskiego kryterium, także historycznego; nie oznacza zatwierdzenia całego etapu ani aktualnej reprodukcji. NOT_VERIFIED oznacza następny nieodebrany rezultat przy dostępnych zależnościach. BLOCKED oznacza brak zależności lub wymaganej decyzji; po ich spełnieniu należy odczytać status ponownie. Zależności dotyczą dalszej pracy, nie unieważniają wcześniejszych artefaktów. GO/STOP, zgody etyczne, rekrutacja, wydatki, rejestracja i zgłoszenie pozostają odrębnymi decyzjami. Przy NO-GO nie uruchamiać zależnych prac; rozliczyć wariant alternatywny lub STOP w tej roadmapie.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód / ograniczenie |
| --- | --- | --- | --- | --- | --- |
| T01.1 | Definicja sparowanego kontrastu | Zapisana bramka wykonalności i odrębność P08 | — | PASS | [bramka](feasibility_gate.md), [study](study.md) |
| T01.2 | Ocena wykonalności | Kwalifikowane niezależne próby i uzasadnienie syntezy jakościowej; porównywalność efektów przed ewentualnym GO ilościowym | T01.1 | NOT_VERIFIED | [bramka](feasibility_gate.md); decyzja jakościowa udokumentowana, brak ukończonego scoping |
| T02.1 | Projekt ekstrakcji | Protokół oraz struktura pól efektu i kowariancji | — | PASS | [protokół](protocol.yaml), [szablon](extraction_schema.csv) |
| T02.2 | Ekstrakcja i ocena ryzyka | Zweryfikowane źródła, kwalifikacja, kodowanie i ryzyko błędu; zależności i pary efektów dla ścieżki ilościowej | T01.2, T02.1 | BLOCKED | Wybrana ścieżka jakościowa; ilościowa DEFER do audytu porównywalności |
| T03.1 | Synteza właściwa | Metaanaliza po GO i uzgodnieniu kontraktu albo uzasadniona synteza jakościowa/STOP | T02.2 | BLOCKED | Nie tworzyć fikcyjnych efektów; przy NO-GO zamknąć etap ilościowy i wybrać ścieżkę alternatywną |
| T04.1 | Raport i analizy wrażliwości | Heterogeniczność, zależności, PU i ograniczenia albo raport jakościowy | T03.1 | BLOCKED | Brak oszacowań |
| T05.1 | Historyczna kontrola techniczna | Testy manuskryptów i izolowana kompilacja na HEAD/merge PR #117 | — | PASS | [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828); nie odbiór naukowy ani bieżącego PDF |
| T05.2 | Odbiór końcowy | Zgodność źródeł, wyników, PDF i decyzja autora | T04.1, T05.1 | BLOCKED | Bez zgłoszenia |

Decyzja 2026-12-13: wybrano ścieżkę jakościową; ilościowa DEFER, nie ma zweryfikowanych par efektów. [Bramka i kwerenda](feasibility_gate.md). Następne: systematyczna selekcja, kodowanie, ocena ryzyka i jakościowa wrażliwość; bez fikcyjnej ekstrakcji. T01/T02 PARTIAL, brak ukończonej syntezy.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** synteza ilościowa. Bramka wejściowa: T05; GO dopiero po porównywalności efektów i korpusie; w przeciwnym razie kwalifikowana synteza zamiast wymuszonej metaanalizy. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
