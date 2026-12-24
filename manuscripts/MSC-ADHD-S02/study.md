# MSC-ADHD-S02 — Reprodukowany schemat zdarzeń recovery i deterministyczny replay

**Program:** `arc-neuro` · **obszar:** `measurement-methods` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `METHODS_DRAFT`.

## Projekt badania

**Przedmiot:** Reprodukowany schemat zdarzeń recovery i deterministyczny replay.

- **Proponowany wynik główny:** Zgodność syntetycznego korpusu: akceptacja 3/3 referencji, odrzucenie 7/7 mutacji i 7/7 właściwych diagnostyk. Jednostka: przypadek testowy. Są to kryteria odbioru, nie wyniki.
- **Zakres i odrębność:** Artykuł metody informatycznej: kontrakt recovery i walidacja syntetyczna, nie badanie skuteczności ani pomiarów ludzi. Relacja do xAPI i xAPI-SG: mapowanie reprezentacji oraz dodatkowe niezmienniki, nie deklaracja niekompatybilności.
- **Metodologia:** ustalone przypadki referencyjne i mutacje, osobne mianowniki dla kolejki, sekwencji i replay; pełna dyskretna dziedzina konfiguracji kontrolera. Wyniki i rewizje w ROADMAP.md i METHOD_VALIDATION_CHECKLIST.md. Brak rekrutacji.
- **Powiązane MSC:** MSC-ADHD-P01 (definicja recovery), P09 (zgodność pomiarowa), P10 (cenzorowanie), R01 (przegląd miar); odrębność opisana w ROADMAP.md.

## Stanowisko badawcze

