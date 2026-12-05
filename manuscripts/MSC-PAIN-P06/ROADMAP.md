# ROADMAP — MSC-PAIN-P06

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: SYNTHETIC_ONLY; bez zmiany statusu ani zgód. Przed realizacją uzgodnić aktualne Issues, protokół i dowody; nie duplikować prac. Nie wskazano dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować reguły agentów, topologię sieci i mechanizmy karania oraz współczucia. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Zweryfikować model bazowy i implementację; porównać reguły alternatywne i modele zerowe przy wspólnych seedach. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | BLOCKED |
| T03 | Przeprowadzić analizę wrażliwości na parametry, topologię, warunki początkowe i stochastyczność; walidacja syntetyczna. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | BLOCKED |
| T04 | Raportować rozkłady wyników, nieidentyfikowalność i ograniczenia; nie przypisywać wynikom statusu zachowań ludzi. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | BLOCKED |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Integracja przeniesionych materiałów (2026-12-05)

[Protokół](protocol.yaml), [opis ODD](ODD.md) i [wyniki siatki polityk](../MSC-PAIN-P01/all_pain_manuscripts/simulations/results/m06_policy_grid.csv) dokumentują eksploracyjny prototyp modelu. Przed zaliczeniem zadań należy odtworzyć wyniki i wykazać odrębność wkładu od P09; prototyp nie stanowi walidacji zachowania ludzi.

Wspólna bibliografia LaTeX: [references.bib](../references.bib). Stan T01–T05 pozostaje bez zmian do odbioru na aktualnych dowodach. Kompilację i aktualizację PDF należy zweryfikować odrębnie.
