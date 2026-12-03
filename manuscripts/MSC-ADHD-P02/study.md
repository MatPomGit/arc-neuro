# MSC-ADHD-P02 — Wartość inkrementalna zachowania twarzy względem telemetrii zadania

**Program:** `arc-neuro` · **obszar:** `ndd` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `ACTIVE`.

## Projekt badania

**Przedmiot:** Wartość inkrementalna zachowania twarzy względem telemetrii zadania.

- **Proponowany wynik główny:** Definicję proponowanego estymandu, miary i jednostki analizy zawierają [plan analizy](sections/04_analysis.tex) oraz jego [podsumowanie](study.yaml). Protokół nie został zamrożony.
- **Zakres i odrębność:** P01 bada mechanizm powrotu do kryterium zachowania i efekt interwencji; P02 bada przyrost trafności predykcji deklarowanej trudności. Zgodność dokumentacyjna warunkowa; wspólna próba nie jest niezależną replikacją.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** [MSC-ADHD-P01](../MSC-ADHD-P01/study.md), powiązanie metodologiczne bez zmiany rejestru własności.

## Harmonogram fazy A

Przed sesją ustala się listę stacjonarnych bloków pomiarowych i jedną okazję check-in na koniec każdego z nich, niezależnie od sygnału kamery, predyktorów i wyniku. Pytanie kandydackie: „Czy ten blok był łatwy, w sam raz, czy za trudny?”. Nie przerywa się otwartego challenge/recovery; w razie przeszkody bezpieczeństwa lub niezamkniętego epizodu okazja jest pomijana z zapisaną przyczyną, bez zastępowania jej późniejszą. Odpowiedź jest dobrowolna. Dodatkowe pytania bezpieczeństwa i spontaniczne nie są okazjami głównymi. Liczba i długość bloków, brzmienie i pozycje odpowiedzi wymagają walidacji Phase 0.

Czas monotoniczny sesji w ms: koniec okna, najpóźniejsza próbka i dostępność obliczonej cechy muszą ściśle poprzedzać prezentację pytania. Oba modele korzystają z identycznych informacji wspólnych; kamera nie steruje adaptacją ani harmonogramem. Odpowiedź może wpływać na zwykłą politykę P01 po predykcji. Odmowa kamery nie wyklucza z P01. Raportuje się liczby okazji planowanych, prezentowanych, etykietowanych i kwalifikowanych do sparowanej analizy; brak odpowiedzi nie oznacza łatwego bloku. T2 obejmuje wpływ ekstraktora na timing BYOD, zmianę profilu urządzenia i ponowną kwalifikację. Nie utrwala się surowych klatek ani identyfikatorów twarzy.

Plan prospektywny, bez zamrożenia, zgody na akwizycję lub dowodu gotowości aplikacji. Szczegóły analizy: [sekcja 04](sections/04_analysis.tex).

## Stanowisko badawcze

**`ST-02`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-regulation-mobile`** (`APP-ARC-02`): rola `PRIMARY`, decyzja `SOURCE_VALIDATION`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-regulation-mobile`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-regulation-mobile`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.


## Imported manuscript and scientific contracts

The complete source is [main.tex](main.tex). Prospective manuscript; not a completed study. The following contract snapshots complement the manuscript; their presence does not authorize participant recruitment.

- [contracts/docs/core_statistical_analysis_plan.md](contracts/docs/core_statistical_analysis_plan.md)
- [contracts/docs/data_management_plan.md](contracts/docs/data_management_plan.md)
- [contracts/docs/ethics_safety_regulatory.md](contracts/docs/ethics_safety_regulatory.md)
- [contracts/docs/local_facial_feedback.md](contracts/docs/local_facial_feedback.md)
- [contracts/docs/measurement_and_telemetry.md](contracts/docs/measurement_and_telemetry.md)
- [contracts/docs/safety_interaction_rules.md](contracts/docs/safety_interaction_rules.md)
- [contracts/docs/statistical_reporting_policy.md](contracts/docs/statistical_reporting_policy.md)
- [contracts/docs/telemetry_specification.md](contracts/docs/telemetry_specification.md)
