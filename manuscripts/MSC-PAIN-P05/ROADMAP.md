# ROADMAP — MSC-PAIN-P05

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: PLAN; bez zmiany statusu ani zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac. Zob. [zasoby wspólne](README.md#shared-research-resources).

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Zdefiniować zakres neuronaukowych twierdzeń o krzywdzie oraz warunki uzasadnionego wnioskowania odwrotnego. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [Protokół](protocol.yaml), [model](sections/03_model.tex) definiują zakres; GO i odrębność wobec P10 otwarte. |
| T02 | Zbudować macierz twierdzenie–dowód–alternatywna interpretacja; uwzględnić swoistość, prawdopodobieństwa bazowe i ograniczenia metod. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | PARTIAL | [evidence_matrix.csv](evidence_matrix.csv) zawiera sześć rekordów z pięciu publikacji; korekta Garrigana częściowo zweryfikowana; niezależna ekstrakcja i szersza kwerenda otwarte. |
| T03 | Porównać konkurencyjne mechanizmy na podstawie źródeł; rozdzielić aktywację korelacyjną od dowodów przyczynowych. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | PARTIAL | [Szkic](main.tex) i [wyniki](sections/05a_evidence_results.tex) zawierają krytyczne porównanie sześciu kontrastów, bez łączenia efektów ani twierdzeń o nowej próbie; niezależny odbiór T02 pozostaje otwarty. |
| T04 | Opracować krytyczną syntezę i reguły ograniczania wniosków; rozdzielić wkład od audytu P10. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | PARTIAL | [Dyskusja](sections/06_discussion.tex) i [program](../../docs/arc-pain/PROGRAM.md) rozdzielają zakres P05/P10 i zawierają trzy rozróżnialne predykcje oraz prospektywny model wyboru; końcowa synteza zależy od T02–T03. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI kompilacja PASS; kontrola źródeł, nowość i PDF otwarte. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **Szkic krytycznej syntezy; macierz źródeł do wypełnienia**. Krytyczny szkic neuronaukowy i protokół istnieją; macierz dowodowa ma tylko nagłówek. Brak własnych EEG/fMRI i zakończonej syntezy.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P05), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** T01.2/T02.2: niezależny przegląd zakresu, pełnej korekty Garrigana i sześciu rekordów; zweryfikować odrębność względem P01/P10 i uzupełnić kwerendę przed decyzją GO.

## Podzadania wykonawcze (2026-12-05)

T01–T05 pozostają bramkami nadrzędnymi. Poniżej rozlicza się małe, odrębne rezultaty. PASS oznacza spełnienie wskazanego wąskiego kryterium, także historycznego; nie oznacza zatwierdzenia całego etapu ani aktualnej reprodukcji. NOT_VERIFIED oznacza następny nieodebrany rezultat przy dostępnych zależnościach. BLOCKED oznacza brak zależności lub wymaganej decyzji; po ich spełnieniu należy odczytać status ponownie. Zależności dotyczą dalszej pracy, nie unieważniają wcześniejszych artefaktów. GO/STOP, zgody etyczne, rekrutacja, wydatki, rejestracja i zgłoszenie pozostają odrębnymi decyzjami. Przy NO-GO nie uruchamiać zależnych prac; rozliczyć wariant alternatywny lub STOP w tej roadmapie.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód / ograniczenie |
| --- | --- | --- | --- | --- | --- |
| T01.1 | Zakres krytyki i odrębność | Opis kontrastu, ograniczeń i właściciela P10 | — | PASS | [protokół](protocol.yaml), [study](study.md) |
| T01.2 | Ocena nowości i GO | Uzasadniona odrębność syntezy względem P01/P10 | T01.1 | NOT_VERIFIED | [TODO](TODO.md) |
| T02.1 | Struktura macierzy | Pola zadania, kontrastu, konstruktu i ryzyka istnieją | — | PASS | [szablon](evidence_matrix.csv); sześć rekordów. [Macierz literatury](../../docs/arc-pain/legacy/docs/LITERATURE_REVIEW_2026-10-08_M04_M06_MATRIX.md) pomaga wskazać źródła, nie zastępuje ekstrakcji |
| T02.2 | Ekstrakcja i weryfikacja źródeł | Macierz z rekordami, stronami źródłowymi i alternatywami | T01.2, T02.1 | PARTIAL | Sześć rekordów; pełna korekta, niezależna weryfikacja i rozszerzenie źródeł otwarte |
| T03.1 | Szkic krytycznej argumentacji | Wstępny opis konkurencyjnych interpretacji | — | PASS | [model](sections/03_model.tex), [szkic](main.tex) |
| T03.2 | Porównanie mechanizmów | Rozliczone kontrasty, swoistość, częstości bazowe i dowody przyczynowe | T02.2, T03.1 | PARTIAL | Wstępna synteza oraz ilustracja bayesowska; brak podstaw do ilościowego wnioskowania o konstrukcie docelowym |
| T04.1 | Szkic reguł interpretacji | Dyskusja ograniczeń i rozdzielenie P05/P10 | — | PASS | [dyskusja](sections/06_discussion.tex), [PROGRAM](../../docs/arc-pain/PROGRAM.md) |
| T04.2 | Finalna synteza | Źródłowo uzasadniony wkład i ograniczenia, niezależna ocena | T03.2, T04.1 | BLOCKED | Bez własnych pomiarów EEG/fMRI |
| T05.1 | Historyczna kontrola techniczna | Testy manuskryptów i izolowana kompilacja na HEAD/merge PR #117 | — | PASS | [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828); nie odbiór naukowy ani bieżącego PDF |
| T05.2 | Odbiór końcowy | Weryfikacja źródeł, tekstu, PDF i decyzja autora | T04.2, T05.1 | BLOCKED | Zgłoszenie osobno |

Decyzja projektowa 2026-12-13: Wybrano syntezę krytyczną na poziomie zadania i kontrastu, nie zestawienie samych regionów ani metaanalizę współaktywacji. Priorytet: niezależnie weryfikowane metaanalizy i testy wielowymiarowej dyskryminacji oraz dowody interwencyjne lub lezji, osobno według modalności. Każde twierdzenie kodować wraz z bezpośredniością, alternatywami, populacją, kontrastem, swoistością i częstością bazową; brak częstości bazowej oznacza brak podstaw do ilościowego wnioskowania odwrotnego. P10 waliduje rubrykę, P05 ocenia konkretne twierdzenia neuronaukowe; nie powielać tych samych wyników. Warunkowe GO dla wypełnienia macierzy, samodzielna publikacja tylko przy konkretnych rozróżnialnych przewidywaniach; w innym razie integracja z P01.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** przegląd lub synteza teoretyczna. Bramka wejściowa: T05; audyt źródeł, wnioskowanie odwrotne i oddzielne ograniczenia; nie dublować benchmarku P10. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
