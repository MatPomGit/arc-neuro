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


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** walidacja funkcjonalna. Bramka wejściowa: T04; referencyjne zdarzenia ROI, F1 i błędne przełączenia; rzeczywiste warunki jeśli w zakresie twierdzeń. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

2026-12-24: częściowy dowód T01: [protokół kandydacki ROI i referencji](roi_protocol.md), commit `ef1274d7a69282c7b2d2fa0e88abf6a006556016`, PR #229. Ustalono syntetyczną geometrię pięciu klas, odrębność estymandów P01–P03 i warunkową regułę niepewności referencji. T01 pozostaje NOT_VERIFIED; wymagane rozliczenie źródeł i wykonalności referencji. T02 nadal BLOCKED; brak kwalifikacji sprzętu i zgód.

2026-12-24: CI 51509463806 HEAD/merge PASS. Uzupełniono macierz o dwa bezpośrednie źródła AOI (Vehlen 2022, Wang 2022) i niezależną współrejestrację Kaduk 2024; zawężono wkład do funkcjonalnego kontrastu gry. Doprecyzowano jednostki i indeksy ROI. T01 NOT_VERIFIED (wykonalność sprzętowa), T02 BLOCKED; bez pomiarów.
