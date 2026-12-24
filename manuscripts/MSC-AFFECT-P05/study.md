# MSC-AFFECT-P05 — Kinematyka dłoni jako wskaźnik wymagań poznawczych ponad intensywność ruchu

**Program:** `arc-neuro` · **obszar:** `cognition` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `PLANNED`.

## Projekt badania

**Przedmiot:** Kinematyka dłoni jako wskaźnik wymagań poznawczych ponad intensywność ruchu.

- **Proponowany wynik główny:** różnica log-loss modelu ruchowego i rozszerzonego na tych samych odłożonych próbach; agregacja w sesjach i równoważnie między sesjami. Hipoteza: dodatnia różnica. Zmienna docelowa to przypisana instrukcja, nie latentne obciążenie.
- **Zakres i odrębność:** Wymaga odrębnego przeglądu nowości i porównania ze źródłowym protokołem.
- **Metodologia:** 1–3 osoby, randomizowane próby dopasowane ruchowo, powtarzane sesje. Regularyzowana regresja logistyczna, walidacja wewnątrzosobnicza z odłożeniem sesji, kontrola intensywności i jakości śledzenia. Kandydacko trzy osoby × sześć sesji, dwa typy ruchu × dwie instrukcje × osiem prób; definicje J (normalizowany jerk), H (entropia kąta), względny czas maksimum prędkości w main.tex; progi i szczegóły pozostają do zamrożenia M1. Kontrola motoryczna i permutacje w blokach, osobne pokrycie i rozrzut dni; bez populacyjnego wnioskowania. Brak danych i wyników.
- **Powiązane MSC:** brak jawnego powiązania w rejestrze.

## Stanowisko badawcze

**`ST-02`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

Nie wskazano konkretnej aplikacji w zatwierdzonej do audytu mapie APP–MSC. Implementacja wymaga odrębnej decyzji.

## Biblioteki

Nie ma udokumentowanej krawędzi APP→LIB dla tej pracy. Potrzebny przegląd potrzeb technicznych przed dodaniem zależności.

## Proweniencja i warunki realizacji

Kanoniczny [plan badawczy](plan.md) jest utrzymywany w ARC Neuro. [Zachowana kopia źródłowa P05](https://github.com/MatPomGit/arc-ai/blob/7d8cce35c7b7dec8ba20c1d3084593e202b754e4/archive/arc-affective/source/manuscripts/P05/plan.md) pochodzi z dawnego programu ARC Affective. Aktywne zadania: [epik P05](https://github.com/MatPomGit/arc-neuro/issues/63).

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
