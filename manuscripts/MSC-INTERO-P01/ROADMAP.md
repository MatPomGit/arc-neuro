# ROADMAP — Plan badania MSC-INTERO-P01

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Przed realizacją odczytaj aktualny protokół, istniejące Issues i dowody; nie duplikuj prac. Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-INTERO-P01 | Macierz dowodów i GO/NO-GO | brak | NOT_VERIFIED |
| T02 | Rozdzielić świadomość interoceptywną, aleksytymię i trudności regulacji emocji; ustalić kierunek hipotez. | Jawne definicje, estymand i protokół | T01 GO | BLOCKED |
| T03 | Audytować polskie narzędzia, uprawnienia, nakładanie treści pozycji i moc modelu. | Reprodukowalna procedura lub kod Python i testy | T02 | BLOCKED |
| T04 | Przygotować zatwierdzony protokół przekrojowy z kontrolą braków i obciążenia respondentów. | Raport wykonalności, wymagane zgody i manifest dowodów | T03 | BLOCKED |
| T05 | Ocenić odrębność konstruktów i związki cząstkowe z przedziałami niepewności. | Wyniki z niepewnością i ograniczeniami | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: OLS HC3, r częściowe 0,15, scenariusz 440 + 20, kontrola nakładania treści skal. Szczegóły main.tex i study.yaml. Bez nowej walidacji, zamrożenia i zgód; T01 do odbioru.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T06; odrębność konstruktów oraz związki cząstkowe z przedziałami niepewności. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

**Diagnostyka lokalna 23.12:** T01/T03: dokładny kontrprzykład 81 komórek (kod i CSV w analysis/), porównanie z badaniem Desdentado i wsp. (2023). Nie kwalifikuje skal i nie zmienia statusu T01–T06. Przed GO konieczny dalszy audyt źródeł, praw do skal i procedury.
