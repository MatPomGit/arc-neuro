# MSC-ATTACH-P06 — Identyfikowalność modeli porządkowych bliskości i autonomii

**Program:** `arc-neuro` · **obszar:** `social` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_REVIEW`.

## Projekt badania

Symulacyjne porównanie marginalnej predykcji pojedynczych odpowiedzi i wspólnych bloków modeli porządkowych; bez walidacji konstruktu.

- **Metodologia:** syntetyczne winiety 2×2×2; modele 1/2 czynników z nieznanymi parametrami, whole-person holdout pełnych niezależnych bloków, osobna diagnostyka masked-score (MNAR bez wniosku o pełnej identyfikacji). Zero średniej w referencji bez interceptu, jednostkowa wariancja, znak ładunku i min. dwie inwariantne kotwice na czynnik przy DIF. Kontrola równych pełnych marginaliów/różnej zależności, null, rho 0,5/0,8/0,95; predykcja i odzyskanie parametrów osobno.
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
