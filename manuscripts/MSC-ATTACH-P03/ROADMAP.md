# ROADMAP — MSC-ATTACH-P03

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zmienia statusu naukowego ani zgód. Powiązany [epik programu #73](https://github.com/MatPomGit/arc-neuro/issues/73), nie stanowi dowodu ani zezwolenia. Przed realizacją uzgodnić aktualne Issues i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Ustalić mapę konstruktu, pulę pozycji, zagrożenia procesu odpowiedzi i odrębne próby EFA/CFA. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Symulować precyzję, zaplanować wywiady poznawcze, ocenę ekspercką i osobną decyzję GO/DEFER/STOP; rekrutacja dopiero po zgodach. | Jawny protokół, metryka i plan analizy; kod Python, jeśli dotyczy | T01 GO | BLOCKED |
| T03 | Po zatwierdzeniu protokołu ocenić strukturę, rzetelność i trafność na niezależnych próbach, z raportem obciążenia uczestników. | Raport z dowodami, niepewnością i ograniczeniami | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy nie cofają potwierdzonych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Istniejące zadania (migawka treści; status i dowody pozostają w Issues)

### [#77](https://github.com/MatPomGit/arc-neuro/issues/77) — [validate] [P1] MSC-ATTACH-P03: M03 psychometric design and ethical gate
- [ ] AI: inventory items, construct map, cognitive response threats and independent EFA/CFA sample-size/power simulations.
- [ ] AI: prepare separate protocol, data dictionary, consent and anonymization plan; quantify anticipated respondent burden.
- [ ] Human gate: decide whether new human psychometric validation is scientifically necessary and obtain ethics/governance determination before contacting anyone.
- [ ] AI after approval: freeze reproducible preregistration and analysis plan, leaving recruitment unstarted.

### Definition of Done
Explicit GO/DEFER/STOP, prospective independent development/confirmation datasets specified, written authorization evidence only when real.
