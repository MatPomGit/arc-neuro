# MSC-IRT-P06: When Predictive Transfer Obscures Score Distortion: An IRT Simulation of 2D-to-XR Assessment

**Właściciel naukowy i autor szkicu:** Mateusz Pomianek. IDEA_HOLD; [Study](study.md), [manuscript](main.tex), [roadmap](ROADMAP.md).

0.4.0: exploratory known-reference 2PL simulation, not empirical or confirmatory validation. [Benchmark](calibration_benchmark.py), [results](calibration-benchmark.csv). Four banks × six scenarios × four calibration budgets × five estimators; 480 rows. Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0. Reproduce in a separate environment:

```bash
python -m pip install numpy==2.3.5 scipy==1.17.0
OPENBLAS_NUM_THREADS=1 python calibration_benchmark.py > /tmp/irt-p06-replay.csv
cmp calibration-benchmark.csv /tmp/irt-p06-replay.csv
```

Merely improving log loss does not establish a common latent scale. No human study, empirical data, or adaptive experiment.

0.5.0: independent stress test with eight disjoint banks and a paired 2D reference-disagreement screen. Run in the same environment:

```bash
OPENBLAS_NUM_THREADS=1 python anchor_replication.py > /tmp/irt-p06-anchor.csv
cmp anchor-replication.csv /tmp/irt-p06-anchor.csv
```

[Independent replication results](anchor-replication.csv). Guard thresholds are illustrative; all 94 designed harmful predictive-gain cases flagged, plus 19 of the other 68. No claim of clinical sensitivity or specificity.


## Conditional journal target

[Applied Psychological Measurement — author instructions](https://journals.sagepub.com/author-instructions/APM) (verified 22.12.2026): subscription route has no mandatory submission/publication fee; simulation papers are in scope when they establish practical methodological guidance. LaTeX accepted, APA references, unstructured abstract up to 250 words; avoid excessive tables and discuss the results analytically or graphically. The manuscript's focus is the predictive-versus-score-fidelity comparison and paired reference check, not a new DIF estimator. The figure in the article has 72 partial-pooling points; coordinates are directly the `gain_vs_shared` and `rmse_change` columns, grouped by `truth_harm_gate` in `anchor-replication.csv`. No submission or acceptance; final scientific review and author-controlled declarations remain separate.

Figure QA 22.12.2026: all 72 inline PGFPlots coordinate pairs were compared to the CSV, grayscale vector render compiled with Tectonic 0.17.0, preview inspected at 150 dpi, no clipping or covered points after moving legend above the axes. Standalone vector preview SHA-256 `90563312f79744b486638dc1db39342c4043702fd50923f1e1195ac100fb3293`. It is drawn directly inside the manuscript, not a duplicate committed figure file. Full manuscript render awaits APA/Biber environment and review.
