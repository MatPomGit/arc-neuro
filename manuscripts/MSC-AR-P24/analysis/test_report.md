# T02 — techniczny raport testów (2026-12-24)

- Rewizja źródłowa: `51dfa8e1602dd34b516149166fa1d531f36680dd`.
- Plik: `test_p24_aggregation.py`; Git blob `9e751bafc66273ea4a263bfa3a519f72090bbfde`.
- Lokalna kopia odtworzona z odczytu GitHub; `git hash-object` potwierdził identyczność.
- Python 3.13.5; polecenie `python test_p24_aggregation.py -v`.
- Wynik: 13 testów, 0 błędów, 0 niepowodzeń, exit 0.

```text
Ran 13 tests in 0.000s

OK
```

Zakres: C01–C09, niezmienniczość repertuaru, ekspozycja częściowa, sześć klas i reprezentacja niekompletnego tygodnia. Ostatni test nie implementuje bramki kompletności. Testy syntetyczne, bez walidacji koderów i bez danych uczestników. CI oraz kompilacja nie są potwierdzone tym raportem. T02 PARTIAL; T03 BLOCKED; protokół niezamrożony.
