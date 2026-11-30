# ROADMAP — MSC-ADHD-P06 — Synergia EEG, mimiki i zachowania w pomiarze recovery

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Istniejące zadania programu (zakres powiązany, nie pełne epiki tego artykułu): [#51](https://github.com/MatPomGit/arc-neuro/issues/51), [#53](https://github.com/MatPomGit/arc-neuro/issues/53). Sprawdź bieżący stan i dowody przed wykonaniem; nie powielaj Issues. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P06 | Macierz dowodów i GO/NO-GO | brak | NOT_VERIFIED |
| T02 | Zdefiniować recovery niezależnie od predyktorów EEG, mimiki i zachowania; ustalić wspólne okna i estymand przyrostu. | Zapisane definicje, estymand i plan analizy | T01 GO | BLOCKED |
| T03 | Zbudować porównania unimodalne i fuzję z maskami jakości, bez przecieku między osobami. | Reprodukowalny kod Python, konfiguracja i testy | T02 | BLOCKED |
| T04 | Przeprowadzić symulację awarii modalności, a pomiary wyłącznie po kwalifikacji i zgodach. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | BLOCKED |
| T05 | Ocenić przyrost trafności i kalibrację fuzji względem telemetrii, z niepewnością. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.
