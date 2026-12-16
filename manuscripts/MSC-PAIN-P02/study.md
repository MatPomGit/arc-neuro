# MSC-PAIN-P02 — Lęk przed szczęściem, przyszłością i unikanie osobistego kosztu

**Program:** `arc-neuro` · **obszar:** `social` · **rodzaj:** `MANUSCRIPT` · **etap katalogowy:** `SYNTHETIC_ONLY`.

Właściciel naukowy (scientific_owner): Mateusz Pomianek.

## Projekt badania

**Przedmiot:** Lęk przed szczęściem, przyszłością i unikanie osobistego kosztu.

- **Wynik główny:** macierz odzyskiwania i pomyłek modeli, log loss w scenariuszach odłożonych, błąd parametrów oraz przedziały niepewności w niezależnie inicjalizowanych symulacjach.
- **Zakres i odrębność:** cztery generatory (niepewność, antycypowana strata, moralne zasługiwanie, niemoralna wartość wysiłku) i model zerowy; odrębność zakresu od P07 uzasadniono w decyzji projektowej z 2026-12-13; niezależny odbiór pozostaje otwarty.
- **Metodologia:** zgodnie z [protokołem](protocol.yaml) krzyżować nagrodę, koszt, niepewność, stratę i zasługiwanie. Wykonane audyty obejmują skończoną siatkę temperatur, nierozpoznawalność skali użyteczności, skorelowany błąd cech, generator mieszany, liczbę powtórzeń i predykcję poza próbą. Uzasadnienie normalizacji, szersza identyfikowalność i pokrycie przedziałów pozostają otwarte.
- **Kryterium NO-GO:** nierozróżnialność generatorów lub parametrów jest wynikiem formalnym, nie dowodem mechanizmu psychologicznego.
- **Dowody:** [TODO](TODO.md) i [ROADMAP](ROADMAP.md) dokumentują historyczny prototyp i audyty eksploracyjne. Odtwarzalność aktualnego SHA, zamrożenie projektu i nowość nadal wymagają odbioru.
- **Powiązane MSC:** P07, porównanie zakresów wymagane przed GO.


## Współdzielone zasoby badawcze

Punktem wyjścia jest [taksonomia P01](../MSC-PAIN-P01/study.md); [ledger odzyskiwania modeli](../../docs/arc-pain/legacy/simulations/results/m02_multiseed_ledger.csv) i [manifest audytu stresowego](../../docs/arc-pain/legacy/simulations/results/m02_stress/manifest.json) dokumentują wyłącznie wyniki syntetyczne. [P07](../MSC-PAIN-P07/study.md) korzysta z ograniczeń identyfikowalności P02, lecz odpowiada na odrębne pytanie. Pełna lista i pochodzenie: [zasoby wspólne](README.md#shared-research-resources).

## Stanowisko badawcze

Aktualny protokół obejmuje wyłącznie symulacje Python. Historyczna propozycja ST-07 nie jest wymaganiem tej pracy. Ewentualne badanie ludzi wymaga osobnego protokołu i GO.

## Aplikacje

Nie wskazano konkretnej aplikacji w zatwierdzonej do audytu mapie APP–MSC. Implementacja wymaga odrębnej decyzji.

## Biblioteki

Nie ma udokumentowanej krawędzi APP→LIB dla tej pracy. Potrzebny przegląd potrzeb technicznych przed dodaniem zależności.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

## Stan realizacji (2026-12-05)

Zachowane eksploracyjne symulacje czterech generatorów, odzyskiwanie modeli i parametrów, ledger 2304 wierszy oraz 1728 dopasowań stresowych. Brak zamrożenia i ludzkiej walidacji. Szczegółowy odbiór i następne zadanie: [ROADMAP.md](ROADMAP.md). Zamrożenie modelu, weryfikacja ledgerów wydaniowych i wyłącznie brakujące kontrole identyfikowalności. Zmiany dokumentacyjne nie zatwierdzają protokołu, rekrutacji ani publikacji.
