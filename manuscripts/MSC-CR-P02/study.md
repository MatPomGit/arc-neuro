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
