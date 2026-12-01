# ROADMAP — MSC-ADHD-R01 — Przegląd czasowych miar powrotu do regulacji

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: niniejszy plan, [plan programu](../../ROADMAP.md#adhd) Przed realizacją odczytaj aktualny protokół, Issues i dowody; nie duplikuj istniejących prac. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-R01 | Macierz dowodów i GO/NO-GO | brak | NOT_VERIFIED |
| T02 | Odzyskać brakujące abstrakty i metadane; niezależnie ponownie ocenić kwalifikację badań przerwania i regulacji. | Jawne definicje i kryteria, zapisane w protokole | T01 GO | BLOCKED |
| T03 | Zbudować macierz definicji początku, końca i cenzorowania recovery; rozdzielić wyniki empiryczne od metod. | Reprodukowalna procedura, źródła lub kod Python i testy | T02 | BLOCKED |
| T04 | Rozszerzyć syntetyczny benchmark dryfu, szumu, braków i cenzorowania; raportować mianowniki, bias i pokrycie. | Raport i dowody, wymagane zgody jeśli dotyczy | T03 | BLOCKED |
| T05 | Uzgodnić rozbieżności selekcji i zaktualizować diagram przepływu; nie fabrykować abstraktów. | Wyniki, niepewność i ograniczenia | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Kryteria szczegółowe zachowane w konsolidacji

- independent eligibility rescreening: Preserve source record identities and provenance, independently screen excluded interruption studies, reconcile disagreements and update eligibility flow without automatically changing inclusion counts.
- recovery benchmark robustness: Extend synthetic recovery benchmark with varied drift, noise, missingness and censoring; report denominators, bias and sensitivity, distinguish synthetic from empirical validation.
- missing abstract recovery: Recover bibliographic metadata and abstracts for records with incomplete evidence, independently adjudicate eligibility and document unresolved records without fabricating abstracts.

Stan: NOT_VERIFIED do czasu weryfikacji dowodów w odpowiednich etapach. Nie jest to dodatkowa kolejka.
