# ROADMAP — MSC-DERA-P01

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: CANDIDATE_VALIDATION_DATA_REQUIRED; bez zmiany statusu ani zgód. Brak zweryfikowanego dedykowanego Issue w tej iteracji. Przed realizacją uzgodnić aktualne Issues, protokół i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Odczytać protocol.md, zweryfikować prawa i proweniencję roboczej v3.0-PL oraz odrębność od HRI-P08. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Zaplanować niezależne EFA i CFA, symulację liczebności na podstawie pilotażu, kryteria dopasowania, rzetelność i trafność. | Jawny protokół, mierzalne kryteria, reprodukowalna procedura lub kod Python | T01 GO | BLOCKED |
| T03 | Po GO i zgodach zebrać niezależne próby; replikować model czynnikowy, ocenić niepewność rzetelności i trafności oraz warunki porównań scenariuszy. | Raport dowodów, niepewności i ograniczeń; wymagane zgody | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.
