# Protokół kwalifikacji technicznej

MSC-EEG-P02 · 1.1.0 · Mateusz Pomianek. Źródło oprogramowania to [Neurolyze, fb9191f](https://github.com/MatPomGit/app-eeg-neurolyze/tree/fb9191f2710f642f91b2de60adfaba527a239496). Procedura fizyczna i karta obserwacji pozostają w repozytorium źródłowym, odpowiednio w [runbooku M03](https://github.com/MatPomGit/app-eeg-neurolyze/blob/fb9191f2710f642f91b2de60adfaba527a239496/docs/research/2026-10-16-athena-hardware-validation-runbook.md) i [arkuszu M03](https://github.com/MatPomGit/app-eeg-neurolyze/blob/fb9191f2710f642f91b2de60adfaba527a239496/docs/research/2026-10-16-athena-hardware-validation-worksheet.md).

| Poziom | Wymagany dowód | Stan |
| --- | --- | --- |
| Oprogramowanie | Kwalifikacja typu wejścia, obsługa znaczników, indeksy strumienia | 7 testów offline PASS |
| Powtarzalność akwizycji | Trzy niezależne próby 60 s na backend i obsługiwaną konfigurację | NOT MEASURED |
| Zegar i zdarzenia | Znaczniki referencyjne, offset, dryf, rozkład reszt | NOT MEASURED |
| Kanały i sygnał | Kanały, jednostki, referencja, porównanie z wzorcem | NOT MEASURED |
| Zbiór EEG-BIDS | Oficjalny walidator i odczyt kontrolny konkretnego uprawnionego zbioru fizycznego | NOT VERIFIED |

Jednostką obserwacji jest rozpoczęta próba. W tabeli prób zapisać identyfikator lokalny sesji, konfigurację, backend, planowany czas, przedział obserwowany, podstawę zegara, poprawność archiwum, liczbę poprawnych próbek i status zakończenia. Każdy licznik ma wskazywać źródło, jednostkę i okres oceny. Dla porównań czasowych zapisać też zdarzenie referencyjne, sposób dopasowania, okno dopasowania i niepewność wzorca. Wzorzec i tor sprzętowy weryfikować bez uczestników. Nie publikować surowego BLE, śladów EEG ani adresów sprzętowych.

Przed rozpoczęciem zatwierdzić wzorzec, scenariusz, ryzyko tolerowane dla danego zastosowania i kolejność bloków. Presety inne niż podstawowy mają zastosowanie tylko po potwierdzeniu wsparcia firmware. Analizować wynik każdej konfiguracji, raportować nieudane próby oraz wersje środowiska. Błędy utraty ramek i braki danych oddzielać od niedostępności znacznika referencyjnego. Próby są zbyt małe do wnioskowania o niezawodności wszystkich egzemplarzy. Dłuższe przebiegi kwalifikacyjne wymagają oddzielnego projektu liczebności.

Kontrolę offline odtwarzają testy źródłowe `test_hardware_validation.py`, `test_measured_duplicate_timestamps.py` i `test_athena_index_continuity.py`. Każdy uruchamia się oddzielnie poleceniem `PYTHONPATH=src python -B -m unittest discover -s tests -p 'NAZWA.py'` z katalogu Neurolyze. Oczekiwana liczba przypadków wynosi odpowiednio 2, 2 i 3.

## Decyzja projektowa 2026-12-13
Zachować trzy próby 60 s na ścieżkę i konfigurację jako demonstrację, nie bramkę niezawodności. Jeżeli celem kolejnej fazy jest wykazanie prawdopodobieństwa pełnej sesji powyżej 0,90, wybrać 40 uprzednio zaplanowanych niezależnych prób na kwalifikowaną konfigurację i ścieżkę; przy 40/40 sukcesach dokładna dwustronna dolna granica 95-procentowa wynosi 0,9119 (0,025 do potęgi 1/40). To ilustracyjna bramka przy niezależności i stałym prawdopodobieństwie, nie dowód z wykonanych sesji. Przy zależności między próbami w obrębie dnia lub egzemplarza nie używać bezwarunkowo dwumianowego PU; rozdzielić sesje na dni i jawnie ograniczyć zakres wnioskowania do konfiguracji. Nie wymuszać ponawiania do uzyskania 40 sukcesów. Wzorzec czasu i amplitudy kwalifikować niezależnie, a progi fizyczne ustalić z budżetu błędu konkretnego zastosowania; nie zastępować ich zgodnością backendów.

## Minimalny wariant publikacyjny (22.12.2026)

Decyzja projektowa: demonstracja jednej konfiguracji Muse S Athena (preset p21, latencja domyślna), bez rekrutacji. Jeśli wymagany kontakt elektrod, jedna osoba, np. autor, po właściwym dopuszczeniu; żadnych wniosków o populacji. Trzy pary 60 s niezależnych przebiegów BLE/BrainFlow (6 prób, wszystkie rozpoczęte w mianowniku), naprzemienna kolejność; kontrola GATT i krótkie bierne nasłuchiwanie wcześniej nie wchodzą do mianownika. Nie uruchamiać obu właścicieli połączenia równocześnie, nie ponawiać do sukcesu. Wykonać dokładnie istniejące kroki M03 z przypiętego runbooku, zapisując unikalne nazwy run01–run03, bez wysyłania EEG, BLE, adresu urządzenia ani danych osobowych. Błędy i niepełne dzienniki zachować lokalnie.

Do raportu (wyłącznie zagregowane metadane): identyfikator konfiguracji, wersje, trzy zaplanowane próby każdej ścieżki, status połączenia/odbioru/dekodowania/archiwizacji, osiągnięty czas i pokrycie, liczby z odpowiednim mianownikiem, najdłuższe przerwy i kody awarii. Pełne 3/3 i 3/3 potwierdzą demonstrację w tej konfiguracji, nie niezawodność. Wartości czasu i amplitudy jako błędy względem niezależnego wzorca wymagają dodatkowych danych; brak wzorca ogranicza wnioski do działania technicznego, nie blokuje publikacji wąskiego opisu. 40 prób to opcjonalna faza odrębnego pytania, nie wymaganie.

Jeśli wyniki nie wniosą odrębnego problemu inżynierskiego, dołączyć demonstrację do głównego tekstu publikacji metod P01 zamiast dzielić wkład. Do wykonania potrzebne jest fizyczne urządzenie i autoryzowany lokalny dostęp; w tej iteracji nie przeprowadzono żadnej fizycznej próby.
