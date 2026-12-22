# MSC-PAIN-P10 — Otwarty audyt błędów wnioskowania odwrotnego w neurokognicji

**Program:** `arc-neuro` · **obszar:** `social` · **rodzaj:** `IDEA` · **etap katalogowy:** `IDEA_REVIEW`.

Właściciel naukowy (scientific_owner): Mateusz Pomianek.

## Projekt badania

**Przedmiot:** Otwarty audyt błędów wnioskowania odwrotnego w neurokognicji.

- **Wynik główny:** różnica alf Krippendorffa dla dwóch instrukcji kodowania.
- **Zakres i odrębność:** P10 waliduje procedurę audytu, a [P05](../MSC-PAIN-P05/study.md) syntetyzuje dowody neuronaukowe. Materiały wykorzystane do rozwoju rubryki nie stanowią niezależnego zbioru walidacyjnego.
- **Metodologia:** Losowy przydział instrukcji niezależnym koderom, identyczny korpus, bootstrap skrzyżowany publikacja × koder oraz niezależny klucz trafności. Rekomendacja wymaga poprawy alfy i niepogorszenia trafności w roboczym marginesie 5 pp; szczegóły main.tex i study.yaml. Przed rozpoczęciem potwierdzić prawa do korpusu i wymagane zgody. Status IDEA_REVIEW, bez zatwierdzonego protokołu, zgód i wyników.
- **Powiązane MSC:** `MSC-PAIN-P05`.

## Współdzielone zasoby badawcze

[Macierz P05](../MSC-PAIN-P05/evidence_matrix.csv) i [zakres syntezy P05](../MSC-PAIN-P05/study.md) są materiałami wejściowymi do rozwoju rubryki. Macierz jest szablonem, a zbiór walidacyjny P10 musi być odrębny od materiałów rozwojowych. Pełna lista i pochodzenie: [zasoby wspólne](README.md#shared-research-resources).

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

Nie wskazano konkretnej aplikacji w zatwierdzonej do audytu mapie APP–MSC. Implementacja wymaga odrębnej decyzji.

## Biblioteki

Nie ma udokumentowanej krawędzi APP→LIB dla tej pracy. Potrzebny przegląd potrzeb technicznych przed dodaniem zależności.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

## Stan realizacji (2026-12-05)

Szkic eksperymentu porównania instrukcji kodowania; brak gotowego korpusu, rubryki, klucza kontrolnego i ocen koderów. Szczegółowy odbiór i następne zadanie: [ROADMAP.md](ROADMAP.md). Definicje błędów, korpus, rubryka i niezależny klucz trafności. Zmiany dokumentacyjne nie zatwierdzają protokołu, rekrutacji ani publikacji.

## Benchmark syntetyczny (2026-12-22)

Wykonano [analizę skończoną](analysis/audit_benchmark.py) i zapisano [raport](results/audit-benchmark.json). 100 konfiguracji Bayesa; z 75 decyzji reguły czułości 54 nie osiągnęły progu posteriori 0,8, a 5 przypadków spełniało go mimo niższej czułości. Parametry i próg ilustracyjne. 30 macierzy 100 fragmentów × 4 oceny, dwa rozkłady klas i pięć poziomów trudności. Wspólna permutacja kategorii zachowała alfę, trafność wobec klucza spadła do 0. Selektywne usunięcie 20 fragmentów: alfa 0,875→1, poprawność dostępnych ocen 0,95→1, poprawność wszystkich planowanych 0,95→0,80 (równy rozkład klas). Pięć testów PASS, JSON odtwarzalny bajtowo. Nie zmieniono H1, marginesu 5 pp, wymagań dotyczących korpusu ani protokołu empirycznego. Nie badano koderów, nie oszacowano mocy ani nie uzyskano zgód.

Analiza przedziałowa: 100 dziedzin ilustracyjnych parametrów, 13 przypadków wsparcia progu, 49 sprzecznych i 38 nierozstrzygniętych; granice sprawdzone przez enumerację ośmiu narożników.
