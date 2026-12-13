# MSC-CR-P11 — Komputacyjny benchmark jakości argumentów i retoryki LLM

**Program:** `arc-neuro` · **obszar:** `cognition` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_REVIEW`.

## Projekt badania

**Przedmiot:** Komputacyjny benchmark jakości argumentów i retoryki LLM.

- **Proponowany wynik główny:** delta = Spearman(pred_evidence, Q_ref) minus Spearman(pred_style, Q_ref) dla wspólnych kompletnych odpowiedzi testowych. H1: delta > 0. Q_ref to średnia dwóch pełnych niezależnych ocen jakości dowodowej.
- **Zakres i odrębność:** P11 porównuje predyktory jakości argumentu, P01 dotyczy osądu odbiorcy. Nie wnioskować o zachowaniu ludzi na podstawie P11.
- **Metodologia:** [kanoniczny protokół](protocol/benchmark.md); jednostka obserwacji to odpowiedź na twierdzenie, resampling po niezależnych tematach lub połączonych komponentach. [Decyzje D01–D09](protocol/design-decisions.md): schemat 2×2, plan kalibracja/train/dev/test 10/30/15/60 niezależnych komponentów po 4 odpowiedzi (460 planowanych, 240 testowych), nie uzyskane N. T02 PARTIAL; brak zweryfikowanego gold Q/R, praw, zgód i zamrożenia.
- **Powiązane MSC:** `MSC-CR-P01`.

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

Nie wskazano konkretnej aplikacji w zatwierdzonej do audytu mapie APP–MSC. Implementacja wymaga odrębnej decyzji.

## Biblioteki

Nie ma udokumentowanej krawędzi APP→LIB dla tej pracy. Potrzebny przegląd potrzeb technicznych przed dodaniem zależności.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
