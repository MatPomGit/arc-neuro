# ROADMAP — MSC-CR-P08

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować nieujawnione założenia i jakość bezpośredniego uzasadnienia ucznia, nie transfer odroczony. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | GO ([macierz dowodów](protocol/coding.md)) |
| T02 | Opracować rubrykę kodowania naturalnych promptów i uzasadnień; niezależni koderzy, test zgodności i anonimizacja. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | PARTIAL ([protokół](protocol/coding.md)); ocena treściowa i zgodność niezweryfikowane |
| T03 | Po zgodach zebrać odpowiedzi według ustalonego zadania; zapewnić ochronę danych małoletnich. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | BLOCKED |
| T04 | Analizować liczbę założeń i jakość uzasadnienia z kontrolą zagnieżdżenia, długości i poziomu edukacji. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: T02, ocena techniczna rubryki, przypadki syntetyczne i weryfikacja metryk. Test zgodności rzeczywistych koderów i ocena treściowa wymagają udokumentowanego wykonania; nie rozpoczynać T03 bez zgód. T01: 6 zweryfikowanych rekordów DOI i decyzja GO wyłącznie metodologiczna (2026-12-13). Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.
