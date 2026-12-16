# Result artifacts and research provenance

**Status:** Operational rules and simple software controls. No independently reproduced psychological study is claimed.

## Chain of evidence

`research question -> manuscript protocol -> code/source -> analysis run -> evidence ID -> claim ledger -> manuscript result -> release snapshot`

- `manuscripts/publication_matrix.yaml` allocates one primary contribution owner per manuscript.
- `research/claim_ledger.yaml` records whether each statement is a hypothesis, a synthetic control, an external literature claim, or supported secondary evidence.
- `research/evidence_registry.yaml` links artifacts and generators. It currently contains synthetic illustrations only, without a frozen publication checksum.
- `research/decisions/` and `research/deviations/` preserve changes to the plan, with deviation records reserved for frozen procedures.
- `research/negative_results.md` captures genuine failed recovery or disconfirming outcomes without recasting them as successful tests.

## Minimal executable checks

Run in the repository root using the shared ARC-PAIN directory:

```sh
python docs/arc-pain/legacy/scripts/audit_research.py
python -m unittest discover -s docs/arc-pain/legacy/scripts -p 'test_*.py' -v
(cd docs/arc-pain/legacy/simulations && python -m unittest discover -s tests -v)
python docs/arc-pain/legacy/scripts/verify_synthetic_baselines.py
python docs/arc-pain/legacy/scripts/create_evidence_manifest.py
```

The verifier recomputes the deterministic M02 choice-recovery and M06 factorial policy-grid controls **in memory**, comparing them to the saved JSON/CSV files. It never modifies the baselines. A failure means numerical drift or misreported software output, not necessarily a falsified psychological claim.

The manifest utility creates `docs/arc-pain/legacy/simulations/results/_local/evidence_manifest.json` containing local SHA-256 hashes, file sizes, Python runtime and the actual Git revision. This destination is ignored by Git. The utility refuses to overwrite a previous manifest, preventing silent replacement of a recorded snapshot. **No experimental computation, human validation or external preregistration is performed by creating the manifest.**

If a genuine research result is to be archived or reported, supplement the manifest with exact executable command, initial/final conditions, study selection if applicable, all seeds and parameter values, licensed raw/source records, independent reproduction notes and verifiable storage/release location. The current toy files lack that complete publication-level chain.

## Per-manuscript requirements

| Article | Minimum source evidence before submission |
| --- | --- |
| M01 | Independent source audit, construct discriminants, causal alternatives and explicit theory falsification |
| M02 | Free-parameter and temperature recovery, alternative generators, multi-seed uncertainty, held-out comparison |
| M03 | Exact dated database searches, exports, deduplication/screening log and completed PRISMA-ScR evidence chart |
| M04 | Paired factual/normative effect extraction from eligible studies, dependence/covariance plan and preregistered synthesis or documented no-go |
| M05 | Literature-linked task/contrast/brain inference matrix, correction and replication checks, novel contribution assessment |
| M06 | Complete ODD, alternative policy models, sensitivity maps, multi-seed networks, informative null and ablation tests |

The journal-specific release gates remain in `docs/publication_release_checklist.md` and `docs/JOURNAL_TARGETS_2026-10-08.md`. The audit **must never replace scientific peer review**.
