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
3. Estymand mechanistyczny: proponowany kontrast średniego ograniczonego czasu operacyjnego recovery w ustalonym wspólnym horyzoncie, interwencja minus kontrola; krótszy czas oznacza szybszy powrót zachowania do kryterium, nie dowód regulacji emocji. Wspólna sonda po interwencji, identyczna w obu ramionach, z pomiarem bazowym jako współzmienną. Docelowo równe wagi dzieci, następnie równy udział kwalifikowanych ważnych epizodów w obrębie dziecka; dokładna metoda estymacji, obsługa dzieci bez ważnych epizodów i identyfikowalność wymagają sprawdzenia przed zamrożeniem. Raportować liczbę i przyczyny braku sond oraz zdarzeń według ramienia; kontrast warunkowy nie jest automatycznie efektem ITT.
4. T_rec liczony od RECOVERY_MONITORING do początku potwierdzonej serii stabilności; T_pre i T_total osobno. Brak potwierdzonego powrotu przy kompletnym ważnym pomiarze do limitu oznacza administracyjne niepotwierdzenie i wkład horyzontu do ograniczonego czasu operacyjnego, nie zaobserwowany czas odzyskania. Prawostronne cenzorowanie dotyczy czasu do faktycznego potwierdzenia w analizie wrażliwości. Utrata telemetrii i zmiana kontekstu pomiarowego to odrębne stany, nie odzyskanie ani administracyjne cenzorowanie. Każde przerwanie bezpieczeństwa raportować niezależnie od ważności pomiaru.
5. Kliniczny estymand pilotażu: różnica między randomizowanymi ramionami w wyniku zewnętrznym po interwencji, z korektą bazową i zgodnie z polityką przypisania. EDI Reactivity pozostaje kandydatem; wersja, informant, scoring, polska trafność i responsywność oraz prawa nierozstrzygnięte. Nie zmieniać głównego wyniku badania potwierdzającego na podstawie pilotażu.
6. Odbiór T02: uzgodnić definicje z sekcjami 05 i 07a oraz SAP, ustalić reguły analizy wrażliwości i sprawdzić spójność study.yaml. Kalibracja, prawa do narzędzia, etyka (#45) oraz kwalifikacja urządzeń pozostają otwarte. Nie wykonywać rekrutacji ani pomiarów.

### T02. Weryfikacja kontraktów i ryzyka identyfikacji (E2, 2026-12-03)

Porównano konfigurację recovery_feature_candidates.phase0.json, operacjonalizację challenge i recovery (obie części), plan kalibracji, schemat recovery_event 0.6.0 i sekcję 07a manuskryptu. Okna 12/8 i stride 1 oraz wagi są zgodne; plan kalibracji nieprecyzyjnie nazywa referencję pre-challenge. Źródłem normalizacji pozostaje wyłącznie RULE_CALIBRATION reguły docelowej. RMST ważony uczestnikami jest już proponowany w sekcji 07a; E1 go konsoliduje, nie ustanawia nowej hipotezy.

Przed zamrożeniem wymagane są następujące rozstrzygnięcia projektowe:
- Horyzont: zgodnie z kontraktem potwierdzenie następuje ściśle przed granicą c_e; aktualizacja dokładnie na granicy nie kwalifikuje. Nieobliczalna aktualizacja nie potwierdza stabilności; należy przerwać serię, nie pomijać jej w sposób skracający T_rec.
- Początek serii jest obserwowalny retrospektywnie dopiero przy jej potwierdzeniu. Brak potwierdzenia do c_e nie oznacza, że latentny początek serii nastąpił po c_e. Dla analizy głównej proponuje się operacyjny czas do początku serii potwierdzonej w stałym horyzoncie: wartość ograniczona do tau=c_e, z wkładem tau wyłącznie dla w pełni obserwowanego ważnego epizodu bez potwierdzenia. Jest to wkład do ograniczonego czasu, nie zaobserwowany czas odzyskania. Nie stosować naiwnej analizy przeżycia latentnego czasu początku z cenzorowaniem na c_e. Analiza wrażliwości: czas do faktycznego potwierdzenia serii (bez wstecznego datowania), z administracyjnym cenzorowaniem przy tym samym horyzoncie. Zsynchronizowano SAP i sekcję 07a; odbiór metodologiczny pozostaje otwarty.
- Dla wszystkich modeli raportować computability i coverage z mianownikiem wszystkich core-eligible; dodatkowe porównanie cech czasowych na wspólnym podzbiorze timing-qualified. Brak danych nie zmniejsza mianownika twardej bramki. Dla remisu B+S/B+V proponowana kolejność: najpierw niższy odsetek braków, następnie mniejsza najgorsza niestabilność; pełny remis rozstrzygnąć przed danymi na korzyść B+S (mniej wymaganych poprawnych prób GO). Brak obliczalności konstruktu B nie może zostać naprawiony samą cechą czasową.
- Schemat dopuszcza przyczyny cenzorowania związane z przerwaniem; samo dopuszczenie przez JSON Schema nie wystarcza do naukowej klasyfikacji. W podstawowej definicji tylko pełna ważna obserwacja do limitu bez potwierdzenia kwalifikuje się jako administracyjnie niepotwierdzona; w analizie wrażliwości czas do potwierdzenia jest wtedy prawostronnie cenzorowany. Przerwania z nieobserwowalną końcówką oznaczać jako brak/nieważność i raportować osobno, bez imputacji jako niepowodzenie.
- Do T03 przekazać przypadki graniczne: potwierdzenie przed/na/po limicie, przerwa w serii, zmiana kontekstu, utrata telemetrii, brak kwalifikacji timing, brak ważnej sondy, nierówna liczba epizodów. Nie uruchomiono symulacji ani kalibracji w E2.

Powyższe decyzje są propozycją operacyjną przed E3/E4, nie zmianą zamrożonego protokołu. EDI pozostaje niezależnym kandydatem z nierozstrzygniętą polską walidacją i prawami. Nie powtarzano audytu literatury T01.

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
