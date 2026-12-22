# ROADMAP — MSC-EYE-P02

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: IDEA_HOLD; bez zmiany statusu ani zgód. Przed realizacją uzgodnić aktualne Issues, protokół i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Utrzymać HOLD do audytu odrębności od P01; zdefiniować jakość gaze, akceptowalny błąd i pokrycie. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Porównać selektor z prostymi regułami jakości przy zmianie telefonu i warunków; kalibracja wyłącznie na danych treningowych. | Jawny protokół, mierzalne kryteria, reprodukowalny kod Python i testy | T01 GO | BLOCKED |
| T03 | Po GO i kwalifikacji urządzeń raportować ryzyko–pokrycie, generalizację na niewidziane telefony i niepewność. | Raport dowodów, niepewności i ograniczeń; wymagane zgody | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: doprecyzowano estymand i walidację w main.tex i study.yaml; bez zmiany statusu, odbioru T01 i zgód. Wymagana kwalifikacja referencji, planu i sprzętu przed akwizycją.

2026-12-22: rozwinięto model metrologiczny, formalny kontrast selekcji, odrębność P01/P03 i plan symulacji. T01 pozostaje NOT_VERIFIED do audytu źródeł i kwalifikacji P01; T02 wymaga testów rankingu, braków, kalibracji i progu na rozłącznych zbiorach. Bez pomiarów.
