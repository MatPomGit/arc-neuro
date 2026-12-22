# Roadmap

| Task | Acceptance | Status |
| --- | --- | --- |
| E0.1 | Compare Man et al. (2022), DOI 10.1177/01466216221089344, with calibrated robustness proposal; verify sensor-quality concepts (DOI 10.1145/2168556.2168563 and 10.3758/s13428-012-0247-4). | Concept drafted; full comparator reproduction pending |
| E1 | Freeze generative and fitted prior, count noise family, calibration split, corruption/missingness grid, primary contrast and precision target. | Planned |
| E2 | Python implementation with normalization, gated endpoints, missingness and calibration tests. | Planned |
| E3 | Held-out paired simulation, calibration and sensitivity analysis; empirical extension requires separate design. | Planned |
| E4–E8 | Review scientific interpretation, PDF and journal fit. | Planned |

Exploratory E2/E3 subset executed: 30,240 fits, normalization/endpoints/all-missing/zero-loading/grid tests PASS; nominal ungated RMSE .4542, hard .3880, gated .3852; high corruption .5495/.4098/.3943. Inverted q and misspecified undercounts show limitations. Keep hard exclusion as practical comparator.

Next: freeze an independent confirmatory computational design and practical margin against hard exclusion; calibration transport and nonignorable missingness remain separate. GO for concept development only; no empirical validation or human study authorized.
