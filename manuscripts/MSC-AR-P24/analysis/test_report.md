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

## Rozszerzenie regresji (2026-12-24)

- Źródło nadrzędne: PR #209, rodzic `8de7390a58e19eec2b99b5cf99ea09e67f45635c`.
- Blob implementacji `1dc7ecfba611a87097c310dde99f0974fb2a7b9e`; blob testów `50e46474f4f4e798e0bbdf9635a96cb54dcea828`.
- Python 3.12.16; z katalogu analysis: `python -m unittest -v test_p24_aggregation`.
- Wynik lokalny: 21 testów (PASS, exit 0), w tym wszystkie C01–C09, bramki 6/7 i 7/7, niepoprawne wejścia, niezmienniczość repertuaru i 125 kombinacji alternatyw kodowania porównane z niezależnym pełnym wyliczeniem.

Nie potwierdza to trafności konstruktu, zgodności koderów, kompletności dzienniczków rzeczywistych ani modelu podłużnego T03. Nie zmieniono statusów, kryterium kandydackie pozostaje niezamrożone. CI bieżącej rewizji do odbioru.
