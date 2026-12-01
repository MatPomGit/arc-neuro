# ROADMAP — MSC-ADHD-P10 — Wnioskowanie o czasie recovery przy cenzorowaniu i niepełnej obserwacji

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md), [MSC-ADHD-R01](../MSC-ADHD-R01/ROADMAP.md). Sprawdź bieżący stan i dowody przed wykonaniem; nie powielaj Issues. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P10 | Macierz dowodów i GO/NO-GO | brak | NOT_VERIFIED |
| T02 | Zdefiniować czas do recovery, początek ryzyka, cenzorowanie i zdarzenia konkurencyjne. | Zapisane definicje, estymand i plan analizy | T01 GO | BLOCKED |
| T03 | Zaimplementować estymatory czasu do zdarzenia oraz symulację informacyjnego cenzorowania i niepełnej obserwacji. | Reprodukowalny kod Python, konfiguracja i testy | T02 | BLOCKED |
| T04 | Porównać obciążenie i pokrycie przedziałów względem znanej prawdy; ustalić scenariusze nieidentyfikowalne. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | BLOCKED |
| T05 | Opracować analizę wrażliwości i warunki zastosowania do danych empirycznych. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.
