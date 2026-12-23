# Roadmap MSC-ADHD-P05

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Stan źródłowy: MANUSCRIPT / ACTIVE. Plan proponowany, nie stanowi zamrożenia protokołu ani autoryzacji akwizycji. Właściciel naukowy: Mateusz Pomianek.

- [ ] T1: E0 badania: potwierdzić dostęp do surowego EEG Muse S Athena, jednostki, utratę pakietów, synchronizację i jitter.
- [ ] T2: Zdefiniować siatkę okien, ich czas końca, progi jakości, referencję i reguły cenzorowania; uzgodnić konwencję z P01.
- [x] T3: Zaimplementować niezależny estymator w Pythonie oraz testy na syntetycznych danych z brakami, nieregularnością i granicami.
- [ ] T4: E1 badania: po technicznym GO i wymaganych zgodach pilotaż pediatryczny, ocena wykonalności i powtarzalności.
- [ ] T5: E2 badania: po GO zamrozić metrykę inkrementalną i plan liczebności; walidacja grupowana, kontrola EMG/ruchu, raport.

Bramka końcowa: udokumentowane dowody, testy na dokładnym SHA, ocena metodologiczna i decyzja właściciela. Statusy naukowe nie zmieniają się automatycznie.

## Uzupełnienia wykonawcze

Źródła: [study.md](study.md), [main.tex](main.tex); powiązane zadania programu: niniejszy plan.

W T1–T3 testować offset, dryf, utratę pakietów i artefakty na syntetycznym replay; kwalifikację fizycznego urządzenia oddzielić od testów syntetycznych. W T5 raportować również błąd synchronizacji i analizę jakości sygnału.

Przed wykonaniem ustalić pierwsze nieukończone zadanie z dostępnych dowodów. Zachować bramki i kolejność T1–T5; nie powielać kolejki Issues. Przed zgłoszeniem artykułu przeprowadzić audyt redakcyjny, kompilację i weryfikację zgodności wniosków z dowodami. Zgłoszenie wymaga odrębnej decyzji.

## Ustalenia wstępne T01/T1 (2026-11-30/12-01)

Wstępna kwalifikacja T1: dostęp do surowego EEG i skalowanie NOT_VERIFIED, synchronizacja PLANNED, kwalifikacja aparatury oraz pomiary jitteru i dryfu NOT_RUN. Dopuszczalna jest walidacja syntetyczna w Pythonie, ale nie zastępuje potwierdzenia fizycznej synchronizacji i dostępu do sygnału Muse S Athena. Techniczne GO pozostaje niepotwierdzone.

Zachowano wyłącznie dostępne streszczenie wcześniejszego przeglądu dokumentacyjnego. Pełna macierz dowodów i pierwotne materiały nie są dostępne; aktualny audyt źródeł i testy nie zostały wykonane. Notatka nie zmienia kryteriów odbioru, statusu naukowego ani zgód.

## Kryteria szczegółowe zachowane w konsolidacji

- EEG synchronization and artifact benchmark: Specify timestamp synchronization, artifact detection and signal-quality thresholds; separate synthetic validation from hardware and participant evidence.

Stan: NOT_VERIFIED do czasu weryfikacji dowodów w odpowiednich etapach. Nie jest to dodatkowa kolejka.

## Dowody syntetyczne T1–T3 (2026-12-02)

Wersja robocza estymatora 0.2.1: lokalny pakiet źródłowy i niezależna weryfikacja E5.0. Zweryfikowano integralność archiwów (7/7 plików źródłowego pakietu, 4/4 pakietu weryfikacji) oraz zgodność wejścia E5: SHA-256 archiwum 893513c6fb41bcbfa5d50ee27f11e4e9e30fe361c3be7041d68edb18841bed81. Zachowany log: 44/44 testy unittest PASS, Python 3.13.5, NumPy 2.3.5. Niezależny log syntetyczny: 4374/4374 kombinacji sekwencji i cenzorowania, 101/101 przypadków powtarzalności próbek, 200/200 konfiguracji stałej referencji, 200/200 przypadków zegara (400 ocen). Łącznie 4875/4875 przypadków. Ziarno 20261202. Logi lokalne, nie CI na SHA repozytorium. Integralność zweryfikowano ponownie, bez powtarzania testów. Źródła i niezależna weryfikacja zachowane w repozytorium: [estymator](analysis/eeg_recovery.py), [weryfikacja](analysis/verify_e5.py), [testy syntetyczne](tests/synthetic/), [log E5](results/verification.txt). Pełny lokalny log unittest zachowany w pakiecie źródłowym; jego SHA-256: 79d5f44ab78ba85f388513a18ed6e16b81adfa0144ad7c88678c650724347acd.

