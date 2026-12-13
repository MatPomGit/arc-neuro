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
