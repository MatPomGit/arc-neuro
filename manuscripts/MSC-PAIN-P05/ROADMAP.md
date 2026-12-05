# ROADMAP — MSC-PAIN-P05

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: PLAN; bez zmiany statusu ani zgód. Przed realizacją uzgodnić aktualne Issues, protokół i dowody; nie duplikować prac. Nie wskazano dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować zakres neuronaukowych twierdzeń o krzywdzie oraz warunki uzasadnionego wnioskowania odwrotnego. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Zbudować macierz twierdzenie–dowód–alternatywna interpretacja; uwzględnić swoistość, prawdopodobieństwa bazowe i ograniczenia metod. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | BLOCKED |
| T03 | Porównać konkurencyjne mechanizmy na podstawie źródeł; rozdzielić aktywację korelacyjną od dowodów przyczynowych. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | BLOCKED |
| T04 | Opracować krytyczną syntezę i reguły ograniczania wniosków; rozdzielić wkład od audytu P10. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | BLOCKED |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Integracja przeniesionych materiałów (2026-12-05)

[Protokół](protocol.yaml) i [szablon macierzy dowodowej](evidence_matrix.csv) dokumentują plan syntezy krytycznej. Przed GO należy uzupełnić źródła, sprawdzić odrębność od P10 i wykonać audyt wnioskowania odwrotnego.

Wspólna bibliografia LaTeX: [references.bib](../references.bib). Stan T01–T05 pozostaje bez zmian do odbioru na aktualnych dowodach. Kompilację i aktualizację PDF należy zweryfikować odrębnie.
