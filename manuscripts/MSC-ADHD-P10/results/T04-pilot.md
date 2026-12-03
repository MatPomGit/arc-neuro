# T04: pilotaż wykonalności syntetycznej — 2026-12-03

Źródło: 8702222914d911349db1437156717f65b2ce7eea. Python 3.13.5, NumPy 2.3.5, izolowane środowisko CPU. Odtworzono pliki przez konektor i porównano git hash-object: recovery.py 8ecd1253ca17884cb08af3602e8d6323512e82b0; simulate.py ad23c29bc23681e2d4323884473793f34098ec8f; summarize.py 5224a7f532d976adef56ce2f51ee981a27fbdcc4; config.json ab9fe9defaaa96bcd4d4a4c8ce53d1961bff80d6; test_optimization.py 378aaf4f2f184a3599c81ff422f78279bff8e513; test_recovery.py 2081064f8c6d74183b0fe33e36eddebf01ff3ebb; test_summarize.py 49425e2bb4f9224c31b56838613912971554ce52. Wszystkie zgodne.

python -m unittest discover -s tests -v: 14/14 PASS, 0,184 s. 360 porównań z referencją skalarną, tolerancja bezwzględna 1e-12.

Pomiar: po 100 wywołań scalar z test_optimization i _estimate z recovery na jednej próbie S04 na N, seed 20261203, znane intensywności cenzorowania 0,005 i 0,03 dla pomiaru jądra IPCW (bez dopasowania). Czasy średnie ms:

| N | Metoda | scalar | vector | przyspieszenie |
|---|---|---|---|---|
| 200 | KM | 1.866386 | 0.068057 | 27.424 |
| 200 | AJ | 1.848387 | 0.068916 | 26.821 |
| 200 | IPCW-AJ | 2.971239 | 0.159456 | 18.634 |
| 500 | KM | 5.436866 | 0.111893 | 48.590 |
| 500 | AJ | 5.267685 | 0.101815 | 51.738 |
| 500 | IPCW-AJ | 9.111773 | 0.192424 | 47.353 |

Pilotaż: run_benchmark(cfg, replications=10, bootstrap=39), seed 20261203, wszystkie scenariusze i liczebności, konfiguracja kanoniczna niezmieniona. 120 prób, 300 rekordów, 30 grup, 1,882247 s. Niepowodzenia punktowe i CI: 0. Tylko 3 z 28 grup estymatorów punktowych spełniły oba progi MCSE (uwaga: przy małym M pokrycie 0 lub 1 daje pozornie zerowy MCSE). Nie interpretować jako potwierdzenia H1.

Wybrane rzeczywiste wyniki N=500:

| Scenariusz | Metoda | Prawda | Bias | MCSE bias | Pokrycie | MCSE pokrycia |
|---|---|---|---|---|---|---|
| S02 | 1-KM | .519175 | .132022 | .009829 | 0 | 0 |
| S02 | AJ | .519175 | .010025 | .008450 | .9 | .094868 |
| S02 | IPCW-AJ | .519175 | .010025 | .008450 | .7 | .144914 |
| S04 | 1-KM | .519175 | .165219 | .008596 | 0 | 0 |
| S04 | AJ | .519175 | .022680 | .008429 | .7 | .144914 |
| S04 | IPCW-AJ | .519175 | .006233 | .008193 | .8 | .126491 |

S06 N=500: średnia szerokość granic .0644, zawieranie prawdy populacyjnej .9; nie jest to pokrycie CI. S05 nieidentyfikowalność bez dodatkowych założeń; S06 częściowa identyfikacja. Wyniki wyłącznie syntetyczne. Pełny benchmark M=1000, B=399 NOT_RUN. T04 PARTIAL. CI ostatniego źródła w toku przy odczycie, brak merge i zgody na badania empiryczne.
