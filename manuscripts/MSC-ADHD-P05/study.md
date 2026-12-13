# MSC-ADHD-P05: EEG Muse S Athena zsynchronizowane ze zdarzeniami regulacji

**Program:** `arc-neuro` · **obszar:** `ndd` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `ACTIVE`.

## Projekt badania

**Przedmiot:** EEG Muse S Athena zsynchronizowane ze zdarzeniami regulacji.

- **Proponowany wynik główny:** Nie zatwierdzono wyniku głównego. Kandydackie techniczne miary jakości: rozkład błędu czasowego znaczników względem niezależnego zegara referencyjnego oraz odsetek utraconych okien EEG. Nie są to kliniczne punkty końcowe.
- **Zakres i odrębność:** Wymaga odrębnego przeglądu nowości i porównania ze źródłowym protokołem.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** brak jawnego powiązania w rejestrze.

## Stanowisko badawcze

**`ST-01`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-regulation-mobile`** (`APP-ARC-02`): rola `PRIMARY`, decyzja `SOURCE_VALIDATION`; status repozytorium `PLANNED_NOT_CREATED`.
- **`app-eeg-neurolyze`** (`APP-ARC-03`): rola `SIGNAL_SOURCE`, decyzja `DEVICE_RIGHTS`; status repozytorium `ALTERNATE_EXISTING_APP`, istniejący odpowiednik `eeg-neurolyze`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-regulation-mobile`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-regulation-mobile`, `app-eeg-neurolyze`. Brak potwierdzonej integracji.
- **`lib-sig`**: status `RENAMED_PARTIAL_CORE`, proponowana zależność przez `app-eeg-neurolyze`. Brak potwierdzonej integracji.
- **`lib-sim`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-eeg-neurolyze`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.


## Imported manuscript and scientific contracts

The complete source is [main.tex](main.tex). Prospective manuscript; not a completed study. The following contract snapshots complement the manuscript; their presence does not authorize participant recruitment.

- [contracts/docs/byod_cross_device_benchmark_protocol.md](contracts/docs/byod_cross_device_benchmark_protocol.md)
- [contracts/docs/data_management_plan.md](contracts/docs/data_management_plan.md)
- [contracts/docs/device_profile_specification.md](contracts/docs/device_profile_specification.md)
- [contracts/docs/ethics_safety_regulatory.md](contracts/docs/ethics_safety_regulatory.md)
- [contracts/docs/measurement_and_telemetry.md](contracts/docs/measurement_and_telemetry.md)
- [contracts/docs/sensorimotor_fusion.md](contracts/docs/sensorimotor_fusion.md)
- [contracts/docs/statistical_reporting_policy.md](contracts/docs/statistical_reporting_policy.md)
- [contracts/docs/telemetry_specification.md](contracts/docs/telemetry_specification.md)

## Decyzja metodologiczna T2 (2026-12-13)
Wybrano początek potwierdzonej sekwencji (koniec pierwszego okna) jako główną konwencję T_EEG, potwierdzenie jako analizę uzupełniającą i ścisły horyzont zgodny z P01 (`strict_horizon=True`). Zachowano okno 2 s, krok 1 s, stałą maskę, pełną siatkę PSD, niezależne flagi artefaktów i konserwatywną nieważność wcześniejszej luki; interpolacja mogłaby ukryć pierwszy powrót. Kalibracja: kandydat w=3 wobec 2/4, próg z 90./95. percentyla odległości w niezależnych stabilnych oknach kalibracyjnych; bez strojenia do wyniku behawioralnego. E1: główna miara wykonalności to średnia po dzieciach frakcja wszystkich kwalifikowanych epizodów z ważnym wynikiem EEG (obserwacja lub pełne niepotwierdzenie); cel projektowy >=90%. Nie zamrożono progów, N ani protokołu przed kwalifikacją T1 i kalibracją. Szczegóły: [model](sections/02_measurement_model.tex), [walidacja](sections/05a_validation_extension.tex).

E4.0 R01: rozłączne strumienie dopasowania referencji, estymacji percentyla i kwalifikacji; sześć kandydatów 90/95 × 2/3/4. Bramki: dostępność E1 i potwierdzenia stabilnych sond ≥90%, pokrycie sparowanych potwierdzeń ≥90%, różnica wejścia ≤2 s u ≥90% par potwierdzonych; osobne liczniki i bootstrap dzieci. Dla każdej syntetycznej kontroli braku powrotu ≥200 niezależnych pełnych sekwencji, górna granica dwustronnego 95% PU Wilsona dla fałszywych potwierdzeń wśród ważnych sekwencji ≤0,10; ważne / wszystkie wygenerowane ≥90%. Raportować liczniki wszystkich, ważnych, fałszywie potwierdzonych i nieważnych sekwencji oraz wrażliwość (fałszywie potwierdzone + nieważne) / wszystkie. Brak ważnych sekwencji oznacza nieestymowalność i niezaliczenie bramki. Wybór 90 przed 95, następnie 2 przed 3 przed 4; ponowna kwalifikacja jednego wybranego wariantu na nowym zbiorze. Brak uzyskanych wyników i zamrożenia.
