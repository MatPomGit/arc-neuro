# T03: lokalny test syntetyczny (2026-12-02)

Python 3.13.5, biblioteka standardowa. `python -B -m unittest discover -s tests -v`: 8/8 PASS.
Polecenie: `python -B analysis/simulate.py --mode test --scenario null --scenario reference --scenario mar --scenario mnar --output results/smoke.json`. 20 replikacji na scenariusz, 39 bootstrapów, referencja 500 osób; ziarno 20261202.

| Scenariusz | Prawda theta | MCSE prawdy | Bias theta | MCSE bias | Ważne CI | H1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| null | 0.000000 | 0.000000 | -0.003153 | 0.013492 | 20/20 | 0/20 |
| reference | 0.119612 | 0.000556 | 0.004218 | 0.010394 | 20/20 | 13/20 |
| mar | 0.120412 | 0.000550 | 0.006745 | 0.011603 | 20/20 | 12/20 |
| mnar | 0.119226 | 0.000515 | 0.038218 | 0.010102 | 20/20 | 15/20 |

Test wykonania, nie walidacja pokrycia, mocy ani liczebności. Mała liczba replikacji i bootstrapów; pełny tryb NOT_RUN. Dane wyłącznie syntetyczne. Plik SVG pokazuje pokrycie warunkowe w tym teście.
