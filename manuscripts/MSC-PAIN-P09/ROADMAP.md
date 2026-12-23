# ROADMAP — MSC-PAIN-P09

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: IDEA_REVIEW; bez zmiany statusu ani zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac. Zob. [zasoby wspólne](README.md#shared-research-resources).

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Utrzymać IDEA_REVIEW, wykazać odrębność od P06; zdefiniować odpowiedzialność sprawcy, koszt i polityki decyzji. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [Manuskrypt](main.tex), [karta](study.md) i [program](../../docs/arc-pain/PROGRAM.md) określają kontrast sankcji i odrębność P06; GO otwarte. |
| T02 | Porównać modele wrażliwe i niewrażliwe na odpowiedzialność w symulacji z kontrolą konsekwencji czynu. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | BLOCKED | Brak osobnej implementacji rozróżnialności polityk P09; [ODD P06](../MSC-PAIN-P06/ODD.md) jest punktem odniesienia dla reguł, nie wynikiem P09. |
| T03 | Ocenić identyfikowalność parametrów i warunkowe GO dla empirycznych winiet; udział ludzi wyłącznie po zgodach. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | BLOCKED | Brak symulacyjnego odbioru, zamrożonych winiet i zgód. |
| T04 | Raportować różnice predykcji, niepewność i granice interpretacji moralnych motywów. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | BLOCKED | Brak wyników symulacji P09 lub danych ludzkich. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI kompilacja szkicu PASS; odbiór naukowy otwarty. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **IDEA_REVIEW; szkic badania winietowego**. Szkic obejmuje intencję, szkodę i naprawę; brak osobnej symulacji P09 i gotowych winiet. Dane P06 nie są wynikami P09.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P09), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** T01.2: Ocena nowości i GO. Kryterium: Rozróżnialne polityki, uzasadniona odrębność i zakres symulacji.

## Podzadania wykonawcze (2026-12-05)

T01–T05 pozostają bramkami nadrzędnymi. Poniżej rozlicza się małe, odrębne rezultaty. PASS oznacza spełnienie wskazanego wąskiego kryterium, także historycznego; nie oznacza zatwierdzenia całego etapu ani aktualnej reprodukcji. NOT_VERIFIED oznacza następny nieodebrany rezultat przy dostępnych zależnościach. BLOCKED oznacza brak zależności lub wymaganej decyzji; po ich spełnieniu należy odczytać status ponownie. Zależności dotyczą dalszej pracy, nie unieważniają wcześniejszych artefaktów. GO/STOP, zgody etyczne, rekrutacja, wydatki, rejestracja i zgłoszenie pozostają odrębnymi decyzjami. Przy NO-GO nie uruchamiać zależnych prac; rozliczyć wariant alternatywny lub STOP w tej roadmapie.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód / ograniczenie |
| --- | --- | --- | --- | --- | --- |
| T01.1 | Definicja kontrastu | Szkic intencja × szkoda × naprawa; H1 i odrębność P06 | — | PASS | [main.tex](main.tex), [study](study.md) |
| T01.2 | Ocena nowości i GO | Rozróżnialne polityki, uzasadniona odrębność i zakres symulacji | T01.1 | NOT_VERIFIED | Bez ponownej publikacji P06 |
| T02.1 | Model syntetyczny P09 | Prosta implementacja kontrastów i testy; zamrożone warunki porównania | T01.2 | BLOCKED | Brak osobnej implementacji |
| T02.2 | Porównanie polityk | Symulacja z kontrolą konsekwencji, niepewność i wyniki negatywne | T02.1 | BLOCKED | Nie traktować P06 jako wyniku P09 |
| T03.1 | Ocena identyfikowalności i wykonalności | Raport oraz decyzja o winietach GO/NO-GO | T02.2 | BLOCKED | Brak wyników P09 |
| T03.2 | Protokół winiet i zgody | Materiały, N, pilotaż po zgodach, zamrożenie i autoryzacja | T03.1 | BLOCKED | Wyłącznie po GO |
| T03.3 | Badanie winietowe | Autoryzowana realizacja i kontrola jakości | T03.2 | BLOCKED | Brak danych uczestników |
| T04.1 | Raportowanie predykcji i wyników | Rozróżnienie symulacji i danych ludzkich, sankcja/naprawa/pomoc i PU | T03.3 | BLOCKED | Przy NO-GO udokumentować STOP lub zatwierdzony zakres syntetyczny |
| T05.1 | Historyczna kontrola techniczna | Testy manuskryptów i izolowana kompilacja na HEAD/merge PR #117 | — | PASS | [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828); nie odbiór naukowy ani bieżącego PDF |
| T05.2 | Odbiór publikacyjny | Zgodność dowodów, PDF i decyzja autora | T04.1, T05.1 | BLOCKED | Zgłoszenie osobno |

Decyzja projektowa 2026-12-13: Wybrano kontrast marginalnej różnicy ryzyka wyboru sankcji przy intencji zamierzonej i nieumyślnej, ze zrównoważonym ważeniem dwóch poziomów szkody i dwóch poziomów możliwości naprawy. Projekt 2 × 2 × 2, jedna wersja danej winiety na osobę, niezależna walidacja realizmu i manipulacji, osobna kategoria braku działania; wybór jednej reakcji z identycznego zbioru opcji w obrębie porównania intencji. Możliwość naprawy zmienia wykonalność rozwiązania naprawczego, więc H2 dotyczy całej strategii i nie dowodzi zmiany motywacji; osobno analizować dostępność opcji. Binarny GLMM sankcji z marginalną standaryzacją, bootstrap osób; H2 wtórna. Najpierw symulacyjnie porównać politykę zależną od intencji, wyłącznie od szkody, zależną od naprawy i losową na wspólnych scenariuszach; ocena log-loss i macierzy odzyskania na nowych seedach. Pilotaż 20 dorosłych wyłącznie po kwalifikacji i zgodach, główne N według mocy i wielokrotności 20. Nie używać wyników P06 jako danych P09.

## 2026-12-22: rozwinięcie podstaw

Porównanie z Cushman (2008), Carlsmith i in. (2002), Gromet i Darley (2009) wskazuje, że sam efekt intencji nie jest nowym wynikiem. Kandydacki wkład dotyczy rozróżnialności formalnych polityk przy kontrolowanej dostępności opcji. [Manuskrypt](main.tex) określa modele, główny kontrast i warunki identyfikacji. T01.2 pozostaje do odbioru pełnego porównania, T02 nieuruchomione. Nie zmieniono statusów ani bramek.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T05; oddzielenie symulacji od danych ludzkich; sankcja, naprawa, pomoc i PU. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |


## 2026-12-23: kwalifikacja strukturalna T01
Wyprowadzono niezmienność warunkowych szans względem braku działania przy samej zmianie menu, równoważność dwóch parametrów naprawy (identyfikowalna tylko ich suma) oraz kontrprzykład H2: różnica 1/35 przy stałej wartości naprawy. Osiem dokładnych komórek w main.tex; nie jest to benchmark T02 ani wynik empiryczny. Modele mieszane wymagają oddzielnej kontroli heterogeniczności. H1/H2, N, IDEA_REVIEW, bramki T01–T05 i decyzja GO pozostają niezmienione.
