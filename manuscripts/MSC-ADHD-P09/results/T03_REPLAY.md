# T03: dowody wykonania syntetycznego replay

Data: 2026-12-02. Wersja kodu 0.1.0. Źródłowy HEAD PR #112: `5abc12660a78ec3bed2b67a8b35da8fbaa7fff17`. Wyłącznie syntetyczne dane. Wykonano lokalnie w izolowanym katalogu czterech plików, Python 3.13.5, Linux x86_64, biblioteka standardowa. Klon GitHub niedostępny (DNS); pliki odtworzono z odczytu konektora na dokładnym HEAD, zweryfikowano zgodność blobów za pomocą git hash-object (4/4).

| Plik | SHA-1 blob |
| --- | --- |
| analysis/replay.py | c7d899fa58cc94a721ab3a68c81df9243932818c |
| analysis/replay_config.json | 3e9f23d97610b8bc57a0de23be4ffa400e6a565d |
| tests/synthetic/test_replay.py | 797fa105e03574defdf29f9c025c17797b664fdd |
| ../MSC-ADHD-P01/contracts/config/phase0_recovery.example.json | d4fa01a3c5fc60fcde1918933634a12155b7cf30 |

## Testy

Z katalogu repozytorium: `python -m unittest discover -s manuscripts/MSC-ADHD-P09/tests/synthetic -v`.

Rzeczywisty log:
```text
test_clock (test_replay.ReplayTests.test_clock) ... ok
test_hoeffding_not_degenerate (test_replay.ReplayTests.test_hoeffding_not_degenerate) ... ok
test_nondegenerate_paired_bootstrap (test_replay.ReplayTests.test_nondegenerate_paired_bootstrap) ... ok
test_pairing_and_denominators (test_replay.ReplayTests.test_pairing_and_denominators) ... ok
test_participant_weighting_and_ties (test_replay.ReplayTests.test_participant_weighting_and_ties) ... ok
test_quality_and_stop (test_replay.ReplayTests.test_quality_and_stop) ... ok
test_reference_and_boundary (test_replay.ReplayTests.test_reference_and_boundary) ... ok
test_scenarios_and_reproducibility (test_replay.ReplayTests.test_scenarios_and_reproducibility) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.099s

OK
```

## Wykonanie scenariuszy

Polecenie wykonane dwukrotnie:
```sh
python manuscripts/MSC-ADHD-P09/analysis/replay.py > report1.json
python manuscripts/MSC-ADHD-P09/analysis/replay.py > report2.json
cmp report1.json report2.json
sha256sum report1.json report2.json
```
Oba przebiegi ukończone, cmp PASS. Oba raporty 136946 bajtów, SHA-256 `4c71ba7dbc253311da8a5d2b94280de71a86fe3b2e8d3fe3b8a7fc1c1bc6faf0`. SHA-256 kontraktu P01 z raportu: `d2605ed4c414768fb4f5215d4b7ab241e679ed8ecff4ba050c24cd922a04e8ea`. Raport pełny odtwarzalny poleceniem; repozytorium przechowuje podsumowanie i hash, nie 136946-bajtową kopię. Seed 20261202, 8 syntetycznych osób, 3 epizody na kontekst, 5000 replikacji, 24 kwalifikowane epizody w każdym kontekście każdego scenariusza.

| Scenariusz | Wspólne n | D (ms) | CI95 (ms) | Dostępność C1 | Niezgodność statusów C1 | Obserwowane pary C1 | STOP C1 | Jednostronny brak C1 | Degeneracja D |
| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | --- |
| calibrated_clock | 8 | 0 | [0,0] | 1 | 0 | 24 | 0 | 0 | tak |
| censor | 0 | ND | ND | 1 | 1 | 0 | 0 | 0 | ND |
| context_delay | 8 | 1000 | [1000,1000] | 1 | 0 | 24 | 0 | 0 | tak |
| early_stop | 0 | ND | ND | 0 | ND | 0 | 24 | 0 | ND |
| gap | 0 | ND | ND | 0 | ND | 0 | 0 | 1 | ND |
| heterogeneous_delay | 8 | 1000 | [0,2000] | 1 | 0 | 24 | 0 | 0 | nie |
| identity | 8 | 0 | [0,0] | 1 | 0 | 24 | 0 | 0 | tak |
| jitter | 8 | 0 | [0,0] | 1 | 0 | 24 | 0 | 0 | nie |
| late_stop | 8 | 0 | [0,0] | 1 | 0 | 24 | 24 | 0 | tak |
| low_frequency | 0 | ND | ND | 0 | ND | 0 | 0 | 1 | ND |
| one_missing | 0 | ND | ND | 0 | ND | 0 | 0 | 1 | ND |
| residual_clock | 0 | ND | ND | 0 | ND | 0 | 0 | 1 | ND |
| selective_loss | 4 | 0 | [0,0] | 0,5 | 0 | 12 | 0 | 0,5 | tak |

ND: nieestymowalne/nieokreślone. 13/13 przebiegów ukończonych; nie oznacza 13 niezależnych testów asercyjnych. Testy unittest: 8/8. Zerowa szerokość percentylowego CI w scenariuszu jitter mimo niestałego rozkładu bootstrapowego jest ograniczeniem dyskretnego rozkładu; E3 oceni, czy potrzebne jest jawne oznaczenie tego przypadku. Brak podstaw do wnioskowania klinicznego. Nawet przy idealnych parach n=8 nie spełnia konserwatywnej bramki Hoeffdinga. Fizyczna kwalifikacja, kompletna integracja S02, pełny audit-live i lokalna kompilacja NOT_RUN/niepotwierdzone. CI #46834234817: na HEAD i merge kroki 1–9 PASS, krok 10 w toku w chwili odczytu; brak końcowego wyniku. Nie utożsamiać lokalnego PASS z pełnym CI.

T03: REVIEW_PENDING, wymagany odbiór E3–E5. Bez badań i publikacji.
