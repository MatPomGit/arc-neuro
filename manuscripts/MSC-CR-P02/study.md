# MSC-CR-P02 — Podłużny transfer samodzielnego osądu u dorosłych po korzystaniu z AI

**Program:** `arc-neuro` · **obszar:** `cognition` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `PROSPECTIVE`.

## Projekt badania

**Przedmiot:** Podłużny transfer samodzielnego osądu u dorosłych po korzystaniu z AI.

- **Proponowany wynik główny:** Różnica trafności w T2 (7 dni, bez AI), estymowana za pomocą ANCOVA z T0; H1 dwustronna, T1 wtórny
- **Zakres i odrębność:** Populacja dorosłych, naturalne prompty, podłużne sesje; odrębny od potencjalnej replikacji szkolnej P10.
- **Metodologia:** Dwie wizyty online z dorosłymi: T0, uczenie i T1 w pierwszej sesji; T2 po 7 dniach (6–8). Jedna lokalna instancja LLM o potwierdzonej licencji do planowanego użycia, z przypiętą wersją modelu, SHA-256 wag, wersją środowiska, ustawieniami generacji i identycznym limitem czasu; brak płatnego API, sprzętu specjalistycznego i wymogu budowy dedykowanej aplikacji. Naturalny dialog pozostaje istotnym składnikiem interwencji, nie zastępuje się go statyczną poradą. Wspólny materiał i czas, trzy rotowane formy po 24 rozłączne pozycje, automatyczny zapis i wznowienie nieukończonej sesji bez ujawniania klucza. Przed pilotażem sprawdzić latencję, dostępność, ochronę danych i izolację identyfikatorów; do analizy wystarczą znaczniki czasu, liczba interakcji i status techniczny bez surowych promptów. Pilotaż 20 osób spoza próby głównej sprawdza logistykę i formy, nie efekt. N główne jako najmniejsza wielokrotność 20 spełniająca uprzednio określone cele dla najmniejszego interesującego efektu, precyzji, mocy i odpływu. ANCOVA HC3 z T0, MAR i delta-MNAR pozostają bez zmian. Jeśli projekt informatywnie niewykonalny, ograniczyć do raportu wykonalności lub odroczyć bez wniosku o efekcie transferu.
- **Powiązane MSC:** `MSC-CR-P10`.

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-study-web`** (`APP-ARC-06`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.
- **`lib-study`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

Decyzja T02: główny kontrast trafności bez AI po 7 dniach (T2), ANCOVA z T0; T1 wtórny. Aktywna kontrola i równoważne formy; zob. main.tex i study.yaml. Plan prospektywny.

## Doprecyzowanie T02 (kandydackie)

Wynik sesji oblicza się wyłącznie dla 24 rozstrzygniętych pozycji; brak techniczny choćby jednej pozycji oznacza brak wyniku sesji. Jawna odpowiedź błędna lub zarejestrowana rezygnacja z odpowiedzi ma wartość zero; odpowiedź nierozstrzygalne ocenia się według klucza. Każda niezarejestrowana odpowiedź oznacza brak wyniku sesji. Braki wyniku sesji podlegają analizie MAR/MNAR. Wtórny kontrast to różnica efektów przydziału T2 i T1, estymowana interakcją czasu i przydziału w modelu liniowym z T0, czynnikami randomizacji i formą oraz odporną wariancją klastrowaną według uczestnika. Estymand główny jest marginalną średnią różnicą potencjalnych wyników T2 w populacji randomizowanej; ANCOVA jest estymatorem, nie definicją estymandu. Przy interakcjach stosuje się standaryzację do wspólnego rozkładu wyjściowego.

## Operacjonalizacja po recenzji 24.12 (kandydacka)
Sekwencje form przypisuje się w kolejności zapisów z przygotowanej i ukrytej listy zrównoważonych trójek łacińskich; nie zależą od wyników. Jedyną warstwą randomizacji jest sekwencja (sześć warstw). Niezależna osoba tworzy przed rekrutacją dla każdej sekwencji odrębną kolejkę losowych, permutowanych bloków wielkości 4 lub 6 (każda wielkość z równym prawdopodobieństwem, po połowie przydziałów do ramion). Po zakończeniu indywidualnej procedury T0, także przy niekompletnym wyniku, wydaje następny niewykorzystany przydział; nie ujawnia rozmiaru bloku ani dalszej kolejki moderatorowi. Log zawiera pseudonim, sekwencję, kolejność i czas wydania, bez wyników wpływających na przydział. Niepełny ostatni blok pozostaje bez zmian; raportuje się liczebności i uwzględnia warstwy w ANCOVA. Dotychczasowy allocate_candidate jest wyłącznie offline QA, nie alokacją podczas wizyty.

Dwie indywidualne moderowane wizyty online z użyciem zwykłego połączenia i współdzielonego formularza; kandydacko T0 i T1 po 15 min, uczenie 20 min rzeczywistego czasu zegarowego dla obu ramion, T2 15 min. Instrukcja i przerwy poza budżetem uczenia. Oczekiwanie na odpowiedź LLM wlicza się w czas uczenia, nie przedłuża go; czas niedostępności i liczba wykorzystanych ćwiczeń są rejestrowane, a awarie sprawdzane przed pilotażem. Moderator udostępnia lokalny model tylko w fazie uczenia ramienia AI. Pomiar wykorzystuje niezależny klucz, bez dostępu do AI oraz klucza. Przed każdym pomiarem instrukcja zakazuje dodatkowego AI; po pomiarze krótki samoopis odstępstw, w T2 również dodatkowego uczenia/AI między wizytami. Bez rejestrowania ekranu, treści prywatnych i inwazyjnego nadzoru. Samoopis nie dowodzi obiektywnie przestrzegania instrukcji; odstępstwa pozostają w ITT.

Model MAR: wielokrotna imputacja 50 zbiorów przez 20 cykli FCS z predictive mean matching (PMM, 5 najbliższych dawców w tym samym ramieniu). Każdy łańcuch inicjuje braki niezależnym losowaniem obserwowanych proporcji z tego samego ramienia i terminu. W każdym cyklu uzupełnia się kolejno S0, S1 i S2; regresja predykcyjna każdej z nich obejmuje pozostałe dwa wyniki, przydział, pięć wskaźników sekwencji oraz z góry ustalone kompletne zmienne wyjściowe. Współczynniki losuje się z rozkładu posterior liniowej regresji z nieinformacyjnym prior, a dawcę z pięciu najbliższych według odległości predykcji (stałe reguły remisów i zapisane niezależne ziarna). Wartości dawców pochodzą z obserwowanych proporcji, więc zakres i siatka 1/24 zostają zachowane; brak wyniku T0 nie wyklucza randomizowanej osoby. Gdy w ramieniu brakuje pięciu dawców, regresja jest osobliwa lub imputacja niestabilna, wynik oznacza się jako niekwalifikowalny i nie zastępuje post hoc prostszą analizą. W każdym uzupełnieniu dopasowuje się tę samą ANCOVA HC3, a estymaty i wariancje łączy regułami Rubina (95% PU z rozkładu t i korektą stopni swobody Barnarda–Rubina); w analizie MNAR przesuwa się wyłącznie imputowane S2 z ograniczeniem do [0,1], oddzielne delty w ramionach. T1 jest predyktorem imputacji, nie współzmienną ANCOVA.

Kandydacki SESOI 0,10 (około 2–3 pozycji z 24); 0,05 jako analiza wrażliwości, nie efekt pilotażu. Przy co najmniej 1000 niezależnych replikach końcowych: dolna granica Wilsona poprawnych analiz ≥0,95, mocy przy obu znakach SESOI ≥0,80, pokrycia nominalnego 95% PU ≥0,925; górna granica Wilsona błędu I rodzaju ≤0,075. Mediana połowy szerokości PU ≤0,05 w realistycznym MAR (raportować także p90 i nieestymowalność). Nieestymowalne replikacje liczyć w mianownikach sukcesu, pokrycia i mocy, osobno raportować częstość fałszywych odrzuceń i warunkową częstość. MNAR jest analizą odporności, nie gwarancją kontrolowanego błędu przy błędnej identyfikacji.
