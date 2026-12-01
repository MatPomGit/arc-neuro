# ROADMAP — MSC-ATTACH-P04

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues tylko dla konkretnych usterek, blokad i wspólnych zależności. Nie przyznaje nowych zgód.

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zmienia statusu naukowego ani zgód. Powiązany [plan programu](../../ROADMAP.md#attachment-dynamics), nie stanowi dowodu ani zezwolenia. Przed realizacją uzgodnić aktualne Issues i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować lag, estymand sprzężenia, zakłócenia, częstotliwość pomiaru i granice identyfikacji. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Porównać legalne zbiory wtórne; symulować braki i wrażliwość. Nowe ESM tylko po decyzji naukowej i zgodach. | Jawny protokół, metryka i plan analizy; kod Python, jeśli dotyczy | T01 GO | BLOCKED |
| T03 | Ocenić predykcję poza próbą i przewidywania konkurencyjnych modeli; raportować ograniczenia inferencji. | Raport z dowodami, niepewnością i ograniczeniami | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy nie cofają potwierdzonych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Kryteria szczegółowe i bramki (status i dowody w roadmapie)

### [#76](https://github.com/MatPomGit/arc-neuro/issues/76) — [dataset] [P0] Attachment Dynamics: legally reusable longitudinal relationship datasets
- [ ] Search candidate longitudinal/ESM relationship datasets and document original constructs, timings, population, licensing and access.
- [ ] Assess whether H1 comparable-lag dyadic inference and M04 coupling are identifiable from each dataset.
- [ ] Prepare GO/DEFER/NO-GO comparison, extraction plan and authorized-data-only codebook without importing personal records.

### Definition of Done
Provenance-backed feasibility matrix with sample/interval suitability, access restrictions and explicit no-go when incompatible.

### Etap szczegółowy — [analyze] [P1] MSC-ATTACH-P04: M04 longitudinal estimands and GO/NO-GO
- [ ] AI: formally specify lag/estimand, confounds, temporal sampling and identification limitations.
- [ ] AI: test synthetic missingness and sensitivity, and compare available lawful secondary datasets.
- [ ] Human gate: approve any new prospective diary/ESM protocol only if secondary evidence cannot answer the hypothesis; obtain ethics approval separately.

### Definition of Done
Independent M04 analysis/readiness report, precommitted feasibility criteria and human-data NO-GO by default.
