# ROADMAP — MSC-ADHD-S02 — Reprodukowany schemat zdarzeń recovery i deterministyczny replay

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Powiązane zadania: [#54](https://github.com/MatPomGit/arc-neuro/issues/54), [#59](https://github.com/MatPomGit/arc-neuro/issues/59) Przed realizacją odczytaj aktualny protokół, Issues i dowody; nie duplikuj istniejących prac. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-S02 | Macierz dowodów i GO/NO-GO | brak | NOT_VERIFIED |
| T02 | Zdefiniować schemat zdarzeń recovery, zegar monotoniczny i semantykę braków. | Jawne definicje i kryteria, zapisane w protokole | T01 GO | BLOCKED |
| T03 | Zaimplementować deterministyczny replay i walidator schematu z testami regresji. | Reprodukowalna procedura, źródła lub kod Python i testy | T02 | BLOCKED |
| T04 | Testować duplikaty, zmianę kolejności, utratę zdarzeń i błędne timestampy. | Raport i dowody, wymagane zgody jeśli dotyczy | T03 | BLOCKED |
| T05 | Udokumentować wersjonowanie, odtwarzalność i granicę między testem syntetycznym a walidacją pomiaru. | Wyniki, niepewność i ograniczenia | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.
