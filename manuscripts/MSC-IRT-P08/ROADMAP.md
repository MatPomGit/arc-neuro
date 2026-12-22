# Roadmap

| Task | Acceptance | Status |
| --- | --- | --- |
| E0.1 | Compare time-aware and practical engagement-aware CAT; conceptual simulation feasible, incremental value of uncertain state control is testable. Literature search 2026-12-22: DOI 10.3102/1076998607302626, 10.3102/1076998617723642, 10.1186/s40536-023-00177-5 (Methods, Studies 1–2); Liu et al. 2026 abstract. | Drafted; empirical feasibility and full-text comparator reproduction pending |
| E1 | Freeze bank, transition parameters, budgets, precision target, primary contrast, tolerance margins and seeds. | Planned |
| E2 | Python implementation; quadrature, joint feasibility and stop/pause boundary tests. | Planned |
| E3 | Paired independent benchmark, all-start denominator and uncertainty/sensitivity results. | Planned |
| E4–E8 | Review scientific contribution, limitations, exact PDF and journal scope. | Planned |

Exploratory E2/E3 subset executed 2026-12-22: fixed-length paired benchmark and negative controls (state-benchmark.csv). Nominal RMSE no signal 0.4400, estimation-only 0.4327, adaptive noisy 0.4388, oracle 0.4210. No advantage established for noisy adaptive selection; preserve estimation-only control. Full time/risk and rest model remains planned.

Next: assess practical value of time/risk constraints using independent challenge banks and the simpler comparator; freeze before confirmatory simulation. Conceptual GO for development only. No human recruitment or publication decision.
