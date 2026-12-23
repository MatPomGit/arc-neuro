# ROADMAP — MSC-SAPIENS-P03

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: IDEA_HOLD; bez zmiany statusu ani zgód. Brak zweryfikowanego dedykowanego Issue w tej iteracji. Przed realizacją uzgodnić aktualne Issues, protokół i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Utrzymać HOLD; zdefiniować odbiór nagrań humanoida, odrębność od bezpośredniej interakcji P01 i ewentualne prawa do bodźców. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Przygotować sparowane scenariusze wideo, kontrolę wyglądu i zachowania oraz niezależną walidację bodźców. | Jawny protokół, mierzalne kryteria, reprodukowalna procedura lub kod Python | T01 GO | BLOCKED |
| T03 | Po GO i zgodach ocenić reakcje obserwatorów, zależność między bodźcami i uczestnikami oraz ograniczenia generalizacji na realną interakcję. | Raport dowodów, niepewności i ograniczeń; wymagane zgody | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: Marginalna różnica prawdopodobieństwa rozpoznania celu ruchu. [Manuskrypt](main.tex), [formalny plan](study.yaml). HOLD zachowany do audytu źródeł i kwalifikacji T01; nie zmienia statusu ani zgód.

2026-12-22: rozwinięto model czytelności, kandydacki bank i kwalifikację, estymand logistyczny, plan symulacji; źródło Dragan et al. (2013). HOLD/NOT_VERIFIED bez zmian, brak praw i potwierdzonych klipów. T02 nadal BLOCKED.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T04; reakcje obserwatorów, zależność między bodźcami i uczestnikami oraz granice generalizacji na realną interakcję. Obecne odroczenie/HOLD pozostaje w mocy; kolejne etapy możliwe tylko po dopuszczeniu odpowiedniego zakresu przez właściciela.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
