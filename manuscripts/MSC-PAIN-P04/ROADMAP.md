# ROADMAP — MSC-PAIN-P04

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: CONDITIONAL; bez zmiany statusu ani zgód. Przed realizacją uzgodnić aktualne Issues, protokół i dowody; nie duplikować prac. Nie wskazano dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Przeprowadzić scoping i ocenić odrębność od P08; zdefiniować aktualizację faktów i norm oraz porównywalny kontrast. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Przygotować protokół wyszukiwania, niezależnej kwalifikacji, kodowania efektów, ryzyka błędu i zależności efektów. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | BLOCKED |
| T03 | Przeprowadzić metaanalizę tylko po potwierdzeniu wystarczającej porównywalności; w przeciwnym razie synteza narracyjna lub NO-GO. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | BLOCKED |
| T04 | Raportować heterogeniczność, przedziały niepewności, wrażliwość i ograniczenia dostępnych badań. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | BLOCKED |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Integracja przeniesionych materiałów (2026-12-05)

[Protokół](protocol.yaml), [bramka wykonalności](feasibility_gate.md) oraz [schemat ekstrakcji](extraction_schema.csv) dokumentują przygotowanie metaanalizy. Warunkowe GO pozostaje zależne od rzeczywistej dostępności porównywalnych efektów; brak zaliczonej syntezy ilościowej.

Wspólna bibliografia LaTeX: [references.bib](../references.bib). Stan T01–T05 pozostaje bez zmian do odbioru na aktualnych dowodach. Kompilację i aktualizację PDF należy zweryfikować odrębnie.