T1: PARTIAL (syntetyczny model afiniczny, niezależne znaczniki, jitter i odrzucanie niespójnych kotwic). Zgodnie z [device_verification.md](device_verification.md) nie przenosić nazw elektrod, referencji ani formatu pakietów ze starszych Muse. Przed akwizycją potwierdzić autoryzowany interfejs Athena, firmware, kanały, jednostki, numerację pakietów i rzeczywistą synchronizację. Proponowana kwalifikacja stanowiskowa bez uczestników: zapisać pary niezależnych znaczników na początku, w trakcie i na końcu sesji, rozłączne zbiory dopasowania i walidacji; raportować liczbę znaczników, medianę, P95 i maksimum błędu bezwzględnego, offset, dryf ppm, duplikaty, utratę pakietów i przerwy po restarcie zegara. Tolerancję 10 ms traktować wyłącznie jako parametr testowy, przed pomiarem uzasadnić próg względem dokładności zdarzeń i planowanej analizy. Brak danych sprzętowych: NOT_RUN, techniczne GO niepotwierdzone.

T2: PARTIAL. [P01: telemetria](../MSC-ADHD-P01/contracts/docs/telemetry_specification.md) definiuje T_rec od początku RECOVERY_MONITORING do wejścia w stabilną sekwencję; [P05: model pomiarowy](sections/02_measurement_model.tex) proponuje potwierdzenie. Propozycja uzgodnienia: zachować oba czasy, w porównaniu głównym użyć wejścia (koniec pierwszego kwalifikującego okna EEG, po retrospektywnym potwierdzeniu); potwierdzenie jako analiza wrażliwości. Nie zamrażać bez decyzji właściciela. Okno 2 s, krok 1 s, przedział półotwarty, brak próbek przed monitoringiem; minimalne pokrycie 95% dla wstępnej bramki, 100% dla PSD; amplituda poniżej 200 µV, minimalna rozpiętość 0,1 µV, maksymalny udział identycznej wartości 95%. Wszystkie wartości robocze, nie kwalifikacja aparatury. Referencja powrotu: kalibracja reguły docelowej, stała maska cech i kalibracja w obrębie serii. Odróżniać brak danych od cenzorowania. Istniejący test statyczny [test_eeg_recovery.py](tests/test_eeg_recovery.py) dopuszcza kandydata po luce; wersja 0.2.1 konserwatywnie oznacza wcześniejszą lukę jako nieważny wynik, jeśli mogła ukryć wcześniejszy powrót. Wymaga rozstrzygnięcia, nie zmieniać dotychczasowego testu przez nadpisanie. Oddzielny czas cenzorowania wejścia (ostatni początek możliwy do potwierdzenia) i potwierdzenia (ostatni koniec okna).

T3: GO syntetyczne, kod i testy zachowane w PR #112; integracja z rzeczywistym potokiem niepotwierdzona. PSD Hann, logarytm mocy pasm, niezmienna referencja, detekcja powrotu i cenzorowania. Zewnętrzne flagi ruchu/EMG są wymagane; brak zwalidowanego automatycznego detektora. R08 i fizyczna część R13 pozostają otwarte. T4/T5 bez GO, brak badań i zgód. Status naukowy oraz wszystkie kryteria T1–T5 bez zmian.

