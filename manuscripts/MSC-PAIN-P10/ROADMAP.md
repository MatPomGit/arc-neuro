# ROADMAP — MSC-PAIN-P10

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: IDEA_REVIEW; bez zmiany statusu ani zgód. Przed realizacją uzgodnić aktualne Issues, protokół i dowody; nie duplikować prac. Nie wskazano dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Utrzymać IDEA_REVIEW; rozdzielić otwarty benchmark audytu od syntezy P05 i ustalić kryteria błędów. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Zdefiniować reprodukowalny korpus, prawa do materiałów, rubrykę kodowania i niezależną ocenę zgodności koderów. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | BLOCKED |
| T03 | Po GO wykonać audyt, zachować przypadki niejednoznaczne, porównać oceny z niezależnym kluczem. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | BLOCKED |
| T04 | Udostępnić dozwolone metadane, kod i rejestr błędów; raportować mianowniki, niepewność i granice generalizacji. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | BLOCKED |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.
