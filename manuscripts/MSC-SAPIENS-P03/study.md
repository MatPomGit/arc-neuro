# MSC-SAPIENS-P03 — Odbiór zachowania humanoida na nagraniu wideo

**Program:** `arc-neuro` · **obszar:** `social` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_HOLD`.

## Projekt badania

**Przedmiot:** Odbiór zachowania humanoida na nagraniu wideo.

- **Proponowany wynik główny:** Marginalna różnica prawdopodobieństwa rozpoznania celu ruchu. Prospektywna decyzja: main.tex i study.yaml.
- **Zakres i odrębność:** czytelność kierunkowej wskazówki na klipie, nie sprawczość P02 ani bezpośrednia interakcja P01; literatura Dragan et al. (2013).
- **Metodologia:** kandydacko 24 niezależne ruchy × 2 wersje, jedna wersja na obserwatora, równoważenie stron; model logistyczny skrzyżowany i marginalna różnica poprawności w ustalonym banku. Bootstrap obserwatorów, pilot 20 i główne N po symulacji. HOLD do potwierdzenia materiału, praw i T01; bez wyników.
- **Powiązane MSC:** `MSC-SAPIENS-P01`.

## Stanowisko badawcze

**`ST-04`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-2d-desktop`** (`APP-ARC-01D`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.
- **`app-study-web`** (`APP-ARC-06`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-2d-desktop`, `app-study-web`. Brak potwierdzonej integracji.
- **`lib-eye`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-2d-desktop`. Brak potwierdzonej integracji.
- **`lib-study`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-2d-desktop`, `app-study-web`. Brak potwierdzonej integracji.
- **`lib-vis`**: status `RENAMED_ARCHITECTURE_ONLY`, proponowana zależność przez `app-2d-desktop`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
