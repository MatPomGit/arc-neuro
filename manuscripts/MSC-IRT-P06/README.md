# MSC-IRT-P06: Cross-Interface Calibration and Adaptive Cognitive Assessment in Extended Reality

**Właściciel naukowy i autor szkicu:** Mateusz Pomianek. IDEA_HOLD; [Study](study.md), [manuscript](main.tex), [roadmap](ROADMAP.md).

0.4.0: exploratory known-reference 2PL simulation, not empirical or confirmatory validation. [Benchmark](calibration_benchmark.py), [results](calibration-benchmark.csv). Four banks × six scenarios × four calibration budgets × five estimators; 480 rows. Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0. Reproduce in a separate environment:

```bash
python -m pip install numpy==2.3.5 scipy==1.17.0
OPENBLAS_NUM_THREADS=1 python calibration_benchmark.py > /tmp/irt-p06-replay.csv
cmp calibration-benchmark.csv /tmp/irt-p06-replay.csv
```

Merely improving log loss does not establish a common latent scale. No human study, empirical data, or adaptive experiment.
