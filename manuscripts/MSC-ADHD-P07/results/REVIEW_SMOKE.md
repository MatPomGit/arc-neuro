# T03: test korekt E4 (2026-12-02)

Python 3.13.5; 16/16 testów jednostkowych PASS. 80 replikacji w ośmiu scenariuszach, 39 bootstrapów, referencja 500 osób; czas 5,286 s (bez zapisu wyników). Ziarno 20261202.

`python -B analysis/simulate.py --mode custom --reps 10 --bootstrap 39 --reference-n 500 --scenario null --scenario partial_null_theta --scenario partial_null_delta1 --scenario reference --scenario matched_mcar --scenario matched_mar --scenario matched_mar_h --scenario mnar --output results/review_full.json`

Wyciąg JSON/CSV: zachowano manifest, nazwy scenariuszy (parametry w config.json), prawdę i MCSE prawdy, wybrano 12 metryk w tablicach opisanych przez metric_names i metric_fields; CSV ma identyczne wartości. SVG pochodzi z pełnego przebiegu.

| Scenariusz | Prawda theta | Bias theta | RMSE theta | Ważne CI | H1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| null | 0.00000 | 0.00306 | 0.06081 | 10/10 | 0/10 |
| partial_null_theta | 0.00000 | -0.00121 | 0.06041 | 10/10 | 0/10 |
| partial_null_delta1 | 0.12000 | -0.01555 | 0.05106 | 10/10 | 1/10 |
| reference | 0.11961 | 0.00327 | 0.03237 | 10/10 | 6/10 |
| mnar | 0.11923 | 0.03961 | 0.05547 | 10/10 | 8/10 |
| matched_mcar | 0.11983 | 0.01913 | 0.04530 | 10/10 | 7/10 |
| matched_mar | 0.12067 | -0.01095 | 0.04409 | 10/10 | 4/10 |
| matched_mar_h | 0.11960 | -0.02735 | 0.06637 | 10/10 | 3/10 |

Test wykonania, nie walidacja mocy, pokrycia ani liczebności. Pełny tryb NOT_RUN. Dane wyłącznie syntetyczne. Przedziały Wilsona dla proporcji w JSON/CSV nie oznaczają przedziałów dla efektu.
