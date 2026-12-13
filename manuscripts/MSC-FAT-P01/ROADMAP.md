# ROADMAP — MSC-FAT-P01

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zweryfikować prospekt main.tex, operacjonalizację zmęczenia i czasową dynamikę uwagi oraz kontroli wykonawczej. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Wybrać narzędzia i zaplanować model powtarzanych pomiarów, rozdzielając zmęczenie od praktyki; symulować moc. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | BLOCKED |
| T03 | Ustalić tolerancję sesji, pilotaż i zgodę etyczną; nie rozpoczynać akwizycji bez GO. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | BLOCKED |
| T04 | Oszacować trajektorie i niepewność oraz wrażliwość na kolejność, braki i kompromis szybkość–dokładność. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: Pilotaż 20, 6 bloków SART, trend czasu jako główny cel, 5 pp jako scenariusz planowania. Szczegóły main.tex i study.yaml. Bez nowej walidacji, zamrożenia i zgód; T01 do odbioru.
