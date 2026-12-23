# ROADMAP — MSC-ZAH-P03

ROADMAP.md jest kanonicznym planem i rejestrem dowodów; nie powielać w Issues. Stan HOLD i wszystkie bramki pozostają bez zmian.

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: NEW_RESEARCH_PROGRAM_IDEA_HOLD; bez zmiany statusu ani zgód. Powiązany [plan programu](../../ROADMAP.md#social-uncanny-valley) obejmuje trzy kandydatury, a nie odrębny pełny harmonogram. EEG i ET nie są wymagane. Przed realizacją uzgodnić aktualne Issues, protokół i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Utrzymać HOLD; zdefiniować manipulację oczekiwaniem przy identycznym bodźcu końcowym i kierunek niedopasowania wyglądu i ruchu. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Po GO przygotować kontrbalansowane konteksty, zweryfikować oczekiwania i równoważność bodźców; uzyskać prawa oraz etykę. | Jawny protokół, mierzalne kryteria, reprodukowalna procedura lub kod Python | T01 GO | BLOCKED |
| T03 | Po prerejestracji ocenić interakcję oczekiwania z kierunkiem niedopasowania, nie powtarzać mapy P02. | Raport dowodów, niepewności i ograniczeń; wymagane zgody | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: Jedyny główny kontrast interakcji, kalibracja prognozy ruchu i równoważności zakłóceń, scenariusz 80. [Kalibracja](calibration.md). HOLD zachowany, bez wykonanej kalibracji, praw i zgód.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T04; interakcja oczekiwania i kierunku niedopasowania, odrębna od mapy P02. Obecne odroczenie/HOLD pozostaje w mocy; kolejne etapy możliwe tylko po dopuszczeniu odpowiedniego zakresu przez właściciela.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
