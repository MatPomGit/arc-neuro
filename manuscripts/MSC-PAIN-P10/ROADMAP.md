# ROADMAP — MSC-PAIN-P10

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: IDEA_REVIEW; bez zmiany statusu ani zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac. Zob. [zasoby wspólne](README.md#shared-research-resources).

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Utrzymać IDEA_REVIEW; rozdzielić otwarty benchmark audytu od syntezy P05 i ustalić kryteria błędów. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [Manuskrypt](main.tex), [karta](study.md): różnica alf Krippendorffa, odrębność od syntezy P05; GO i kryteria otwarte. |
| T02 | Zdefiniować reprodukowalny korpus, prawa do materiałów, rubrykę kodowania i niezależną ocenę zgodności koderów. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | BLOCKED | Brak opracowanego korpusu, rubryki, klucza kontrolnego i praw/zgód. [Szablon P05](../MSC-PAIN-P05/evidence_matrix.csv) służy wyłącznie rozwojowi rubryki, nie walidacji. |
| T03 | Po GO wykonać audyt, zachować przypadki niejednoznaczne, porównać oceny z niezależnym kluczem. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | BLOCKED | Brak niezależnego kodowania i walidacji. |
| T04 | Udostępnić dozwolone metadane, kod i rejestr błędów; raportować mianowniki, niepewność i granice generalizacji. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | BLOCKED | Brak wyników, udokumentowanych mianowników i dopuszczonych metadanych. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI kompilacja szkicu PASS; odbiór naukowy otwarty. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **IDEA_REVIEW; szkic walidacji metodologicznej**. Szkic definiuje losowy przydział instrukcji i różnicę alf Krippendorffa. Korpus, rubryka, klucz i oceny koderów nie są dostępne.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P10), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** T01.2: Ocena nowości i kryteriów. Kryterium: Zdefiniowane typy błędów, reguły trafności i GO/DEFER/STOP.

## Podzadania wykonawcze (2026-12-05)

T01–T05 pozostają bramkami nadrzędnymi. Poniżej rozlicza się małe, odrębne rezultaty. PASS oznacza spełnienie wskazanego wąskiego kryterium, także historycznego; nie oznacza zatwierdzenia całego etapu ani aktualnej reprodukcji. NOT_VERIFIED oznacza następny nieodebrany rezultat przy dostępnych zależnościach. BLOCKED oznacza brak zależności lub wymaganej decyzji; po ich spełnieniu należy odczytać status ponownie. Zależności dotyczą dalszej pracy, nie unieważniają wcześniejszych artefaktów. GO/STOP, zgody etyczne, rekrutacja, wydatki, rejestracja i zgłoszenie pozostają odrębnymi decyzjami. Przy NO-GO nie uruchamiać zależnych prac; rozliczyć wariant alternatywny lub STOP w tej roadmapie.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód / ograniczenie |
| --- | --- | --- | --- | --- | --- |
| T01.1 | Definicja pytania i estymandu | Szkic różnicy alf Krippendorffa i odrębność od P05 | — | PASS | [main.tex](main.tex), [study](study.md) |
| T01.2 | Ocena nowości i kryteriów | Zdefiniowane typy błędów, reguły trafności i GO/DEFER/STOP | T01.1 | NOT_VERIFIED | Nie dublować syntezy P05 |
| T02.1 | Korpus i prawa | Reprodukowalna próba fragmentów, prawa i rozdzielenie development/validation | T01.2 | BLOCKED | Brak korpusu |
| T02.2 | Rubryka i klucz | Jawne instrukcje, równoległe formy i niezależny klucz trafności | T02.1 | BLOCKED | Brak rubryki |
| T02.3 | Plan i zgody | Losowanie, liczebność, niepewność, wymagane zgody i zamrożony protokół | T02.2 | BLOCKED | Bez kontaktu z koderami przed zgodami |
| T03.1 | Niezależne kodowanie | Autoryzowane oceny, przypadki niejednoznaczne, brak przecieku klucza | T02.3 | BLOCKED | Brak ocen |
| T03.2 | Analiza zgodności i trafności | Różnica alf, PU z grupowaniem publikacji, porównanie z kluczem | T03.1 | BLOCKED | Bez utożsamiania zgodności z trafnością |
| T04.1 | Raport i pakiet reprodukcyjny | Dozwolone metadane, kod, mianowniki i ograniczenia | T03.2 | BLOCKED | Udostępnienie tylko po akceptacji praw i prywatności |
| T05.1 | Historyczna kontrola techniczna | Testy manuskryptów i izolowana kompilacja na HEAD/merge PR #117 | — | PASS | [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828); nie odbiór naukowy ani bieżącego PDF |
| T05.2 | Odbiór publikacyjny | Zgodność wyników, PDF i decyzja autora | T04.1, T05.1 | BLOCKED | Zgłoszenie osobno |

Decyzja projektowa 2026-12-13: Wybrano 5 kategorii nominalnych, wieloetykietowe flagi i jawny priorytet dla głównej alfy; niezależni koderzy losowani do instrukcji, wspólny zbiór testowy, bootstrap publikacji i koderów, niezależny klucz trafności. T01 PARTIAL; kwalifikacja praw, rubryki i liczebności przed kodowaniem. E4.0: jednostka fragmentu, niezależny klucz, bootstrap skrzyżowany, próg estymowalności 95 procent i roboczy margines niepogorszenia 5 pp do kwalifikacji przed zamrożeniem (main.tex, study.yaml).

## 2026-12-22: benchmark metodologiczny

Wykonano dodatkowy samodzielny benchmark [Python](analysis/audit_benchmark.py) / [JSON](results/audit-benchmark.json): 100 konfiguracji Bayesa i 30 macierzy syntetycznych oraz kontrola niezdefiniowanej alfy. Udokumentowano matematyczne rozróżnienie czułości/posteriori, zgodności/trafności/dostępności. Pięć testów PASS; identyczny replay JSON. Źródła Poldrack (2006, 2011), Yarkoni i in. (2011) i Krippendorff (1971). T01 PARTIAL, syntetyczny rezultat nie odblokowuje T02/T03; H1, niezależny klucz empiryczny, bootstrap i margines niepogorszenia zachowane w study.yaml. Zmieniono formę głównego artykułu na analizę wykonanych kontrprzykładów, nie raport empiryczny.

Analiza przedziałowa: 100 dziedzin ilustracyjnych parametrów, 13 przypadków wsparcia progu, 49 sprzecznych i 38 nierozstrzygniętych; granice sprawdzone przez enumerację ośmiu narożników.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** otwarty benchmark metodologiczny. Bramka wejściowa: T05; weryfikacja błędów wnioskowania i zgodności kodowania na modelu; nie utożsamiać z trafnością EEG ani danymi rzeczywistych koderów. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
