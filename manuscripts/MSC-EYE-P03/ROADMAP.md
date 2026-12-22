# ROADMAP — MSC-EYE-P03

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: IDEA_DEFINED; bez zmiany statusu ani zgód. Przed realizacją uzgodnić aktualne Issues, protokół i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować ROI w mobilnej grze 2D i niezależną referencję zdarzeń; zachować F1/zgodność oraz błędne przełączenia jako wyniki funkcjonalne, odrębne od P01. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Zbudować deterministyczne scenariusze gry, testy granic ROI i perturbacji warunków pomiaru. | Jawny protokół, mierzalne kryteria, reprodukowalny kod Python i testy | T01 GO | BLOCKED |
| T03 | Po GO i zgodach ocenić klasyfikację na niezależnych sesjach i urządzeniach; raportować macierz pomyłek, F1, pokrycie i niepewność. | Raport dowodów, niepewności i ograniczeń; wymagane zgody | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: doprecyzowano estymand i walidację w main.tex i study.yaml; bez zmiany statusu, odbioru T01 i zgód. Wymagana kwalifikacja referencji, planu i sprzętu przed akwizycją.

2026-12-22: rozwinięto model granic ROI, projekt 2 × 2, formalne F1 i przełączenia oraz plan symulacji liczebności. T01 NOT_VERIFIED do audytu źródeł, odrębności i referencji; T02 wymaga testów geometrii, abstencji i braków; T03 nadal BLOCKED.
