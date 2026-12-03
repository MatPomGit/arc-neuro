# T03: pilotaż ekstrakcji

2026-12-03. Rewizja wejściowa 9f6b75bf6151f7fbf01c0b8c90cede8f85157089. [Macierz CSV](T03_PILOT_EXTRACTION.csv) wykorzystuje dokładnie 28 pól [schematu](../extraction_schema.csv). Cztery rekordy pochodzą z [audytu T02](T02_SOURCE_AUDIT.md), nie z odzyskanego pełnego korpusu. Jeden wiersz na rekord bibliograficzny; rodzina miary główna dla pilotażu, bez twierdzenia o kompletnej ekstrakcji wszystkich wyników.

## Procedura

Zachować ID i DOI, zidentyfikować perturbację, początek, stan odniesienia, rodzinę miar, regułę końca, stabilizację, cenzorowanie i braki. NOT_VERIFIED oznacza pole niezweryfikowane w dostępnym audycie; NOT_ESTABLISHED oznacza brak ustalonej reguły w materiale wykorzystanym do pilotażu, nie dowód jej nieobecności w całej publikacji. Nie zastępować tych kodów zerem. Indeks próby i opóźnienie eksperymentalne nie są rozdzielczością fizycznego zegara. Wyniki empiryczne dotyczą trajektorii lub kontrastów; nie wyznaczono indywidualnych czasów recovery. Propozycje przyszłych metod pozostają poza wierszami empirycznymi.

Kontrola przy tworzeniu: zgodność liczby pól i unikalność czterech ID. Testy Python i ponowna kontrola źródeł przewidziane w E2. Nie zmieniono protokołu, liczebności PRISMA ani zależności T03. T03 pozostaje BLOCKED w pełnym zakresie.

## E2: walidacja, 2026-12-03

Na podstawie HEAD fcb8edc7241c1bd61612e91fb0e6426e290128be odtworzono lokalnie dwa pliki, sprawdzając zgodność SHA blob: schemat 7289e5eeac7d3f9e1d6d9776eed6d06a3159baf5 i macierz 9820daa4543308972c3e8b82d81c3ebfe50475fc. Python 3.13.5: 6/6 testów PASS (schemat, rekordy, komórki, kody nieustalonych reguł, rodziny miar, proweniencja). Wersję testu z dostosowanymi ścieżkami zapisano w test_t03_pilot.py (commit d71d7d534773b5fa41f554f5cfe078004050acea). Uruchomienie z katalogu repozytorium: `python manuscripts/MSC-ADHD-R01/research/test_t03_pilot.py -v`. Lokalny test wykonano na kopiach o identycznych SHA blob, przed dostosowaniem ścieżek do repozytorium. Nie jest to dowód CI ani niezależna weryfikacja pełnych tekstów. Nie zmieniono protokołu, zależności T03 ani formalnych liczebności PRISMA. Pełne T03 BLOCKED.

## E3: przegląd krytyczny, 2026-12-03

Rewizja wejściowa 5f7513d09e170b7a35231fed5d71e0f5c0c91c5b. Przegląd dokumentacyjny macierzy, kodu testu i protokołu, nie nowa niezależna ekstrakcja pełnych tekstów.

| Problem | Ocena | Korekta do E4 |
| --- | --- | --- |
| Początek recovery a początek pojedynczego RT | PARTIAL | Altmann 2007: koniec przerwania jest początkiem trajektorii; kolejne RT są odstępami między odpowiedziami, nie nowymi początkami recovery. |
| Rozdzielczość pomiaru a oś obserwacji | PARTIAL | Indeks prób i cztery opóźnienia eksperymentalne nie ustalają rozdzielczości zegara. Pole sampling_resolution kodować NOT_VERIFIED, opis osi zachować w notes lub endpoint_formula_or_rule. |
| Stan referencyjny | PARTIAL | Rozróżnić późniejsze pozycje i warunki porównawcze od indywidualnego poziomu sprzed perturbacji. Nie wyprowadzać stabilizacji z nieistotności kontrastu. |
| Populacja | PARTIAL | Określenie University students dla dwóch rekordów Altmann nie ma jawnego uzasadnienia w audycie T02. Do weryfikacji źródłowej; bez dowodu zastąpić Humans i oznaczyć szczegóły NOT_VERIFIED. |
| Reguły końca i cenzorowanie | PASS pilotażowe | NOT_ESTABLISHED nie oznacza braku reguły w całej publikacji ani zaobserwowanego zdarzenia powrotu. |
| Testy | PARTIAL | Testy sprawdzają kontrakt migawki czterech rekordów, nie prawdziwość twierdzeń ani ogólną poprawność ekstrakcji. Nazwa test_no_fabricated_terminal_rules sugeruje silniejszą gwarancję niż asercje; zmienić na test_unestablished_terminal_rule_codes. |

Nie modyfikować kanonicznego schematu ani protokołu. E4: skorygować przypisanie osi i początku, ostrożnie zakodować populację, poprawić nazwę testu i uruchomić dokładny zapisany test na zweryfikowanych plikach. Pełne T03 BLOCKED, T02 PARTIAL. Brak podstaw do syntezy ilościowej lub odblokowania T04.

## E4: korekta i test, 2026-12-03

Skorygowano początek trajektorii i osobno regułę pomiaru RT, stan referencyjny i niezweryfikowane cechy populacji. Rozdzielczość zegara NOT_VERIFIED; zachowano osie obserwacji w opisie miary. Zmieniono nazwę testu kodów końca i dodano test rozdzielenia osi od rozdzielczości. Python 3.13.5: 7/7 PASS na trzech lokalnie odtworzonych plikach, których SHA blob potwierdzono: schemat 7289e5eeac7d3f9e1d6d9776eed6d06a3159baf5, macierz 716614d213625b57aa1e075bb0734c6fcd97a139, test 8ee7c88a0d96026d8e6fc25f1fcb63158a042aa0. Rewizja testu 07f15d4eefbaaff9d4d4880ae3952b6adb7e67ca. Uruchomiono dokładny zapisany test, bez zmiany ścieżek. Test strukturalny, nie niezależna weryfikacja publikacji. Protokół i schemat bez zmian. Pełne T03 BLOCKED, T02 PARTIAL; brak pełnego CI i audit-live.
