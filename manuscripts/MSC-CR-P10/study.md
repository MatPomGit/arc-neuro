# MSC-CR-P10 — Etap edukacji a odroczony transfer samodzielnego osądu u uczniów korzystających z AI

**Program:** `arc-neuro` · **obszar:** `cognition` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `PROSPECTIVE`.

## Projekt badania

**Przedmiot:** Etap edukacji a odroczony transfer samodzielnego osądu u uczniów korzystających z AI.

- **Proponowany wynik główny:** Modyfikacja efektu transferu przez etap/typ edukacji przy wspólnej skali wynikowej
- **Zakres i odrębność:** Hipoteza moderacji i odrębność P02 określone w ROADMAP.md T01; sam wiek nie wystarcza do wnioskowania przyczynowego.
- **Metodologia:** [Protokół T02](protocol/T02.md) określa projektowe kryteria pomiaru, plan analizy i scenariusze mocy; finalny N, empiryczna walidacja i zgody pozostają niepotwierdzone. [Procedura T03](protocol/T03.md) i [projekt etyczny](protocol/ethics_t03.md) są przygotowane do wstępnej oceny, nie zatwierdzone. [Końcowy audyt projektowy](protocol/audit_t03.md): GO dla oceny eksperckiej, DEFER realizacji, T03 PARTIAL. Prototypy ordinalne dotyczą diagnostyki pilotażu, nie głównego kontrastu ITT. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-CR-P02`.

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

## Decyzja projektowa 2026-12-13
Wybrano efekt interakcji 0,25 SD (planistyczny, bez empirycznej kalibracji), zachowując randomizację ucznia w klasie i sumę 12 pozycji T2. Referencyjny plan warunkowy: 2600 randomizowanych w badaniu głównym i 1240 w niezależnej próbie psychometrycznej, łącznie 3840; wynika z zaokrąglenia 2592 i 1224, nie z nowej symulacji. Wymaga potwierdzenia co najmniej referencyjnych 48 i 34 odrębnych szkół oraz ponownej analizy mocy po ustaleniu zasobów. WLSMV wybrano warunkowo do diagnostyki ordinalnej, wyłącznie po kwalifikacji Python; ULS pozostaje QA. ANCOVA i wielopoziomowa imputacja MAR pozostają główne, z kontrolą zakresu sumy oraz braków T0/T2; przy braku kwalifikacji lub wspólnej skali DEFER. Nie zmieniono statusu T03 ani zgód. Szczegóły: [T02](protocol/T02.md), [wykonalność](protocol/feasibility_t03.md), [audyt](protocol/audit_t03.md).
