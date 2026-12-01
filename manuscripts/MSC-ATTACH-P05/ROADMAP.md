# ROADMAP — MSC-ATTACH-P05

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues tylko dla konkretnych usterek, blokad i wspólnych zależności. Nie przyznaje nowych zgód.

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zmienia statusu naukowego ani zgód. Powiązany [plan programu](../../ROADMAP.md#attachment-dynamics), nie stanowi dowodu ani zezwolenia. Przed realizacją uzgodnić aktualne Issues i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Utrzymać IDEA_REVIEW, wykazać odrębność od P02 i zdefiniować informacyjne braki oraz nieregularność interwału. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Zbudować symulator MCAR/MAR/MNAR oraz czasu ciągłego; porównać metody na znanej prawdzie. | Jawny protokół, metryka i plan analizy; kod Python, jeśli dotyczy | T01 GO | BLOCKED |
| T03 | Raportować bias, RMSE i pokrycie względem mechanizmu braków; empiryczne zastosowanie wyłącznie po osobnej decyzji. | Raport z dowodami, niepewnością i ograniczeniami | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy nie cofają potwierdzonych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.
