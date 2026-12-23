# Roadmap

| Task | Acceptance | Status |
| --- | --- | --- |
| E0.1 | Distinguish calibration efficiency from existing group-DIF work (Makransky and Glas 2013, DOI 10.1016/j.measurement.2013.06.020, abstract) and VR assessment (Miskowiak et al. 2022, DOI 10.1016/j.jpsychires.2021.12.002, abstract). | Concept drafted; full-text comparator reproduction pending |
| E1 | Freeze bank, anchor plan, calibration budgets, held-out target protocol, precision and scale-distortion tolerances. | Planned |
| E2 | Python calibration and leakage tests, shared-model limit and anchor invariance. | Planned |
| E3 | Independent paired simulations; calibration and construct-shift tests. | Planned |
| E4–E8 | Review results, PDF and journal fit; empirical crossover has separate protocol. | Planned |

Next: freeze computational protocol. GO for concept development only; no human study authorized.

22.12.2026 (0.4.0): E2/E3 exploratory subset executed. 4 banks × 6 scenarios × 4 calibration budgets × 5 methods; 480 records, 153600 participant-method evaluations, deterministic replay; analytic gradient, scalar optimum, fixed anchors, target leakage and grid refinement checked. Nominal 100: partial vs unregularized 0.47123 vs 0.47167 nats (small); contaminated anchors partial prediction improved with worse score RMSE 0.5772 vs shared 0.4629. Retain shared and common-shift comparators, latent-score-fidelity guard. Full E1/E3 confirmatory, independent calibration uncertainty, adaptive and construct-shift experiments remain planned; no recruitment. Next: focused replication with additional bank families and prospective score-fidelity tolerance; scientific review of publishable scope.

22.12.2026 (0.5.0): focused replication completed on eight independent bank seeds, two families, nine contamination/reference scenarios and five models. 360 rows, 115200 person-method evaluations, 504 optimizer attempts, no fallback, byte-identical replay. Paired screen flagged 94/94 designed truth-harm cases and 19/68 other predictive-gain cases; this is descriptive, not general diagnostic accuracy. Fixed illustrative margins not clinical cutoffs. The simulation paper now has a coherent paired-reference contribution; next: E3.0 full review, journal fit and rendered PDF (no need to recruit participants for the stated simulation claims). External validation and adaptive/construct experiments remain optional separate scope.

22.12.2026 (0.5.1): E3.0 rendering and editorial checks completed. Full 9-page A4 PDF Tectonic 0.17.0/Biber 2.17/APA, all pages inspected, five citations resolved, no overfull; SHA-256 in README. Conditional APM scope and costs verified; no empirical validation or submission. Technical GO after CI of new revision; scientific/editorial assessment of contribution remains separate.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** symulacja psychometryczna. Bramka wejściowa: E4–E8; niezależne banki, kontaminacja kotwic, paired screen i granice warunkowych wniosków; bez konieczności empirycznej walidacji twierdzeń symulacyjnych. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować Applied Psychological Measurement (warunkowy kandydat z istniejącego planu; ponowna weryfikacja): zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | E4–E8, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
