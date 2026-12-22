# ROADMAP — MSC-EEG-P01

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: PROPOSED; bez zmiany statusu ani zgód. Przed realizacją uzgodnić aktualne Issues, protokół i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość publikacji metod oprogramowania i istniejące dowody zgodności PSD/mocy alfa ze SciPy w 18 syntetycznych przypadkach. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Przypiąć wersje, parametry i tolerancje testów; rozszerzyć przypadki graniczne bez zmiany pierwotnego benchmarku. | Jawny protokół, mierzalne kryteria, reprodukowalny kod Python i testy | T01 GO | BLOCKED |
| T03 | Odtworzyć benchmark na niezależnym środowisku, raportować błędy i ograniczenia; nie deklarować kwalifikacji urządzeń, która należy do P02. | Raport dowodów, niepewności i ograniczeń; wymagane zgody | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: utrzymać walidację oprogramowania i istniejący benchmark 18 przypadków; odrębna rozszerzona kontrola granic i niezależny replay/eksport BIDS. [Manuskrypt](main.tex). T01 do odbioru; nie odtwarzano benchmarku w tej iteracji ani nie kwalifikowano sprzętu.

22.12.2026: T01 częściowa dokumentacyjna ocena: przypięty kod welch_psd, compare_resting_alpha i historyczny CSV potwierdzają zakres porównania z SciPy, bez deklaracji nowego algorytmu. Zweryfikowany alias app-eeg-neurolyze, ten sam identyfikator repozytorium i commit. Rozwinięto formalizację, granice FFT/nieregularności i trzy osobne kontrakty walidacji. Nieskończony względny wynik dla EO=0 wymaga odrębnej kwalifikacji raportowania. Nie odtworzono deterministycznego benchmarku ani nie zweryfikowano eksportu BIDS; T01 NOT_VERIFIED, T02/T03 bez zmiany.
