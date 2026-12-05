# ROADMAP — MSC-PAIN-P01

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: ACTIVE; bez zmiany statusu ani zgód. Przed realizacją uzgodnić aktualne Issues, protokół i dowody; nie duplikować prac. Nie wskazano dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować zasługiwanie na cierpienie, narzucanie wyrzeczeń i konkurencyjne mechanizmy; zbudować mapę twierdzeń teoretycznych. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Przeprowadzić reprodukowalny audyt źródeł i kontrprzykładów; rozdzielić normy opisowe, moralne i mechanizmy psychologiczne. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | BLOCKED |
| T03 | Sformalizować falsyfikowalne przewidywania i relacje z P02–P10; nie traktować teorii jako wyniku empirycznego. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | BLOCKED |
| T04 | Przygotować syntezę i audyt logiczny; weryfikować każde twierdzenie względem źródła. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | BLOCKED |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Integracja przeniesionych materiałów (2026-12-05)

[Rejestr gotowości](READINESS.md), [audyt twierdzeń](SOURCE_CLAIM_AUDIT_2026-10-09.csv), [ponowna kontrola źródeł](SOURCE_RECHECK_2026-10-09.csv) i moduły `sections/` dokumentują rozwinięty szkic teoretyczny. Do T01 pozostaje ocena odrębności i nowości; do T02 pełnotekstowa weryfikacja cytowań. Wcześniejszy audyt nie stanowi niezależnej akceptacji naukowej.

Wspólna bibliografia LaTeX: [references.bib](../references.bib). Stan T01–T05 pozostaje bez zmian do odbioru na aktualnych dowodach. Kompilację i aktualizację PDF należy zweryfikować odrębnie.
