# ROADMAP — MSC-NDD-P04 — Triangulacja ocen rodziców i nauczycieli

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Powiązane zadania: Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Przed realizacją odczytaj aktualny protokół, Issues i dowody; nie duplikuj istniejących prac. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-NDD-P04 | Macierz dowodów i GO/NO-GO | brak | NOT_VERIFIED |
| T02 | Zdefiniować wspólne i odmienne konstrukty ocen rodzica i nauczyciela oraz kryterium zewnętrzne. | Jawne definicje i kryteria, zapisane w protokole | T01 GO | BLOCKED |
| T03 | Przygotować model wieloinformatorowy i symulacje niezmienniczości oraz braków. | Reprodukowalna procedura, źródła lub kod Python i testy | T02 | BLOCKED |
| T04 | Opracować protokół sparowanych ocen z ochroną danych dzieci i niezależnym kryterium. | Raport i dowody, wymagane zgody jeśli dotyczy | T03 | BLOCKED |
| T05 | Oszacować trafność przyrostową triangulacji względem pojedynczego informatora. | Wyniki, niepewność i ograniczenia | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: MAE najlepszego zamrożonego modelu jednoźródłowego minus MAE modelu dwuzródłowego. [Manuskrypt](main.tex), [formalny plan](study.yaml). Odrębność i wykonalność T01 nadal do odbioru; nie zmienia statusu naukowego ani zgód.

2026-12-22: uzupełniono model, kryterium, estymand i plan kwalifikacji. Kraemer i in. (2003), DOI 10.1176/appi.ajp.160.9.1566, potwierdzają precedens integracji kontekstów; kandydacki wkład dotyczy benchmarku sparowanej predykcji przy niezależnym dwukontekstowym kryterium i ograniczeniach transportu. T01/HOLD bez zmiany.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** metodologia pomiaru. Bramka wejściowa: T06; niezależne kryterium, rozdzielone osoby i szkoły, porównanie z pojedynczym źródłem; zachować HOLD. Obecne odroczenie/HOLD pozostaje w mocy; kolejne etapy możliwe tylko po dopuszczeniu odpowiedniego zakresu przez właściciela.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
