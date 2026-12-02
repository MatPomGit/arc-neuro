# MSC-ADHD-P01 — Gra zamkniętej pętli: wyzwanie, regulacja i powrót do celu u dzieci z ADHD

**Program:** `arc-neuro` · **obszar:** `ndd` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `ACTIVE`.

## Projekt badania

**Przedmiot:** Gra zamkniętej pętli: wyzwanie, regulacja i powrót do celu u dzieci z ADHD.

- **Proponowany wynik główny:** Nie określono dotychczas w rejestrze. Należy zdefiniować estymand, miarę i jednostkę analizy przed akwizycją.
- **Zakres i odrębność:** Wymaga odrębnego przeglądu nowości i porównania ze źródłowym protokołem.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** brak jawnego powiązania w rejestrze.

## T02. Projekt konsolidacji pomiaru (E1, 2026-12-03)

Projekt prospektywny, nie zamrożenie empiryczne. Źródłowe kontrakty pozostają podstawą definicji. Należy uzgodnić ich implementację przed T03.

1. Kwalifikacja: jawne przełączenie A/B po kalibracji obu reguł; decyzja przed perturbacją, niezależna od późniejszego recovery. Okno gotowości bieżącej reguły jest odrębne od niezmiennej w sesji referencji kalibracyjnej reguły docelowej. Kandydackie minima i budżet czasu zgodnie z [kontraktem kwalifikacji](contracts/docs/challenge_event_operationalization.md); brak kwalifikacji czasowej nie wyklucza modelu B.
2. Pomiar: zachować cztery modele i istniejące wagi oraz twarde bramki z [rekordu zamrożenia](contracts/docs/phase0_recovery_feature_freeze_template.md). Wybór bez dostępu do wyników zewnętrznych i kontrastów ramion. Konfiguracja syntetyczna nie jest decyzją kliniczną. Przed zamrożeniem rozstrzygnąć regułę potwierdzenia stabilności na granicy horyzontu i ewentualne remisy kandydatów.
3. Estymand mechanistyczny: proponowany kontrast różnicy ograniczonego średniego czasu do recovery (RMST) w ustalonym wspólnym horyzoncie, interwencja minus kontrola; krótszy czas oznacza szybszy powrót zachowania do kryterium, nie dowód regulacji emocji. Wspólna sonda po interwencji, identyczna w obu ramionach, z pomiarem bazowym jako współzmienną. Docelowo równe wagi dzieci, następnie równy udział kwalifikowanych ważnych epizodów w obrębie dziecka; dokładna metoda estymacji, obsługa dzieci bez ważnych epizodów i identyfikowalność wymagają sprawdzenia przed zamrożeniem. Raportować liczbę i przyczyny braku sond oraz zdarzeń według ramienia; kontrast warunkowy nie jest automatycznie efektem ITT.
4. T_rec liczony od RECOVERY_MONITORING do początku potwierdzonej serii stabilności; T_pre i T_total osobno. Brak potwierdzonego powrotu przy kompletnym ważnym pomiarze do limitu oznacza prawostronne cenzorowanie według istniejącego kontraktu. Utrata telemetrii i zmiana kontekstu pomiarowego to odrębne stany, nie odzyskanie ani administracyjne cenzorowanie. Każde przerwanie bezpieczeństwa raportować niezależnie od ważności pomiaru.
5. Kliniczny estymand pilotażu: różnica między randomizowanymi ramionami w wyniku zewnętrznym po interwencji, z korektą bazową i zgodnie z polityką przypisania. EDI Reactivity pozostaje kandydatem; wersja, informant, scoring, polska trafność i responsywność oraz prawa nierozstrzygnięte. Nie zmieniać głównego wyniku badania potwierdzającego na podstawie pilotażu.
6. Odbiór T02: uzgodnić definicje z sekcjami 05 i 07a oraz SAP, ustalić reguły analizy wrażliwości i sprawdzić spójność study.yaml. Kalibracja, prawa do narzędzia, etyka (#45) oraz kwalifikacja urządzeń pozostają otwarte. Nie wykonywać rekrutacji ani pomiarów.

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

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

- [contracts/config/byod_qualification_policy.example.json](contracts/config/byod_qualification_policy.example.json)
- [contracts/config/challenge_eligibility.phase0.example.json](contracts/config/challenge_eligibility.phase0.example.json)
- [contracts/config/controller_rules.example.json](contracts/config/controller_rules.example.json)
- [contracts/config/core_session_state_machine.example.json](contracts/config/core_session_state_machine.example.json)
- [contracts/config/core_task.signal_gate.example.json](contracts/config/core_task.signal_gate.example.json)
- [contracts/config/interaction_safety.phase0.example.json](contracts/config/interaction_safety.phase0.example.json)
- [contracts/config/intervention_manifest.template.yaml](contracts/config/intervention_manifest.template.yaml)
- [contracts/config/phase0_recovery.example.json](contracts/config/phase0_recovery.example.json)
- [contracts/config/recovery_feature_candidates.phase0.json](contracts/config/recovery_feature_candidates.phase0.json)
- [contracts/docs/active_control_specification.md](contracts/docs/active_control_specification.md)
- [contracts/docs/byod_cross_device_benchmark_protocol.md](contracts/docs/byod_cross_device_benchmark_protocol.md)
- [contracts/docs/challenge_event_operationalization.md](contracts/docs/challenge_event_operationalization.md)
- [contracts/docs/core_mvp_specification.md](contracts/docs/core_mvp_specification.md)
- [contracts/docs/core_preregistration_template.md](contracts/docs/core_preregistration_template.md)
- [contracts/docs/core_statistical_analysis_plan.md](contracts/docs/core_statistical_analysis_plan.md)
- [contracts/docs/core_task_specification.md](contracts/docs/core_task_specification.md)
- [contracts/docs/data_management_plan.md](contracts/docs/data_management_plan.md)
- [contracts/docs/device_profile_specification.md](contracts/docs/device_profile_specification.md)
- [contracts/docs/ethics_safety_regulatory.md](contracts/docs/ethics_safety_regulatory.md)
- [contracts/docs/outcome_measure_audit.md](contracts/docs/outcome_measure_audit.md)
- [contracts/docs/phase0_protocol.md](contracts/docs/phase0_protocol.md)
- [contracts/docs/phase0_recovery_feature_freeze_template.md](contracts/docs/phase0_recovery_feature_freeze_template.md)
- [contracts/docs/progression_criteria.md](contracts/docs/progression_criteria.md)
- [contracts/docs/recovery_feature_operationalization.md](contracts/docs/recovery_feature_operationalization.md)
- [contracts/docs/recovery_metric_calibration_plan.md](contracts/docs/recovery_metric_calibration_plan.md)
- [contracts/docs/safety_interaction_rules.md](contracts/docs/safety_interaction_rules.md)
- [contracts/docs/state_machine_specification.md](contracts/docs/state_machine_specification.md)
- [contracts/docs/telemetry_specification.md](contracts/docs/telemetry_specification.md)
- [contracts/schemas/recovery_event.schema.json](contracts/schemas/recovery_event.schema.json)
