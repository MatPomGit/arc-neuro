# ROADMAP — MSC-ADHD-P02 — Wartość inkrementalna zachowania twarzy względem telemetrii zadania

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Istniejące zadania programu (zakres powiązany, nie pełne epiki tego artykułu): [#51](https://github.com/MatPomGit/arc-neuro/issues/51). Sprawdź bieżący stan i dowody przed wykonaniem; nie powielaj Issues. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P02 | Macierz dowodów i GO/NO-GO | brak | NOT_VERIFIED |
| T02 | Zdefiniować cechy mimiki i telemetrii oraz zewnętrzną referencję recovery; kontrolować ruch, brak obserwacji i przeciek. | Zapisane definicje, estymand i plan analizy | T01 GO | BLOCKED |
| T03 | Porównać model telemetrii z modelem rozszerzonym o cechy twarzy na podziałach grupowych; testy syntetyczne i prywatność. | Reprodukowalny kod Python, konfiguracja i testy | T02 | BLOCKED |
| T04 | Po zgodach ocenić jakość ekstrakcji i trafność na niezależnych osobach; nie publikować nagrań. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | BLOCKED |
| T05 | Oszacować przyrost trafności z niepewnością i analizą braków; wynik negatywny zachować. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.
