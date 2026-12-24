# T03: offline technical validation, 2026-12-03

Synthetic configuration only. No playback, physical measurement or participant exposure. The fixture parameters are engineering choices, not a clinical dose.

Digital acceptance: identical dimensions, even alternating channel assignments, exact integer sample markers, silence in C and between pulses, equal cumulative channel and total squared-sample energies in A/B within numerical tolerance, peak ratio sqrt(2), identical normalized single-pulse spectra. Verify both starting sides and reject malformed configuration. Sample markers are planned times, not measured playback timestamps.

Physical acceptance remains NOT_VERIFIED. Before any exposure: independent calibrated ear simulator/coupler appropriate for the headphones, documented calibration and uncertainty, device/OS/audio-route/configuration identification, measured per-ear equivalent and peak sound levels with stated weighting and duration, channel isolation, spectral comparison, level/dose limits and tolerances approved before measurement, independent synchronized acquisition of acoustic onset/offset and monotonic application markers, repeated latency/jitter/drift checks, failure/stop handling. No digital full-scale-to-SPL conversion without calibration. No physical PASS from missing values or a simulated recording. Subjective salience/tolerability requires a separate authorized feasibility procedure. No participant readiness until all applicable safety and ethics gates pass.

Run the fixture with Python and NumPy: python analysis/t03_audio_fixture.py from the manuscript directory. Run tests from the analysis directory: python -m unittest -v test_t03_audio_fixture. T03 remains open.

## E4 local regression evidence (2026-12-03)

Python 3.13.5 / NumPy 2.3.5: 10 tests passed in 0.155 s. Local tested Git blob IDs: generator `3e190708992396f24b190badeb8c059f04f776dc`, tests `59ae0fec1fcdbb98f4ed08b5c89ecc95816727fc`, configuration `71517c562cb2ff77429b2fa8be22e242060d06fa`. Digital squared-sample energy per channel A/B approximately 35.9925, C zero; peak FS A 0.09997633537, B 0.07069394470. No hardware evidence. Input limits are computational guards, not safe listening thresholds.


## Reguła odbioru liczbowego T03 (2026-12-13)

`t03_acceptance.py` przyjmuje dwa słowniki: pomiary (klucz metryki -> value, uncertainty) i uprzednio zatwierdzone limity górne (klucz -> limit). Brak domyślnych wartości. Nie uruchamia dźwięku, nie mierzy aparatury i nie wydaje zgody na ekspozycję.

Dla wartości x, rozszerzonej niepewności U i limitu L: PASS gdy x+U <= L; FAIL gdy x-U > L; INCONCLUSIVE w pozostałych przypadkach przy poprawnym wejściu. Braki lub niepoprawne wartości: NOT_VERIFIED. Wynik zbiorczy przyjmuje pierwszeństwo FAIL, NOT_VERIFIED, INCONCLUSIVE, PASS. Nie jest to automatyczna kwalifikacja fizyczna.

- A_L i A_R oznaczają dwa warianty strony początkowej A; dla obu uszu i wszystkich warunków A_L, A_R, B, C oddzielnie przekazać Leq oraz poziom szczytowy z jawnie określonym ważeniem, czasem i jednostką dB SPL.
- Niedopasowanie energii: bezwzględna różnica poziomów energii A/B dla danego ucha przy równym oknie i odniesieniu, z uwzględnieniem obu stron początkowych. Przesłuch: poziom sygnału niepożądanego względem właściwego w dB, osobno dla obu kierunków; bardziej ujemny oznacza mniejszy przesłuch. Niedopasowanie widmowe: zatwierdzona przed pomiarem nieujemna miara w dB.
- Błąd początku i końca, jitter opóźnienia, dryf i zwłoka zatrzymania w ms: z niezależnej akwizycji i wspólnej podstawy czasu. Definicje metryk, sposób agregacji powtórzeń (konserwatywnie najgorszy przypadek z właściwą niepewnością), liczba powtórzeń, procedura kalibracji, ważenia, tolerancje i poziom ufności niepewności wymagają ustalenia przed pomiarem. Nie uśredniać naruszeń bezpieczeństwa. Pomiary muszą obejmować cały kwalifikowany zestaw konfiguracji, w tym scenariusze stop.
- W zewnętrznym rejestrze stanowiska zachować identyfikację konfiguracji, kalibrację, surowe ślady, przeliczenia, uzasadnienie limitów, niepewność i decyzję osoby odpowiedzialnej. Nie przenosić chronionych danych do publicznego ARC. Ewaluator weryfikuje tylko dostarczone podsumowania; nie weryfikuje ich proweniencji ani dawki kumulowanej, która wymaga osobnego sprawdzenia.

Testy: z katalogu analysis uruchomić `python -m unittest -v test_t03_acceptance`. Lokalne wykonanie Python 3.13.5: 7/7 PASS; dane wyłącznie sztuczne, nie limity bezpieczeństwa. Blob kodu d3c68c074daa3aa1d47e26e419abe748b5453035, testów 41ac6d18dc32ec9d85c74cc9a8816a517bc97213. CI nowego HEAD niezweryfikowane. Brak autoryzacji i pomiarów stanowiska; T03 nadal PARTIAL, ekspozycja NO-GO.


## Agregacja powtórzeń i regresja (2026-12-24)

