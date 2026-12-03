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

## T01: audyt E1, 2026-12-03

Źródła odczytane z HEAD 58270b6770a36b6a2c19707a930397d44e3f096e, PR #113. Ocena dokumentacyjna, nie zakończony przegląd.

| Dowód | Ocena | Wniosek |
| --- | --- | --- |
| review_protocol.yaml, study.yaml | PASS | Pytanie, trzy warunki kwalifikacji, sześć baz, taksonomia i synteza narracyjna. Zamrożenie pierwszego wyszukiwania, nie całego protokołu. |
| sections/02_methods.tex, sections/04_results.tex | PARTIAL | Deklarowany eksport 577 rekordów, 26 kandydatów i 23 automatycznie wybrane bez pełnych tekstów; nie są to zweryfikowane liczby PRISMA. |
| sections/01_introduction.tex, sections/03_taxonomy.tex | PASS dokumentacyjne | Rozróżnienie reakcji i recovery, reguły końca oraz stabilności. Przykłady nie są dowodem kwalifikacji. |
| research/r01_scispace_2026-10-28/README.md, prisma/README.md, research/deviation_log.yaml | UNAVAILABLE | Odczyty tych ścieżek zwróciły 404; nie przesądza to o braku całego katalogu. Odzyskać inwentarz i rzeczywiste pliki przed walidacją selekcji. |
| P01, P08, P09, R02: study.md lub study.yaml | PASS dokumentacyjne | R01 mapuje operacjonalizacje, a nie skuteczność, transfer, zgodność urządzeń lub jakość EEG. P04 niedostępny; odrębność od całej literatury niepotwierdzona. |
| audit-live | UNAVAILABLE | Nie wykonano skryptu; brak dowodu kwalifikacji zewnętrznych źródeł. |

Decyzja robocza GO dla odzyskania źródeł i ponownej selekcji w T02 po odbiorze T01. Nie oznacza gotowości publikacyjnej. Przed odbiorem zweryfikować rzeczywiste pliki audytu, dostęp do baz i zakres nowości; rozbieżność opisu zamrożenia oraz raportowanie PRISMA-ScR rozliczyć bez niejawnej zmiany kryteriów kwalifikacji. Nie zmieniono statusów zadań przed odbiorem E5.
