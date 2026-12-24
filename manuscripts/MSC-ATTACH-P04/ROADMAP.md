# ROADMAP — MSC-ATTACH-P04

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues tylko dla konkretnych usterek, blokad i wspólnych zależności. Nie przyznaje nowych zgód.

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zmienia statusu naukowego ani zgód. Powiązany [plan programu](../../ROADMAP.md#attachment-dynamics), nie stanowi dowodu ani zezwolenia. Przed realizacją uzgodnić aktualne Issues i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować lag, estymand sprzężenia, zakłócenia, częstotliwość pomiaru i granice identyfikacji. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | PASS (GO wyłącznie dla T02 syntetycznego) |
| T02 | Porównać legalne zbiory wtórne; symulować braki i wrażliwość. Nowe ESM tylko po decyzji naukowej i zgodach. | Jawny protokół, metryka i plan analizy; kod Python, jeśli dotyczy | T01 GO | PARTIAL (smoke 20/20 na scenariusz; kwalifikacja i wrażliwość otwarte) |
| T03 | Ocenić predykcję poza próbą i przewidywania konkurencyjnych modeli; raportować ograniczenia inferencji. | Raport z dowodami, niepewnością i ograniczeniami | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: T02, ocenić braki implementacji względem planu i przygotować dalszą analizę wrażliwości. Statusy nie cofają potwierdzonych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Kryteria szczegółowe i bramki (status i dowody w roadmapie)

### [#76](https://github.com/MatPomGit/arc-neuro/issues/76) — [dataset] [P0] Attachment Dynamics: legally reusable longitudinal relationship datasets
- [ ] Search candidate longitudinal/ESM relationship datasets and document original constructs, timings, population, licensing and access.
- [ ] Assess whether H1 comparable-lag dyadic inference and M04 coupling are identifiable from each dataset.
- [ ] Prepare GO/DEFER/NO-GO comparison, extraction plan and authorized-data-only codebook without importing personal records.

### Definition of Done
Provenance-backed feasibility matrix with sample/interval suitability, access restrictions and explicit no-go when incompatible.

### Etap szczegółowy — [analyze] [P1] MSC-ATTACH-P04: M04 longitudinal estimands and GO/NO-GO
- [x] AI: formally specify lag/estimand, confounds, temporal sampling and identification limitations.
- [ ] AI: test synthetic missingness and sensitivity, and compare available lawful secondary datasets.
- [ ] Human gate: approve any new prospective diary/ESM protocol only if secondary evidence cannot answer the hypothesis; obtain ethics approval separately.

### Definition of Done
Independent M04 analysis/readiness report, precommitted feasibility criteria and human-data NO-GO by default.

## Odbiór T01 i częściowy rezultat T02 (2026-12-03)

T01 REUSED/PASS: [measurement_plan.md](human_study/measurement_plan.md), sekcja T01, blob f7b259fea3d0e4afd133d694f6131abfdb158f7c na HEAD ac66009e2c67aabbb5af22d3fd93615d3911c4df. Istnieje formalny Delta_B, macierz identyfikacji, definicja 1–4 h, rozdzielenie estymandu międzyosobniczego i sprzężenia wewnątrzosobniczego, zasady grupowego holdoutu, okazji, zakłóceń oraz braków. GO wyłącznie dla symulacji i metadanych; DEFER dla potwierdzającego M04, STOP dla inferencji przyczynowej/PID. Nie utożsamiać rzeczywistego czasu kwalifikacji z cechą predykcyjną dostępną przed oknem. T02 PARTIAL: [aktualizacja screeningu](secondary_data/longitudinal_relationship_dataset_screen.md#aktualizacja-metadanych-2026-12-03-bez-pobierania-rekordów), dwa nowe wydania ESM, w tym jawnie usunięte daty S2. Nie uruchomiono symulacji ani nie pobrano rekordów. #76/#78 pozostają otwarte. Status naukowy PLANNED bez zmian.

Decyzja projektowa 2026-12-13: wybrano warunkowo ESM zamiast niezgodnych danych wtórnych; 14 dni × 4 pomiary, Delta_B 0,01, ridge logistic; scenariusz 300 + 20 pilotażowych, do kwalifikacji. [Plan](human_study/measurement_plan.md). T02 PARTIAL; brak symulacji, M03, etyki i autoryzacji akwizycji.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** badanie podłużne. Bramka wejściowa: T04; kwalifikacja pomiaru, próby i lagów; rozdzielone dane, predykcja i niepewność. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

## Diagnostyka T02 (2026-12-24)

[Skrypt](analysis/aggregate.py), [wynik i manifest SHA256](analysis/diagnostic.txt). 20 replikacji na scenariusz, N=200, 14 dni × 4 pomiary, MCAR 25%, stały lag 3 h, syntetyczny M03, grupowy holdout i ridge logistic. Średnia Delta_B (SD): efekt 0: -0.0001288981 (0.0005530656); efekt 0.6: 0.0160892115 (0.0051335906). Odrzucenie kierunkowe (dolna granica CI > 0): 1/20 (5%) i 18/20 (90%); dwustronne wykluczenie zera: 2/20 (10%) i 18/20 (90%). Średnia szerokość CI 0.001187902 i 0.021189706 (alternatywa powyżej roboczego progu 0.02). Wszystkie 20 hashy checkpointów zgodne; ponownie obliczono wyłącznie agregację; 2/2 testy kierunkowe PASS. O1/Y1 doprecyzowano jako propozycje do wywiadu kognitywnego, bez walidacji. Diagnostyka techniczna, nie estymacja mocy ani kwalifikacja N. Brak zmiennych lagów, MAR/MNAR, pełnej analizy wrażliwości, rzeczywistego M03 i zgód. T02 PARTIAL, PLANNED; T03 BLOCKED.

**Odbiór zgodności z roadmapą (2026-12-24):** T02: kierunkowe i dwustronne kryteria rozdzielono w [diagnostyce](analysis/diagnostic.txt), odpowiednio 5% i 10% przy zerowym efekcie (20 replik). Próg szerokości 0,02 niespełniony w alternatywie; PARTIAL, następnie analiza wrażliwości i kwalifikacja pomiaru, nie zatwierdzenie N. [CI 51543218822](https://github.com/MatPomGit/arc-neuro/actions/runs/51543218822), HEAD `aaea2d061121f3db97cb75ecbe9f3fa7867ae40c`: oba zadania HEAD/merge i kompilacja PDF PASS; dowód dotyczy rewizji przed aktualizacją roadmapy.
