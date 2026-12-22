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


## Journal and render

See [journal targets](journal-targets.md) for conditional APM submission fit.

Figure QA 22.12.2026: all 72 inline PGFPlots coordinate pairs were compared to the CSV, grayscale vector render compiled with Tectonic 0.17.0, preview inspected at 150 dpi, no clipping or covered points after moving legend above the axes. Standalone vector preview SHA-256 `90563312f79744b486638dc1db39342c4043702fd50923f1e1195ac100fb3293`. It is drawn directly inside the manuscript, not a duplicate committed figure file.


0.5.1: [rendered manuscript PDF](MSC-IRT-P06.pdf), 9 A4 pages, full visual inspection of all nine pages, tables, figure, equations and references; no overfull boxes, undefined citations or references. Tectonic 0.17.0, BibLaTeX 3.17 and Biber 2.17 (verified executable from TeX Live 2021 final archive, SHA512 7a6f433cb88bd3015d70db38fbe077f3c0580a1cd916eec603651cab4ff0f8182058c32a68ebf1385f5fcc59de7f2b4a5af3d5298395dd49dbcb6b5194475c6a); Biber resolved five entries. One deprecation warning in APA style, no missing content. PDF SHA-256 `9d2d345695c1d77e306c641e54c672ec51de24890309d71fc6e1beb282830c4b`. Build with `latexmk -pdf main.tex` in a compatible LaTeX/Biber environment or `tectonic --keep-logs --keep-intermediates main.tex` with Biber 2.17 on PATH. The LaTeX source remains canonical. No change to benchmark evidence or submission status.
