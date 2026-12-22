# MSC-EEG-P01 — Source-relative semantic verification of EEG workflows: a reproducible benchmark of Neurolyze

**Program:** `arc-neuro` · **obszar:** `eeg-measurement-workflow-reproducibility` · **rodzaj:** `IDEA` · **etap źródłowy:** `PROPOSED`.

## Projekt badania

**Przedmiot:** Source-relative semantic verification of EEG workflows: a reproducible benchmark of Neurolyze.

- **Proponowany wynik główny:** Zgodność PSD i mocy alfa z SciPy w 18 syntetycznych przypadkach o jawnych parametrach.
- **Zakres i odrębność:** Weryfikacja oprogramowania. Kwalifikacja urządzenia pozostaje w MSC-EEG-P02.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Wykonane wyniki techniczne opisano w main.tex oraz plikach benchmarków. Nie wykonano badania populacyjnego.
- **Powiązane MSC:** brak jawnego powiązania w rejestrze.

## Stanowisko badawcze

**`ST-01`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-eeg-neurolyze`** (`APP-ARC-03`): rola `PRIMARY`, decyzja `SOURCE_VALIDATION`; status repozytorium `ALTERNATE_EXISTING_APP`, istniejący odpowiednik `eeg-neurolyze`.

## Biblioteki

- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-eeg-neurolyze`. Brak potwierdzonej integracji.
- **`lib-sig`**: status `RENAMED_PARTIAL_CORE`, proponowana zależność przez `app-eeg-neurolyze`. Brak potwierdzonej integracji.
- **`lib-sim`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-eeg-neurolyze`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Źródłowe materiały rozwija publiczny projekt [`app-eeg-neurolyze`](https://github.com/MatPomGit/app-eeg-neurolyze); oryginalny identyfikator `software-methods`.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

22.12.2026: opisano formalny estymator Welcha i kontrakty numeryczny, archiwalny i BIDS według przypiętego kodu. Historia 18 przypadków pozostaje bez zmian; brak nowego replay, walidacji sprzętu i BIDS.

22.12.2026 (1.3.0): odtworzono wyniki syntetyczne, porównano 128 widm w dwóch publicznych zapisach PhysioNet oraz wykonano trzy kontrolowane mutacje syntetycznego BIDS. Wyniki w real-eeg-benchmark.json i bids-semantics.json. Brak badania ludzi i fizycznej kwalifikacji Muse Athena.

22.12.2026 (1.5.0): ponowne porównanie EDF uwzględnia medianę, P95, RMSE i ułamek tolerancji; dodatkowy BIDS sprawdza metadane częstotliwości, jednostki, próbkę zdarzenia i skończoność czasu. 7/7 usterek wykrytych, 3/3 kontroli zaakceptowanych, sześć usterek bez błędów walidatora. Parametry i pełne zależności przypięte. Brak pomiaru fizycznej synchronizacji.