Odczyt uwierzytelniony przywrócony: base main 13a51a9e9018313f85d8d7fdb938a6e1acff3009, poprzedni HEAD PR #112 57efee7d8dc559a959e20e9aa882282d53f77f73. Lokalny checkout/audit-live UNAVAILABLE (DNS github.com); odczyt konektorem nie zastępuje audit-live ani CI. Brak publikacji, akwizycji i zgody na obejście bramek. Ryzyko R1 dokumentacyjne.

Odtworzenie syntetyczne (z katalogu manuskryptu, środowisko Python z NumPy):
```sh
python -B -m unittest discover -s tests/synthetic -p 'test_*.py' -v
python analysis/verify_e5.py
```
Zachowano istniejący test kontraktu w tests/test_eeg_recovery.py; nowe testy w osobnym podkatalogu nie zastępują go. Automatyczne wykrywanie podkatalogów testów przez scripts/run_manuscript_ci.py potwierdzono odczytem kodu; ścieżkę importu dostosowano do jego wywołania. Dodano test uruchamiający niezależny benchmark jako osobny proces. Nie zmieniono manuskryptu ani protokołu.

Integracja: lokalny test w odtworzonej strukturze repozytorium (Python 3.13.5, NumPy 2.3.5) 45/45 PASS w 1,198 s, w tym 44 dotychczasowe testy i jeden test niezależnego benchmarku. Kod estymatora i weryfikatora bez zmian, trzy testy z pakietu zmienione wyłącznie w zakresie importu; zachowane wersje źródłowe w poprzednim commicie e46e6cf00dff9e8d9c9929dc3fd6f9b8a37c4986. [Dowód integracji](results/integration.txt). CI dokładnego HEAD i rewizji merge nadal wymagane. Wspólny manifest CI zawiera NumPy 2.3.5. Bez zmiany workflow, bez dodatkowych zależności.

