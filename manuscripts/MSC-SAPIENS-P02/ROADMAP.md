# ROADMAP — MSC-SAPIENS-P02

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: IDEA_HOLD; bez zmiany statusu ani zgód. Brak zweryfikowanego dedykowanego Issue w tej iteracji. Przed realizacją uzgodnić aktualne Issues, protokół i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Utrzymać HOLD, zdefiniować postrzeganą sprawczość i odrębność wobec antropomorfizacji, zaufania i DERA-HRI. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Audytować istniejące skale, prawa do pozycji, model czynnikowy i potrzebę niezależnej próby; symulować precyzję. | Jawny protokół, mierzalne kryteria, reprodukowalna procedura lub kod Python | T01 GO | BLOCKED |
| T03 | Po GO i zgodach zaplanować walidację, rzetelność i trafność różnicową; nie deklarować gotowej skali. | Raport dowodów, niepewności i ograniczeń; wymagane zgody | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: Różnica marginalnego log-score odpowiedzi na odłożonych osobach. [Manuskrypt](main.tex), [formalny plan](study.yaml). HOLD zachowany do audytu źródeł i kwalifikacji T01; nie zmienia statusu ani zgód.

22.12.2026: T01 częściowo przeanalizowano: PA/PA-R jest bezpośrednio konkurencyjną istniejącą miarą (Trafton i in. 2024, DOI 10.1145/3640011; pełny tekst, eksperymenty 1 i 2). Wkład wyłącznie po wykazaniu potrzeby polskiej adaptacji lub niezależnej replikacji struktury sprawczość–doświadczanie. DERA-P01 mierzy wielodomenowe reakcje w interakcji; P02 nie zastępuje jego walidacji. Model i plan kwalifikacji zapisano; pełny audyt praw, adaptacji i zasobów pozostaje T01 NOT_VERIFIED, T02 BLOCKED. Bez GO dla akwizycji.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T04; walidacja, rzetelność i trafność różnicowa miary sprawczości; brak deklaracji gotowej skali bez dowodów. Obecne odroczenie/HOLD pozostaje w mocy; kolejne etapy możliwe tylko po dopuszczeniu odpowiedniego zakresu przez właściciela.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
