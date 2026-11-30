# MSC-AAL-P06 — Autonomia użytkownika, zaufanie i obciążenie opiekuna przy eskalacji alarmów AAL

**Program:** `arc-neuro` · **obszar:** `autonomy-social-hci` · **rodzaj:** `IDEA` · **etap źródłowy:** `NEW_UNVERIFIED_IDEA`.

## Projekt badania

**Przedmiot:** Autonomia użytkownika, zaufanie i obciążenie opiekuna przy eskalacji alarmów AAL.

- **Proponowany wynik główny:** Różnica prawdopodobieństw trafnej eskalacji alarmów wymagających interwencji dla jawnego uzasadnienia wobec ogólnego komunikatu o tym samym priorytecie (H1). Jednostką analizy jest próba alarmowa. Formalny opis znajduje się w [study.yaml](study.yaml).
- **Proponowane wyniki drugorzędowe:** deklarowane obciążenie opiekuna po bloku alarmów, odsetek zbędnych eskalacji oraz ocena kontroli użytkownika (H2). Narzędzia pomiarowe i szczegółowe reguły wymagają zatwierdzenia.
- **Zakres i odrębność:** Wymaga odrębnego przeglądu nowości i porównania ze źródłowym protokołem.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-AAL-P02`, `MSC-AAL-P03`.

## Stanowisko badawcze

**`ST-06`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-study-web`** (`APP-ARC-06`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.
- **`app-carehome`** (`APP-ARC-09`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`, `app-carehome`. Brak potwierdzonej integracji.
- **`lib-sim`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-study`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-study-web`, `app-carehome`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
