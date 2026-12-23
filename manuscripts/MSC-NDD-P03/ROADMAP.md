# ROADMAP — MSC-NDD-P03 — Niezgodności między obserwatorami jako informacja zależna od kontekstu

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Powiązane zadania: Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Przed realizacją odczytaj aktualny protokół, Issues i dowody; nie duplikuj istniejących prac. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-NDD-P03 | Macierz dowodów i GO/NO-GO | brak | NOT_VERIFIED |
| T02 | Zdefiniować niezgodność obserwatorów jako potencjalną interakcję osoby, kontekstu i oceniającego. | Jawne definicje i kryteria, zapisane w protokole | T01 GO | BLOCKED |
| T03 | Symulować wielopoziomowy model oceny i warunki identyfikowalności źródeł wariancji. | Reprodukowalna procedura, źródła lub kod Python i testy | T02 | BLOCKED |
| T04 | Zaplanować niezależne, równoległe oceny i kontrolę rzetelności; dane tylko po zgodach. | Raport i dowody, wymagane zgody jeśli dotyczy | T03 | BLOCKED |
| T05 | Porównać model kontekstowy z modelem traktującym rozbieżność jako szum. | Wyniki, niepewność i ograniczenia | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: Sparowana różnica prawdopodobieństwa rozbieżności ocen. [Manuskrypt](main.tex), [formalny plan](study.yaml). Odrębność i wykonalność T01 nadal do odbioru; nie zmienia statusu naukowego ani zgód.

2026-12-22: rozwinięto model porządkowy, formalny estymand i plan kwalifikacji w źródle. De Los Reyes i in. (2009), DOI 10.1007/s10802-009-9307-3, stanowi empiryczny precedens zależności kontekstowej, więc sam efekt rozbieżności nie jest nowością. Kandydat na wkład: skrzyżowany kontrast oraz warunki identyfikacji i niepewności przy wspólnej skali. T01/HOLD bez zmiany, dostępność legalnych danych otwarta.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** metodologia pomiaru. Bramka wejściowa: T06; rozdzielenie kontekstu i obserwatora; zachować HOLD, brak danych nie jest zgodnością. Obecne odroczenie/HOLD pozostaje w mocy; kolejne etapy możliwe tylko po dopuszczeniu odpowiedniego zakresu przez właściciela.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
