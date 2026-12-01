# ROADMAP — MSC-ADHD-P09 — Odporność ekologiczna pomiaru recovery między urządzeniami i kontekstami

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: [MSC-ADHD-P05](../MSC-ADHD-P05/ROADMAP.md), [plan programu](../../ROADMAP.md#adhd). Sprawdź bieżący stan i dowody przed wykonaniem; nie powielaj Issues. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P09 | Macierz dowodów i GO/NO-GO | brak | NOT_VERIFIED |
| T02 | Zdefiniować niezmienniczość recovery między urządzeniami i kontekstami oraz dopuszczalny błąd. | Zapisane definicje, estymand i plan analizy | T01 GO | BLOCKED |
| T03 | Przygotować wspólny replay i testy perturbacji częstotliwości, jakości oraz synchronizacji. | Reprodukowalny kod Python, konfiguracja i testy | T02 | BLOCKED |
| T04 | Oddzielnie kwalifikować każde urządzenie; po zgodach porównać sparowane warunki. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | BLOCKED |
| T05 | Ocenić zgodność i granice generalizacji, nie utożsamiać korelacji ze zgodnością. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.