**`ST-00`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-regulation-mobile`** (`APP-ARC-02`): rola `PRIMARY`, decyzja `SOURCE_VALIDATION`; repozytorium istnieje; źródła prototypu potwierdzone, gotowość badawcza niepotwierdzona.

## Biblioteki

- **`lib-adapt`**: repozytorium istnieje, zawiera migrowane źródła referencyjne; brak potwierdzonej integracji.
- **`lib-events`**: repozytorium istnieje, zawiera migrowane źródła referencyjne; brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.


## Imported manuscript and scientific contracts

The complete source is [main.tex](main.tex). Methods manuscript; synthetic execution evidence is recorded in ROADMAP.md. Clean independent checkout, package archive and scientific review remain pending. The following contract snapshots complement the manuscript; their presence does not authorize participant recruitment.

- [contracts/config/controller_rules.example.json](contracts/config/controller_rules.example.json)
- [contracts/config/core_session_state_machine.example.json](contracts/config/core_session_state_machine.example.json)
- [contracts/docs/challenge_event_operationalization.md](contracts/docs/challenge_event_operationalization.md)
- [contracts/docs/data_management_plan.md](contracts/docs/data_management_plan.md)
- [contracts/docs/recovery_feature_operationalization.md](contracts/docs/recovery_feature_operationalization.md)
- [contracts/docs/state_machine_specification.md](contracts/docs/state_machine_specification.md)
- [contracts/docs/telemetry_queue_contract.md](contracts/docs/telemetry_queue_contract.md)
- [contracts/docs/telemetry_specification.md](contracts/docs/telemetry_specification.md)
- [contracts/schemas/recovery_event.schema.json](contracts/schemas/recovery_event.schema.json)
- [contracts/schemas/telemetry_queue_record.schema.json](contracts/schemas/telemetry_queue_record.schema.json)

Rewizje zależności i ograniczenia audytu T01: [ROADMAP.md](ROADMAP.md). Procedura wykonania: [METHOD_VALIDATION_CHECKLIST.md](METHOD_VALIDATION_CHECKLIST.md). Migrowane skrypty nie stanowią potwierdzonego API bibliotek.

## T02. Protokół zgodności zdarzeń i sekwencji

Wersja robocza 0.1.0, 2026-12-03. Właściciel naukowy: Mateusz Pomianek. Uzupełnienie istniejących kontraktów na potrzeby syntetycznego odbioru S02; nie zamraża protokołu uczestników ani nie zmienia schematów recovery v0.6.0 i kolejki v0.1.

### Jednostki i czas

Rozróżniać podsumowanie recovery (klucz uczestnik, sesja, challenge_event_id), niezmienny event w kopercie kolejki oraz zmienne metadane transportu. Powiązać zdarzenia challenge_started, regulation_action, recovery_assessed i recovery_closed przez identyfikator epizodu. Referencja kwalifikacyjna przed zmianą reguły nie jest referencją recovery z RULE_CALIBRATION. Zachować identyfikator modelu B/B+S/B+V/B+S+V, wersję definicji, kontekst i kwalifikację cech czasowych. Deficyty nieujemne, q = minus ważona suma deficytów; model i wagi zgodne z kontraktem.

Czas naukowy to całkowite nieujemne milisekundy od początku monotonicznego zegara sesji. Dla obserwowanego powrotu: t_challenge <= t_monitor <= t_entry <= t_confirm <= t_monitor + censor_limit_ms. T_pre = t_monitor - t_challenge; T_rec = t_entry - t_monitor; T_total = T_pre + T_rec. Potwierdzenie wymaga całego wymaganego okna kolejnych aktualizacji; nie używać danych po horyzoncie. Czas potwierdzenia nie zastępuje czasu wejścia. Nie porównywać bezpośrednio zegarów niezależnych sesji. Czas ścienny i czas dostarczenia nie są czasem naukowym.

### Niezmienniki sekwencji i kryteria odbioru

| ID | Reguła | Kryterium |
| --- | --- | --- |
| I01 | Tożsamość event_id | Jedno ID identyfikuje jedną niezmienną kopertę naukową; różna treść to konflikt, nie wybór ostatniego zapisu. |
| I02 | Porządek logiczny | Grupować według sesji; po deduplikacji sortować według sequence_number; różne ID z tym samym numerem w sesji to konflikt. |
| I03 | Ciągłość | W zadeklarowanym pełnym zakresie sesji wymagać kolejnych numerów bez luk oraz potwierdzonych granic początku i końca. Zakres ustalać z niezależnego manifestu fixture lub wiarygodnych zdarzeń granicznych; nie wywodzić kompletności jedynie z min/max zaobserwowanych numerów. Nieznane granice oznaczają niepełny dowód. |
| I04 | Czas | W porządku logicznym monotonic_ms jest niemalejący; równe czasy są dozwolone. Regresja czasu jest błędem; nie sortować po czasie w celu jej ukrycia. |
| I05 | Idempotencja | Identyczna koperta po ponownym dostarczeniu daje jedno zdarzenie; porównywać wszystkie pola event, ignorując wyłącznie otoczkę transportową. |
| I06 | Proweniencja | Identyfikatory uczestnika/sesji i zadeklarowana wersja schematu, interwencji oraz konfiguracji muszą odpowiadać manifestowi; nieznana lub niezgodna wersja blokuje replay. |
| I07 | Determinizm | Dwa wykonania na tym samym uporządkowanym wejściu, wersji i konfiguracji dają identyczne wyniki semantyczne, zgodne z oczekiwanym wynikiem referencyjnym. |
| I08 | Braki | Niekompletna telemetria, konflikt lub luka nie stają się automatycznie cenzorowaniem; zachować przyczynę i nie przyznawać PASS pełnej sesji. |

Najpierw walidować strukturę i semantykę pojedynczych rekordów, następnie tożsamość, deduplikację, porządek, granice i czas; dopiero potem odtwarzać decyzje. W przypadku konfliktu, nieznanych granic lub luki zachować diagnostykę i zablokować pozytywny wynik pełnego replay. Nie utożsamiać istniejącego referencyjnego replay pojedynczej decyzji z implementacją replay całej sesji. Testy sekwencji I01–I08 są wymaganiami T03–T04, nie potwierdzonymi możliwościami aktualnej biblioteki.

### Stany końcowe

Dopuszczalne trójki (recovery_data_valid, recovery_observed, right_censored): (true,true,false), (true,false,true), (false,false,false). Dla obserwowanego powrotu wymagane kompletna telemetria, ważny kontekst, null invalid_reason i censor_reason oraz spójne czasy. Dla cenzorowania wymagane ważny kontekst, kompletna telemetria, jawny censor_reason oraz null dla czasu wejścia, potwierdzenia, T_rec i T_total. Pełne okno bez potwierdzenia oznaczać event_window_end. Wcześniejsze zakończenie (participant_stop, safety_stop, session_end lub inna przewidziana przyczyna) nie jest pełnym horyzontem; cenzorowanie dopuszczalne tylko przy wiarygodnie znanym rzeczywistym końcu obserwacji i ważnym pomiarze do tej chwili. Jeśli brak tych informacji, nie wyprowadzać liczbowego czasu cenzorowania ani nie zastępować go limitem; klasyfikować jako nieustalony dla analizy czasu. Schemat v0.6.0 sam nie wymaga jawnego pola rzeczywistego czasu cenzorowania; jego udowodnienie wymaga sekwencji i protokołu. Nie zakładać niezależności cenzorowania. Nieważny pomiar: brak obserwacji i cenzorowania, jawny invalid_reason, null czasów wejścia, potwierdzenia, T_rec i T_total; przy niekompletnej telemetrii co najmniej jeden kod braków. Zmiana kontekstu pomiarowego może unieważnić kompletny rekord; transportowy błąd nie jest sam przez się brakiem naukowym. STOP jest niezależnym zdarzeniem bezpieczeństwa; nie unieważnia automatycznie już prawidłowo zamkniętego powrotu.

### Odbiór

Oddzielnie raportować akceptację referencji (3 przypadki), odrzucenie mutacji (7), specyficzność diagnostyk (7), zgodność replay i idempotencję. Dla każdego przypadku identyfikator, oczekiwany i obserwowany wynik, diagnostyka, przypięte źródła i środowisko. Przypadki I01–I08 obejmują identyczny duplikat, konflikt ID, konflikt numeru, zmienioną kolejność dostarczenia, lukę wewnętrzną, brak granicy sesji, równe i cofające się czasy oraz niezgodną wersję. Oczekiwania zapisać przed wykonaniem. Nie rozszerzać pierwotnego mianownika 3/7 o testy sekwencji. Brak wykonania oznacza NOT_RUN. Poprawność reprezentacji nie dowodzi trafności konstruktu, skuteczności klinicznej ani gotowości do akwizycji.
