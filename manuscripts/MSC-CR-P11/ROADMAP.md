# ROADMAP — MSC-CR-P11

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Ustalić odrębność benchmarku od P01; zaproponować jednostkę argumentu, metrykę jakości i retoryki. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Zbudować wersjonowany zbiór z niezależnym kluczem dowodów, prawami do danych i rubryką oceny. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | BLOCKED |
| T03 | Porównać proste baseline i modele na rozłącznych tematach; sprawdzić wrażliwość na styl i przeciek. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | BLOCKED |
| T04 | Raportować zgodność oceniających, kalibrację, błędy i ograniczenia; bez inferencji o zachowaniu ludzi. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.