E4 zbiorcze (02.12.2026): [recenzja PR #112](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6145479416), F03. Estymator przyjmuje pustą jednowymiarową serię okien niezależnie od typu elementów, zwraca invalid_incomplete (lub invalid_telemetry przy braku telemetrii), bez czasu cenzorowania. Niepuste znaczniki nadal muszą być całkowitoliczbowe. Dodano regresje pustych wejść, niezgodnych kształtów i priorytetu telemetrii. Historyczne 45/45 dotyczy poprzedniej rewizji. [CI 46837601743](https://github.com/MatPomGit/arc-neuro/actions/runs/46837601743), HEAD f691f88: 5/5 kontraktowych i 48/48 syntetycznych PASS, także nowe regresje; job anulowany później na LaTeX. T3 GO syntetyczne; T1/T2 PARTIAL, T4/T5 bez GO. Pełny CI i E5 osobno. Bez zmiany konwencji luki, progów, protokołu i zgód.


### T1: przegląd dokumentacyjny 2026-12-03

Źródła producenta: [specyfikacja Athena](https://choosemuse.com/products/muse-s-athena), [platforma badawcza](https://musehealth.ai/pages/platform-data), [SDK i licencje](https://choosemuse.com/pages/developers). Potwierdzenie dokumentacyjne: nominalnie 256 Hz (3,90625 ms między próbkami), cztery kanały pomiarowe AF7, AF8, TP9, TP10, konfiguracja referencyjna z trzema sensorami; siedem sensorów nie oznacza siedmiu kanałów. Producent deklaruje dostęp do surowego EEG przez narzędzia badawcze. Nie potwierdza to dostępu na konkretnym stanowisku ani praw do akwizycji. Preferowany kandydat: SDK producenta; alternatywy nie są zatwierdzone. [Mind Monitor](https://apps.apple.com/us/app/mind-monitor/id988527143) deklaruje obsługę Athena i eksport surowych amplitud; [muse-rs](https://docs.rs/muse-rs/latest/muse_rs/types/struct.DataGap.html) dokumentuje zależne od firmware liczniki podpakietów, co uzasadnia osobną kontrolę utraty danych na poziomie sensora. Nie przyjmować tych opisów jako walidacji własnego sprzętu.

Do odbioru T1 nadal wymagane: wersja firmware i interfejsu, prawa do użycia, mapowanie kanałów i referencji, jednostki oraz przeliczenie, semantyka czasu próbki i licznika pakietów, pomiary strat, jitteru i dryfu wobec niezależnych znaczników. Dokumentacja producenta potwierdza wykonalność koncepcyjną, nie techniczne GO. Status PARTIAL; kwalifikacja stanowiskowa NOT_RUN; bez kontaktu z uczestnikami, wydatków i zamrożenia protokołu. Przegląd źródeł publicznych wykonano 2026-12-03; nie uruchamiano testów sprzętowych ani audit-live.


### T2: rozstrzygnięcia projektowe E1 (2026-12-03)

Przegląd na HEAD 00fa1042914c69d565d2e1bf03f63415b4dba8d6: [model pomiarowy](sections/02_measurement_model.tex), [estymator](analysis/eeg_recovery.py), [test kontraktowy](tests/test_eeg_recovery.py), [kontrakt P01](../MSC-ADHD-P01/contracts/docs/telemetry_specification.md). F01: proponować wejście do potwierdzonej sekwencji jako główną konwencję porównania z P01; czas potwierdzenia jako miarę uzupełniającą. F02: rozróżnić detekcję kandydata po luce (test kontraktowy) od identyfikowalności pierwszego powrotu (estymator); zachować konserwatywną regułę nieważności przy wcześniejszej luce jako kandydacką, nie utożsamiać jej z cenzorowaniem. F03: stała maska i referencja w obrębie serii, brak wymaganej cechy unieważnia okno. Uzgodnić również granicę horyzontu: P01 wymaga potwierdzenia ściśle przed horyzontem, obecny estymator P05 dopuszcza koniec okna równy horyzontowi; różnicę jawnie rozstrzygnąć przed zamrożeniem, nie zmieniać po obejrzeniu wyników. Status PARTIAL, propozycje metodologiczne bez zamrożenia, bez zmiany kodu i bez nowych testów. T1 nadal wymaga kwalifikacji fizycznej.


### T2: kandydacki kontrakt pomiarowy E2 (2026-12-03)

Projekt, nie zamrożony protokół. Siatka: t_k=t_0+L+kS, k>=0, W_k=[t_k-L,t_k), L=2000 ms, S=1000 ms, nominalnie 512 próbek przy 256 Hz, rozdzielczość binów FFT 0,5 Hz. Pokrycie bramki wstępnej >=95%, dla PSD kompletna siatka i niezależne flagi artefaktów; pozostałe robocze progi jak wyżej. Stała maska Q_e oraz referencja kalibracji reguły docelowej w serii; brak wymaganej cechy oznacza nieważne okno, nie zmianę mianownika. D(t_k)=mediana |z_j(t_k)| po j w Q_e; wspólne dodatnie epsilon w aktualnym estymatorze, bez strojenia do wyniku behawioralnego.

F01: czas końca pierwszego okna potwierdzonej sekwencji jako kandydacki główny T_EEG=t_k-t_0; T_confirm=T_EEG+(w-1)S osobno. F02: zachować konserwatywny algorytm: luka przed pierwszym wykrytym kandydatem oznacza invalid_earlier_gap (nawet jeśli w niektórych układach wcześniejszy powrót można wykluczyć); luka bez kandydata oznacza invalid_incomplete; brak wymaganej telemetrii ma priorytet invalid_telemetry. Pełna ważna seria bez potwierdzenia oznacza right_censored, nie imputację powrotu. Luka po już potwierdzonym powrocie nie zmienia jego czasu przy kompletnej wymaganej telemetrii. F04: proponowana zgodność z P01 przez t_k<t_0+H; ostatni dopuszczalny koniec g i ostatni możliwy do potwierdzenia początek g-(w-1)S, oba względem t_0, jako odrębne granice obserwacji. Nie utożsamiać granicy wejścia z administracyjnym horyzontem potwierdzenia. Wymaga co najmniej w dopuszczalnych okien; potwierdzenie dokładnie na H nie jest obserwowane w tej propozycji. Aktualny kod stosuje <=H; nie zmieniono go w E2. Przed akceptacją sprawdzić H na siatce i poza nią, minimalny horyzont, luki, stałą maskę, zachowanie testów kontraktowych i syntetycznych. Nie traktować nakładających się okien jako niezależnych obserwacji.

T2 PARTIAL; kwalifikacja aparatury T1 i decyzja o zamrożeniu nadal wymagane. Bez akwizycji, nowych testów i zmiany statusu naukowego.


### T2: korekta E4 (2026-12-03)

Ujednolicono sekcję modelu pomiarowego z kandydackim kontraktem E2: stała maska, wspólne epsilon, siatka okien, wejście do potwierdzonej sekwencji, konserwatywna klasyfikacja luk i odrębne granice cenzorowania. Estymator udostępnia jawny parametr strict_horizon=True dla proponowanej konwencji P01; domyślny False zachowuje historyczne zachowanie. Dane spoza wybranej siatki są odrzucane. Dodano regresje dla granicy H, horyzontu poza siatką, minimalnej liczby okien, luk i priorytetu telemetrii. Test detekcji kandydata pozostaje bez zmian. Commity 9bb4e32fa9fe5df2768ba802a08d4ed88cdb2b4f, 2a8b21ad70b858602c2cc15c54d25a79a57fd5cf, 643d7ae0e790ebe5c63d732a56a6ac77b4d010f1. T2 PARTIAL; testy nowej rewizji i kompilacja oczekują weryfikacji, brak zamrożenia i pomiarów sprzętowych.


E4 F05 (2026-12-03): zsynchronizowano study.yaml z kandydackim modelem pomiarowym (wejście, potwierdzenie, ścisły horyzont, stała maska i brak danych). Walidacja JSON i zachowania protocol_frozen=false oraz outcomes.primary=null PASS przed zapisem. Commit a3adbe667cd5a23c6438d39e16865f8ae4e91755. CI dokładnego HEAD nadal wymagane; T2 PARTIAL.

### T2/T3: odbiór techniczny istniejącego CI (2026-12-03)

[CI 47110148554, job 144266442445](https://github.com/MatPomGit/arc-neuro/actions/runs/47110148554/job/144266442445): push na main, oczekiwany i rzeczywisty SHA 0f233e6c86fc40b7ca2685b80d4e49c821415030, Python 3.12.3, job SUCCESS. Testy P05: 7/7 kontraktowych (w tym wywołania estymatora strict_horizon dla granicy H, siatki, luk i telemetrii), 48/48 syntetycznych (w tym niezależny benchmark jako podproces); kompilacja main.tex PASS. Porównanie main z HEAD PR #115 b28aae189e39022dc6891d4283cd041fa85faa19 nie wykazało zmian plików P05. Odczyt logu, bez ponownego uruchomienia. PASS dotyczy technicznie sprawdzonej wersji na main, nie CI nowego HEAD PR. T2 PARTIAL: brak decyzji o zamrożeniu i fizycznej kwalifikacji T1. T3 pozostaje GO syntetyczne. T4/T5 bez GO, brak danych empirycznych i zgód. Wstrzymać powtarzanie syntetycznej walidacji przy niezmienionym kodzie; następny merytoryczny warunek to dowody stanowiskowe T1 według device_verification.md.

### T2: decyzja projektowa 2026-12-13
Wybrano wejście, nie potwierdzenie, jako T_EEG; `strict_horizon=True`, 2 s/1 s, stałą maskę i konserwatywną nieważność wcześniejszej luki. Kandydat w=3 porównywany z 2/4, próg z niezależnych stabilnych okien (90./95. percentyl). E1: średnia po dzieciach frakcja ważnych wyników EEG po wszystkich kwalifikowanych zdarzeniach, cel 90%. Uzasadnienie w [modelu](sections/02_measurement_model.tex) i [walidacji](sections/05a_validation_extension.tex). T2 nadal PARTIAL: brak sprzętowego GO, kalibracji, zatwierdzonego N i zamrożenia. Istniejące testy nie są nową kwalifikacją; nie zmieniono kodu ani historycznych wyników.

E4.0 R01: ustalono mierzalne bramki i deterministyczny wybór kandydata EEG, z niezależnym powtórzeniem kwalifikacji; [model](sections/02_measurement_model.tex). Bez wyników i zamrożenia.

E4.0 R2: korekta zapisu matematycznego T_rec i mianownika kontroli negatywnej EEG: odsetek fałszywych potwierdzeń wśród ważnych sekwencji, niezależna bramka dostępności na wszystkich wygenerowanych; raport pełnych liczników i skrajnej wrażliwości. Bez zmiany progów i statusu.

### T1: kwalifikacja istniejącej ścieżki akwizycji (2026-12-14)

Nowy dowód dokumentacyjny: publiczny EEG Neurolyze, SHA d61dd6b008d864d0f04dd6cb1140da022e002b9a ([stan adaptera](https://github.com/MatPomGit/app-eeg-neurolyze/blob/d61dd6b008d864d0f04dd6cb1140da022e002b9a/README.md), [porównanie dekoderów i zegara](https://github.com/MatPomGit/app-eeg-neurolyze/blob/d61dd6b008d864d0f04dd6cb1140da022e002b9a/docs/research/2026-10-16-brainflow-bluemuse-parity.md), [ciągłość indeksów](https://github.com/MatPomGit/app-eeg-neurolyze/blob/d61dd6b008d864d0f04dd6cb1140da022e002b9a/docs/research/2026-10-16-athena-index-continuity.md), [procedura stanowiskowa](https://github.com/MatPomGit/app-eeg-neurolyze/blob/d61dd6b008d864d0f04dd6cb1140da022e002b9a/docs/research/2026-10-16-athena-hardware-validation-runbook.md)). Istnieje adapter BrainFlow i narzędzia diagnostyczne BLE; nie ma potwierdzonego odbioru sprzętowego. Udokumentowana zgodność kodu źródłowego dekoderów: 14-bit, offset 8192, skala 1450/16383 µV/kod; nie jest to potwierdzenie skalowania analogowego, referencji ani mapowania kanałów na stanowisku. Udokumentowany algorytm BrainFlow rekonstruuje czas próbek z czasu hosta i nominalnej częstotliwości; przy niemonotonicznym czasie hosta może zwracać powtórzone znaczniki. Samo ich występowanie nie identyfikuje strat BLE. Diagnostyka indeksów 16-bit rozdziela strumienie, lecz bez kwalifikacji semantyki licznika nie estymuje strat pakietów. Otwarte zadania sprzętowe [#40](https://github.com/MatPomGit/app-eeg-neurolyze/issues/40), [#47](https://github.com/MatPomGit/app-eeg-neurolyze/issues/47), [#48](https://github.com/MatPomGit/app-eeg-neurolyze/issues/48) potwierdzono odczytem 14.12.2026.

Decyzja T1: istniejący adapter jest kandydatem do kwalifikacji, nie zatwierdzonym torem badawczym. Nie traktować jego rekonstruowanego czasu jako niezależnego zegara próbki ani nie wyliczać strat z różnicy liczebności osobnych sesji BLE i BrainFlow. Wykorzystać istniejącą procedurę stanowiskową M03 zamiast budować drugi akwizytor, uzupełniając ją o niezależne znaczniki synchronizacji zgodnie z device_verification.md. Wynik przy nierozstrzygniętej semantyce czasu lub liczników: PARTIAL, brak technicznego GO; brak prawa do analizy nagrań o nieustalonej proweniencji. Nie odczytywano ani nie kopiowano surowego EEG. Bez nowych badań, wydatków, zgód, zmiany statusu i powtarzania testów T3. T2/T4/T5 pozostają zależne od kwalifikacji; po rozliczeniu zapisu dalszą realizację odroczyć do dostępności autoryzowanych dowodów stanowiskowych.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** badanie lub walidacja metodologiczna zgodnie z zakresem zaakceptowanych dowodów. Bramka wejściowa: T1–T5 i końcowy odbiór; sprzęt i synchronizacja referencyjna, brakujące okna, rzeczywiste próby; własne dane tylko w adekwatnej skali inżynieryjnej. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T1–T5 i końcowy odbiór, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
