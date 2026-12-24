# MSC-ATTACH-P04 — Badanie podłużne predykcji zachowania w relacjach

**Aktualny tytuł roboczy:** Predykcja czasowa zachowania w relacjach przy selektywnych brakach danych.

**Program:** `arc-neuro` · **obszar:** `social` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `PLANNED`.

## Projekt badania

Benchmark metodologiczny predykcji czasowej ΔB przy selektywnych brakach; porównanie complete-case i wag MAR na niezależnym pełnym odniesieniu syntetycznym.

- **Metodologia:** osobowy holdout 70/30, zamrożone prognozy, niezależne kompletne okna z okazją, ocena błędu/coverage i selekcji; MAR tylko przy identyfikowalności, MNAR wrażliwość.
- **Status:** dotychczasowe diagnostyki nie kwalifikują metody. Pełny benchmark prospektywny. Oryginalny projekt empiryczny DEFER, bez zmiany protokołu i zgód.

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Dotyczy wyłącznie odroczonego projektu empirycznego, nie benchmarku.

## Aplikacje

- **`app-study-web`** (`APP-ARC-06`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.
- **`lib-study`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
