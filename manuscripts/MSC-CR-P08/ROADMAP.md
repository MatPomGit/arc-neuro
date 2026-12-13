# ROADMAP — MSC-CR-P08

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować nieujawnione założenia i jakość bezpośredniego uzasadnienia ucznia, nie transfer odroczony. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | GO ([macierz dowodów](protocol/coding.md)) |
| T02 | Opracować rubrykę kodowania naturalnych promptów i uzasadnień; niezależni koderzy, test zgodności i anonimizacja. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | PARTIAL ([protokół](protocol/coding.md)); ocena treściowa i zgodność niezweryfikowane |
| T03 | Po zgodach zebrać odpowiedzi według ustalonego zadania; zapewnić ochronę danych małoletnich. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | BLOCKED |
| T04 | Analizować liczbę założeń i jakość uzasadnienia z kontrolą zagnieżdżenia, długości i poziomu edukacji. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: T02, przegląd techniczny i CI dokładnego HEAD; ocena treściowa i zgodność rzeczywistych koderów nadal niezweryfikowane. Test zgodności rzeczywistych koderów i ocena treściowa wymagają udokumentowanego wykonania; nie rozpoczynać T03 bez zgód. T01: 6 zweryfikowanych rekordów DOI i decyzja GO wyłącznie metodologiczna (2026-12-13). Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

T02 (2026-12-13): [punktacja i metryki](analysis/t02_scoring.py), [fikcyjny bank i testy](analysis/test_t02_scoring.py). Python 3.13.5, `python -m unittest -v test_t02_scoring` w katalogu analysis: 11/11 PASS po korekcie błędnej wartości oczekiwanej ICC z -2 na -3 (MSR=MSC=0; MSE=8; n=3). Blob kodu `c4db9b79e5258a34823cbf1350e84d655550e116`, testów `66e7b9a626cb7232f1a31f53c867f15252658302`; oba zgodne ze zdalnym odczytem. Pięć fikcyjnych przypadków, brak danych empirycznych. Testy obejmują punktację, braki, degenerację, kappa binarną i liniowo ważoną oraz ICC(A,1), nie bootstrap CI ani rzeczywistą rzetelność. Przy braku miary zwracane None, nie zero. T02 PARTIAL; brak niezależnej oceny treściowej, ocen koderów i autoryzacji badań. Nie uruchamiać T03. CI nowego HEAD wymaga weryfikacji.