Dotychczasowy ewaluator przyjmuje pojedyncze podsumowanie, więc nie wykrywa zamiany wyniku najgorszego przypadku na korzystną średnią. Funkcja `evaluate_repeats(repeats, expected_ids, limits)` ocenia każde zadeklarowane powtórzenie oddzielnie tymi samymi uprzednio ustalonymi limitami i niepewnościami, a dla każdej metryki zachowuje najgorszy status w porządku FAIL > NOT_VERIFIED > INCONCLUSIVE > PASS. Znane naruszenie dominuje braki; brakujące powtórzenie wciąż ma status NOT_VERIFIED, nieplanowane identyfikatory oraz zduplikowane identyfikatory planu są odrzucane. Zestaw oczekiwanych identyfikatorów musi wynikać z zewnętrznego, uprzednio zatwierdzonego planu stanowiska. Kod nie ustala minimalnej liczby powtórzeń, limitów ekspozycji, dawki, wag ani konfiguracji i nie może potwierdzić ich autoryzacji lub kompletności fizycznej. Nie używać średniej pomiarów do zastąpienia indywidualnych naruszeń. Niezależnie od wyniku liczbowego physical_qualification to NOT_VERIFIED i participant_ready to false.

Dowód techniczny na podstawie HEAD `6fdd3d9930bfb90e67ef55f99b2743183d53ec87`: Python 3.12.16, NumPy 2.3.5, `python -m unittest -v test_t03_acceptance test_t03_audio_fixture` w katalogu analysis: 23/23 PASS, w tym 13 testów odbioru i 10 niezmienionych testów cyfrowej reprezentacji. Dodano 72 deterministyczne podprzypadki granicy guard-band (dwa rodzaje metryki, dziewięć odchyleń od limitu, cztery niepewności) oraz pięć testów agregacji, braków i tożsamości powtórzeń. Bloby zmienionego kodu `66bcdcbecf503b136ae1ce6348bf2538e8bb607d`, testów `6ff2eaa34e521d0a1a0bfac1e26f45a192bd901e`. Bloby trzech niezmienionych plików cyfrowych są zgodne z E4 powyżej. Wszystkie wartości wyłącznie sztuczne; nie są limitami bezpieczeństwa ani wynikami stanowiskowymi. Brak fizycznego SPL, pomiaru synchronizacji, kalibracji, zatwierdzenia limitów oraz autoryzacji ekspozycji. CI nowego HEAD wymaga potwierdzenia; T03 PARTIAL/BLOCKED, ekspozycja NO-GO.

## Specyfikacja odbioru dokumentacji pomiarowej (2026-12-24)

Przed interpretacją liczbowego raportu sprawdzić, czy dla każdego oczekiwanego powtórzenia istnieje spójny dowód źródłowy, a nie tylko końcowa wartość w słowniku ewaluatora.

| Grupa metryk | Minimalny dowód zewnętrzny |
| --- | --- |
| Poziomy Leq i szczytowe | Identyfikator konfiguracji i toru, niezależne pomiary obu uszu A_L, A_R, B i C; jednostka, ważenie, okno, zakres przyrządu i kalibracja przed i po pomiarze. |
| Niedopasowanie energii i widma | Parowanie pomiarów A_L/B i A_R/B w identycznych oknach dla każdego ucha; zachować gorszy wynik z odpowiadającą mu niepewnością, definicję pasma i miary widmowej. |
| Przesłuch | Oddzielne pary pożądanego i niepożądanego sygnału w obu kierunkach, wspólne odniesienie, zakres dynamiczny i sposób postępowania przy wyniku poniżej zdolności rozdzielczej. |
| Początek, koniec, jitter, dryf i zatrzymanie | Niezależny ślad żądania i odpowiedzi, wspólna oś czasu lub zweryfikowane odwzorowanie zegarów; jednostka, rozdzielczość, definicja estymatora i cenzurowania zdarzeń utraconych lub niewykrytych. |

Przed pomiarami zatwierdzić mapowanie identyfikatorów powtórzeń na konfiguracje i scenariusze. Dla każdej wartości x zachować jednostkę, niepewność U, metodę jej wyznaczenia i poziom pokrycia oraz powiązanie ze źródłowym śladem i wersją analizy. Nie zastępować wartości nieoznaczalnych zerem: brak śladu albo brak uzasadnionej niepewności pozostawia wynik NOT_VERIFIED. Nie traktować powtórzeń wykonanych po zmianie urządzenia, toru, oprogramowania lub kalibracji jako zamienników pierwotnego zestawu; wymagają odrębnej oceny. Ewaluator cyfrowy nie dowodzi kompletności tych dokumentów, bezpieczeństwa ekspozycji ani skuteczności klinicznej. Przedstawione wymagania mają charakter dokumentacyjny, nie są zatwierdzonym planem pomiarów lub ekspozycji.

Historyczny [CI 51493392346](https://github.com/MatPomGit/arc-neuro/actions/runs/51493392346) na HEAD `facc169d2555a3e4873bd6a0258092f681862e55` (job 159134445762) i scaleniu testowym `183dec758509b7ccc1c404342733eef0038bfb2c` (job 159134446158): SUCCESS obu; 23/23 testy P03 i PDF PASS w obu logach. T03 PARTIAL/BLOCKED, ekspozycja NO-GO. Nie przeprowadzono nowych fizycznych pomiarów.
