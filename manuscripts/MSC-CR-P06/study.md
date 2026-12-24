# MSC-CR-P06 — Krótka edukacja o AI a niezależność poznawcza

**Program:** `arc-neuro` · **obszar:** `cognition` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `PROSPECTIVE`.

## Projekt badania

**Przedmiot:** Krótka edukacja o AI a niezależność poznawcza.

- **Proponowany wynik główny:** trafność osądu bez pomocy AI w bezpośrednim postteście. Estymand, operacjonalizacja i jednostka analizy zostały zaproponowane w [manuskrypcie](main.tex); wymagają zamrożenia po pilotażu.
- **Zakres i odrębność:** efekt krótkiej interwencji edukacyjnej, a nie podłużny efekt korzystania z AI (MSC-CR-P02), perswazji LLM (MSC-CR-P01) ani różnic między etapami edukacji (MSC-CR-P10). Pełna weryfikacja nowości pozostaje wymagana.
- **Metodologia:** dwuramienny randomizowany eksperyment internetowy z aktywną kontrolą, pretestem, posttestem i pomiarem odroczonym. Szczegółowy projekt i plan analizy znajdują się w [manuskrypcie](main.tex); nie stanowią zatwierdzonego protokołu ani potwierdzenia uzyskania wyników.
- **Powiązane MSC:** brak jawnego powiązania w rejestrze.

## Alokacja i niezależność pomiaru

Projekt alokacji 1:1 obejmuje jednostajne losowanie formy T0 (A/B/C), następnie sześć kolejek według doświadczenia AI i formy T0 oraz losowe bloki 4/8 równoważące ramię i kolejność pozostałych form. Przydział po kwalifikacji i preteście, centralny, atomowy i ukryty; bez retrospektywnego wyrównywania niepełnych bloków. Szczegóły kanoniczne: [prerejestracja](preregistration.md#alokacja-i-pomiar). Referencyjny [alokator syntetyczny](materials/allocation.py) nie stanowi produkcyjnej usługi randomizacji.

T0–T2 bez AI, wyszukiwarek, materiałów i pomocy innych osób; deklaracja po każdej sesji, bez informacji zwrotnej o poprawności przed zakończeniem T2. Deklaracja nie dowodzi samodzielności i nie stanowi podstawy wykluczenia po randomizacji. Szczegóły: [prerejestracja](preregistration.md#niezależność-pomiaru-bez-ai). Procedury pozostają robocze, wymagają walidacji i zatwierdzenia.

## Materiały pilotażowe

[Bank 72 pozycji, dwie lekcje i reguły punktowania](materials/README.md) są przygotowane w wersji roboczej. Status `DRAFT_NOT_VALIDATED`: brak pilotażu, danych i zatwierdzonego protokołu. Publiczne pozycje z kluczem nie stanowią zamrożonego testu głównego; jego formy wymagają odrębnego opracowania z kontrolą dostępu.

## Prerejestracja

[Projekt prerejestracji](preregistration.md) ma status `DRAFT_NOT_REGISTERED`. Ostateczna liczebność, zatwierdzenie etyczne, walidacja narzędzia i zamrożenie planu pozostają otwarte. Brak DOI i potwierdzenia rejestracji.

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
