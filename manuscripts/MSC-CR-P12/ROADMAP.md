# ROADMAP — MSC-CR-P12

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Odczytać novelty.md i protocol.md; utrzymać IDEA_REVIEW, zweryfikować odrębność wobec P01/P06 i uzyskać GO. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Zachować proponowany estymand: różnica zmian d′ od baseline do dnia 14, uśredniona po dwóch nietrenowanych dziedzinach; zweryfikować plan randomizacji i mocy. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | BLOCKED |
| T03 | Walidować równoważność bodźców, pomiar d′ i brak przecieku między domenami; pomiary dopiero po zgodach. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | BLOCKED |
| T04 | Analizować zgodnie z protocol.md, raportować niepewność, odchylenia i brak transferu, jeśli wystąpi. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.
