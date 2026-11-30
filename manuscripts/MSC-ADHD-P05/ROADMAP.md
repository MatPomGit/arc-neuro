# ROADMAP — MSC-ADHD-P05 — EEG Muse S Athena zsynchronizowane ze zdarzeniami regulacji

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Istniejące zadania programu (zakres powiązany, nie pełne epiki tego artykułu): [#53](https://github.com/MatPomGit/arc-neuro/issues/53). Sprawdź bieżący stan i dowody przed wykonaniem; nie powielaj Issues. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P05 | Macierz dowodów i GO/NO-GO | brak | NOT_VERIFIED |
| T02 | Zamrozić definicje zdarzeń recovery, zegara EEG, artefaktów i jakości sygnału. | Zapisane definicje, estymand i plan analizy | T01 GO | BLOCKED |
| T03 | Przetestować offset, dryf, utratę pakietów i artefakty na syntetycznym replay; osobno kwalifikować urządzenie Muse. | Reprodukowalny kod Python, konfiguracja i testy | T02 | BLOCKED |
| T04 | Po zgodach zweryfikować pomiar fizyczny i użyteczność cech w rzeczywistych sesjach. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | BLOCKED |
| T05 | Oszacować błąd synchronizacji i trafność inkrementalną EEG, z analizą jakości i braków. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.
