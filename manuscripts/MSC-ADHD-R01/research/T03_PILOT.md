# T03: pilotaż ekstrakcji

2026-12-03. Rewizja wejściowa 9f6b75bf6151f7fbf01c0b8c90cede8f85157089. [Macierz CSV](T03_PILOT_EXTRACTION.csv) wykorzystuje dokładnie 28 pól [schematu](../extraction_schema.csv). Cztery rekordy pochodzą z [audytu T02](T02_SOURCE_AUDIT.md), nie z odzyskanego pełnego korpusu. Jeden wiersz na rekord bibliograficzny; rodzina miary główna dla pilotażu, bez twierdzenia o kompletnej ekstrakcji wszystkich wyników.

## Procedura

Zachować ID i DOI, zidentyfikować perturbację, początek, stan odniesienia, rodzinę miar, regułę końca, stabilizację, cenzorowanie i braki. NOT_VERIFIED oznacza pole niezweryfikowane w dostępnym audycie; NOT_ESTABLISHED oznacza brak ustalonej reguły w materiale wykorzystanym do pilotażu, nie dowód jej nieobecności w całej publikacji. Nie zastępować tych kodów zerem. Indeks próby i opóźnienie eksperymentalne nie są rozdzielczością fizycznego zegara. Wyniki empiryczne dotyczą trajektorii lub kontrastów; nie wyznaczono indywidualnych czasów recovery. Propozycje przyszłych metod pozostają poza wierszami empirycznymi.

Kontrola przy tworzeniu: zgodność liczby pól i unikalność czterech ID. Testy Python i ponowna kontrola źródeł przewidziane w E2. Nie zmieniono protokołu, liczebności PRISMA ani zależności T03. T03 pozostaje BLOCKED w pełnym zakresie.

## E2: walidacja, 2026-12-03

Na podstawie HEAD fcb8edc7241c1bd61612e91fb0e6426e290128be odtworzono lokalnie dwa pliki, sprawdzając zgodność SHA blob: schemat 7289e5eeac7d3f9e1d6d9776eed6d06a3159baf5 i macierz 9820daa4543308972c3e8b82d81c3ebfe50475fc. Python 3.13.5: 6/6 testów PASS (schemat, rekordy, komórki, kody nieustalonych reguł, rodziny miar, proweniencja). Wersję testu z dostosowanymi ścieżkami zapisano w test_t03_pilot.py (commit d71d7d534773b5fa41f554f5cfe078004050acea). Uruchomienie z katalogu repozytorium: `python manuscripts/MSC-ADHD-R01/research/test_t03_pilot.py -v`. Lokalny test wykonano na kopiach o identycznych SHA blob, przed dostosowaniem ścieżek do repozytorium. Nie jest to dowód CI ani niezależna weryfikacja pełnych tekstów. Nie zmieniono protokołu, zależności T03 ani formalnych liczebności PRISMA. Pełne T03 BLOCKED.
