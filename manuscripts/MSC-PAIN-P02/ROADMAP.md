# ROADMAP — MSC-PAIN-P02

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: SYNTHETIC_ONLY; bez zmiany statusu ani zgód. Przed realizacją uzgodnić aktualne Issues, protokół i dowody; nie duplikować prac. Nie wskazano dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować lęk przed szczęściem, przyszłością i unikanie kosztu; rozdzielić konstrukty i audytować odrębność od P07. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Zweryfikować istniejące syntetyczne scenariusze i implementację; symulować nakładanie konstruktów, zakłócenia oraz niepewność. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | BLOCKED |
| T03 | Raportować identyfikowalność modeli i ograniczenia syntetycznych wyników; nie rozpoczynać badania z udziałem ludzi bez odrębnego GO. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | BLOCKED |
| T04 | Opracować jawne kryteria przyszłej walidacji i zaktualizować manuskrypt bez twierdzeń empirycznych. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | BLOCKED |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.
