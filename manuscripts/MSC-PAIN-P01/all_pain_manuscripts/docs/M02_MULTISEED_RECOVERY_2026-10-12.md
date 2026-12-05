# M02 multiseed recovery, 2026-10-12

Version: **1.1.2**. Post-merge reproduction update: **2026-10-16**.

Status: exploratory synthetic stress test, not empirical validation or confirmatory evidence.

The recovered reproducibility package has been integrated as `simulations/m02_multiseed_recovery.py`, `simulations/tests/test_m02_multiseed_recovery.py`, `simulations/results/m02_multiseed_summary.json` and `simulations/results/m02_multiseed_ledger.csv`. The design comprises 64 seeds, 3 scenario designs, 6 generators, 2 flip conditions and 2,304 fits. A clean local scratch rerun on 2026-10-13 reproduced both result files byte-for-byte. On 2026-10-15, the source and tests were retrieved again from PR head `ae16ecfc0ba45ce75310b7ea01a0b2a12644b49a` and executed in a fresh directory. The 7/7 tests passed, the regenerated outputs had the recorded hashes, and structural checks confirmed 2,304 ledger rows, 36 summary groups and 64 seeds. A fresh extraction of trusted `main` commit `fb636b7bee85585cab11beb315ae9bd29b9c8c28` was executed on 2026-10-16. All 7 regression tests passed. Regenerated outputs matched the committed SHA-256 identifiers, with 2,304 ledger rows, 36 summary groups and 64 seeds. No GitHub Actions workflow was dispatched.

Locally reproduced synthetic outcomes: in the fully crossed design, uncertainty, backlash and desert were each uniquely recovered in 64/64 seeds with 0% and 5% outcome flips. Under uncertainty=loss, uncertainty and backlash were not uniquely identifiable (0/64 each); without the deservingness cue, desert was not uniquely identifiable (0/64). Null alternatives are nested and exact ties do not constitute unique recovery. The out-of-family mixture is not represented by a correct single-family label.

Local scratch execution passed 7/7 regression tests. Summary SHA-256: `051f46db8d63dcb08b7aaeffe937291e74f939b018d55a0e85e62b223345b198`. Ledger SHA-256: `8d230618db3e9e4242d619bfc5720496a54891b0f6bd5b42be9d63e9d2937075`. These hashes identify the committed outputs; they do not validate the psychological model.

## Verification

Run from `simulations/`:

```bash
python -m unittest -v tests/test_m02_multiseed_recovery.py
python m02_multiseed_recovery.py --summary results/m02_multiseed_summary.json --ledger results/m02_multiseed_ledger.csv
```

## Outstanding
- [x] Commit simulation source, tests, summary and ledger; reproduce both outputs locally and verify hashes.
- [x] Retrieve source and tests from PR head `ae16ecfc0ba45ce75310b7ea01a0b2a12644b49a`; rerun 7/7 tests and verify output hashes and ledger structure (2026-10-15).
- [x] Independently rerun the committed analysis from trusted `main` commit `fb636b7bee85585cab11beb315ae9bd29b9c8c28`; 7/7 tests passed and both output hashes matched (2026-10-16).
- [ ] Run repository-wide checks or manual main-only CI only when required for a release review.
- [ ] Audit utility-scale equivalence, covariate error and sample-size sensitivity.
- [ ] Verify citations and novelty against full texts.
- [ ] Update manuscript Results only with clearly labeled synthetic findings.

No human recruitment, questionnaire deployment, protocol amendment or submission is authorized. Respect `docs/LOW_COST_EVIDENCE_STRATEGY.md` and frozen analyses.
