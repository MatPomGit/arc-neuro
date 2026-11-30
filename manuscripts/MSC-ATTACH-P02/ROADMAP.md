# ROADMAP — MSC-ATTACH-P02

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zmienia statusu naukowego ani zgód. Powiązany [epik programu #73](https://github.com/MatPomGit/arc-neuro/issues/73), nie stanowi dowodu ani zezwolenia. Przed realizacją uzgodnić aktualne Issues i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować konkurencyjne mechanizmy, parametry i warunki identyfikowalności strukturalnej. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Implementować odzyskiwanie parametrów, misspecification, braki i niezależne holdouty z jawnymi seedami. | Jawny protokół, metryka i plan analizy; kod Python, jeśli dotyczy | T01 GO | BLOCKED |
| T03 | Raportować obciążenie, pokrycie, przypadki nierozróżnialności i wyniki negatywne; bez twierdzeń o walidacji ludzkiej. | Raport z dowodami, niepewnością i ograniczeniami | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy nie cofają potwierdzonych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Istniejące zadania (migawka treści; status i dowody pozostają w Issues)

### [#75](https://github.com/MatPomGit/arc-neuro/issues/75) — [simulate] [P0] MSC-ATTACH-P02: M02 parameter recovery and competing mechanisms
- [ ] Read M02 protocol and identify parameter aliasing, structural identifiability and nuisance assumptions.
- [ ] Implement seeded parameter-recovery benchmarks, model misspecification, missingness, and independent holdout checks.
- [ ] Report null/negative findings, uncertainty and conditions where mechanisms cannot be distinguished.

### Definition of Done
Versioned algorithm/seed/configuration, code and tests, complete simulation ledger, reproducibility note; synthetic ≠ human validation.
