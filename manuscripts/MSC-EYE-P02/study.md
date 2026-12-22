# MSC-EYE-P02 — Selektor jakości gaze przy zmianie telefonu i warunków

**Program:** `arc-neuro` · **obszar:** `gaze-measurement-validity` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_HOLD`.

## Projekt badania

**Przedmiot:** Selektor jakości gaze przy zmianie telefonu i warunków.

- **Proponowany wynik główny:** średnia międzyosobnicza różnica ryzyka B minus Q przy 70% pokryciu wspólnej puli na odłożonym telefonie; błąd >3° względem zsynchronizowanej referencji.
- **Zakres i odrębność:** selekcja klatek bez zmiany estymatora; P01 ocenia lokalizację, P03 regiony. Porównanie z Geifman i El-Yaniv (2019), Zheng et al. (2026) nie oznacza nowości samej selekcji.
- **Metodologia:** B ranking pewności; Q ridge-logit z jakością obrazu i geometrią. Oddzielne osoby i urządzenie, 20 osób w kandydackim pilocie; próba główna wielokrotnością 20 po symulacji precyzji, bootstrap całych osób, Brier i zamrożony próg osobno. Raportować braki i niepewność referencji. Bez danych i kwalifikacji P01.
- **Powiązane MSC:** `MSC-EYE-P01`.

## Stanowisko badawcze

**`ST-02`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-eye-mobile`** (`APP-ARC-04`): rola `PRIMARY`, decyzja `MVP`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-eye-mobile`. Brak potwierdzonej integracji.
- **`lib-eye`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-eye-mobile`. Brak potwierdzonej integracji.
- **`lib-vis`**: status `RENAMED_ARCHITECTURE_ONLY`, proponowana zależność przez `app-eye-mobile`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Źródłowe materiały rozwija publiczny projekt [`arc-mobile-eyetracking`](https://github.com/MatPomGit/arc-mobile-eyetracking); oryginalny identyfikator `F-GAZE-01`.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
