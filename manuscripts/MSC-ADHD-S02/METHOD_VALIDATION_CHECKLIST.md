# S02 method-validation checklist

- [x] Machine-readable recovery-event schema exists.
- [x] Semantic validator exists.
- [x] Deterministic controller replay exists.
- [x] Unit tests cover recovery-event semantics.
- [x] Telemetry queue contract and tests exist.
- [x] Pin the manuscript's descriptive schema snapshot: v0.6.0, Git blob `0a7ee0a3c7e8db771d64c2aa188692fbe0f6c751`. This is not a participant-protocol or export freeze.
- [x] Declare the conformance corpus: three reference events and seven deterministic negative mutations in `conformance/manifest.yaml` and the generator. Test execution remains open.
- [x] Commit the schema-derived field table (`tables/schema_fields.tex`); drift check must still run on the submission SHA.
- [x] Add source-level regression assertions for each negative mutation's diagnostic location and reason (`tests/test_s02_conformance_diagnostics.py`); execution remains open.
- [ ] Run and archive the recovery-event validator regressions (including non-finite input rejection), conformance generator's JSON/CSV, diagnostic-specificity test, replay and queue tests at the exact source SHA. Record failures and environment; do not substitute source inspection for PASS.
- [ ] Verify that generated test-result artifacts are reproducible from an authorized execution; do not manually quote unexecuted counts.
- [ ] Add a minimal independent implementation/replay example if feasible.
- [ ] Complete literature positioning against serious-game telemetry standards.
- [ ] Freeze manuscript claims in research/claim_ledger.yaml.
- [ ] Reverify target journal and article type before submission.

## Historical reproduction commands (original repository root; not executable as written in ARC)

The following inventory is retained for provenance, not as the current execution procedure. See the migration mapping below.

```bash
python -m unittest discover -s tests -p 'test_recovery_event_validator.py'
python -m unittest discover -s tests -p 'test_s02_schema_table.py'
python -m unittest discover -s tests -p 'test_s02_conformance_diagnostics.py'
python -m unittest discover -s tests -p 'test_controller_replay.py'
python -m unittest discover -s tests -p 'test_telemetry_queue.py'
python scripts/generate_s02_schema_table.py --check
python scripts/generate_s02_conformance_report.py --output artifacts/s02-conformance
```

## Exact-revision evidence capture (authorized isolated checkout)

Execute from a clean checkout of the PR head in an isolated, nonpersistent environment. Do not run feature-branch code on the permanent Actions runner. Record the resolved commit, Python and LaTeX tool versions, command exit statuses, and unedited stdout/stderr. For the complete suite, use `python -m unittest discover -s tests -p 'test_*.py'` in addition to the focused commands above. For S02 PDF, use the repository's documented latexmk/Biber build command and retain its build log; do not infer success from a generated filename alone.

After the commands complete, compute SHA-256 digests of the conformance JSON/CSV, schema-derived table, test logs and PDF (when produced). Record the exact source commit, schema blob `0a7ee0a3c7e8db771d64c2aa188692fbe0f6c751`, runtime versions, exit codes, artifact paths and digests together in the PR. Compare a second independently generated set of conformance artifacts against the first, ignoring only explicitly documented nondeterministic metadata. Any missing file, failed command, changed schema blob, mismatch or unavailable tool is FAIL, BLOCKED or NOT_RUN as appropriate, never PASS.

The three reference fixtures and seven negative mutations are a declared synthetic corpus, not a measured performance result. Keep their counts distinct from executed pass/fail totals, and do not use a passing software suite as evidence of construct validity or clinical benefit.

Execution status for this checklist revision: **NOT_RUN** (GitHub connector does not execute private-branch Python or LaTeX). The listed commands are not evidence of passing tests. Archive logs, JSON/CSV, Python version and exact tested SHA before updating the manuscript's results or submission readiness. The regression test command above is required even though PR #89 was merged on 2026-11-07; merging does not establish execution at the merged SHA. PDF compilation, source verification, independent review and journal eligibility remain separate gates.

## Evidence acceptance matrix (execution gate)

| Claim or artifact | Required evidence | Failure condition | Current state |
| --- | --- | --- | --- |
| Pinned structural inventory | Pinned schema and descriptive table match, schema-table regression | Changed blob or table drift | PARTIAL: 3/3 tests locally; exact ARC CI pending |
| Positive and negative conformance | Generator outputs JSON/CSV; all three declared reference cases and seven declared mutations are evaluated with diagnostic-location assertions | Any unexpected acceptance/rejection, missing artifact or diagnostic mismatch | NOT_RUN |
| Replay determinism | Controller replay tests run twice from the same SHA, configuration and runtime; compare normalized outputs | Different semantic outputs or unreported nondeterminism | NOT_RUN |
| Queue semantics | Telemetry queue tests and recovery-event validator regressions pass with raw logs | Missing, reordered or silently reclassified events | PARTIAL: 7/7 pinned record and identity checks, see below |
| Reproducible package | SHA-256 hashes, runtime versions, exact command exit codes and artifact manifest are retained | Missing provenance, nonzero exit status or unaccounted artifact difference | NOT_RUN |
| Manuscript PDF and references | latexmk/Biber log, bibliography verification and PDF digest correspond to the tested source revision | Build failure, unresolved citation or untraceable PDF | NOT_RUN |

**Interpretation rule:** these are software-conformance gates only. They cannot establish recovery construct validity, transfer, diagnostic accuracy or clinical efficacy. A checklist entry may change to PASS only after the corresponding archived execution evidence is inspected. The manuscript's descriptive schema snapshot does not freeze the participant-facing protocol.

## Independent evidence review protocol

Before marking any gate PASS, a reviewer who did not generate the artifacts must compare the declared conformance manifest with the archived machine-readable outputs. For each positive fixture, record its identifier, observed validator verdict and whether required fields and event ordering satisfy the pinned schema. For each negative mutation, record its identifier, expected diagnostic location/reason, observed diagnostic location/reason and whether rejection occurred for the intended reason. A rejection caused by an unrelated parsing error is not a successful semantic conformance check. Preserve all mismatches, including failures of the validation harness itself.

For replay, compare canonicalized semantic event sequences from two clean runs at the same revision and configuration, retaining original raw outputs as well. Canonicalization may remove only documented volatile metadata; it must not reorder events, discard missing values or normalize away changes in censoring, invalidity, timestamps used for decisions or controller state transitions. Report the exact comparison rule and any differences. If the replay test does not exercise an independently implemented consumer, label the claim **within-implementation determinism**, not cross-implementation interoperability.

The evidence manifest must distinguish **declared fixtures**, **executed test cases**, **passed cases** and **excluded or inconclusive cases**, with explicit denominators. A missing log or absent execution is NOT_RUN, not a zero-failure result. Independent review, journal scope verification and manuscript citation checks remain open until supported by dated evidence.

## Machine-readable evidence record contract (proposed, not executed)

For each command, retain one immutable record with `source_sha`, `schema_blob_sha`, `command`, `working_directory`, `runtime_versions`, `started_utc`, `exit_code`, `stdout_sha256`, `stderr_sha256`, `output_artifacts` (path and SHA-256), and `status`. The evidence record must identify the ARC PR head and the exact source SHA of each dependency used for the run; a new documentation commit invalidates any claim that an earlier SHA is the tested submission revision. Record the operating system, locale, timezone and dependency-lock identifier when relevant. Keep raw logs outside Git if they contain sensitive information; store only non-sensitive checksums and authorized references in the PR.

Use only `PASS`, `FAIL`, `NOT_RUN`, `BLOCKED_TOOL_UNAVAILABLE`, `BLOCKED_PERMISSION` or `INCONCLUSIVE` for individual execution records. `PASS` requires a zero exit code and verified expected outputs, not merely successful process termination. `INCONCLUSIVE` covers a completed run whose diagnostic or comparator is insufficient to adjudicate the claim. A blocked command must include the unavailable capability or denied permission, not a fabricated exit code. An overall gate passes only when every required constituent record passes and the independent reviewer signs off on the evidence mapping.

Before running the corpus, freeze a machine-readable mapping from each fixture/mutation ID to its expected acceptance verdict, diagnostic JSON path and semantic reason. The reviewer must compare observed diagnostics to this mapping without changing expectations after observing outcomes. Any subsequent correction requires a versioned deviation and a fresh run; the synthetic fixtures must not be presented as external validation data.

## Current migration mapping (T01, 2026-12-03)

See [ROADMAP.md](ROADMAP.md) for immutable source revisions. In separate isolated checkouts of lib-events and lib-adapt at those revisions, use the working directory `migration/arc-adhd`. Preserve the source tree unchanged and disable participant data collection. In lib-events the following commands resolve to existing files:

```bash
python -m unittest discover -s tests -p 'test_recovery_event_validator.py'
python -m unittest discover -s tests -p 'test_telemetry_queue.py'
```

In lib-adapt, the replay script and test exist, but the default configuration path is absent. In a disposable checkout only, copy the exact ARC S02 configuration `contracts/config/controller_rules.example.json` (blob `9e612a85535d2d9786f17916ee2ba328e9a47134`) to `migration/arc-adhd/config/controller_rules.example.json` after verifying its blob. Record this explicit overlay, its digest and all three source revisions; never modify the pinned dependency repository. Then from the migration directory run:

```bash
python -m unittest discover -s tests -p 'test_controller_replay.py'
python scripts/replay_controller.py examples/controller_replay_cases.json --strict
```

Run the replay twice and compare semantic outputs. Generator, table-drift script and diagnostic-specificity regression are not present in the inspected trees; their historical commands above are NOT_RUN and blocked until the missing S02-specific harness is located or restored in T03. The corpus manifest paths refer to lib-events migration examples; its historical workflow reference is not an active ARC workflow. No conformance artifact or test result is asserted. Do not copy library implementations into ARC.

## S02 integration harness (T03, 2026-12-03)

From the S02 directory in an isolated checkout, with clean dependency repositories at the pinned revisions in ROADMAP.md, set S02_EVENTS and S02_ADAPT to their absolute repository roots. Run:

```bash
python analysis/conformance.py --events "$S02_EVENTS" --output /tmp/s02-conformance
python analysis/replay.py --adapt "$S02_ADAPT"
python -m unittest discover -s tests -v
````

The harness compares all reference decisions across two calls and tests the declared diagnostic location and reason. For independent process reproducibility run twice and compare outputs. Sequence qualification is separate from reconstructing application state; no full-session controller reconstruction is claimed. Historical missing generator and diagnostic test are superseded by this harness; table-drift check remains open. No execution result is claimed at this revision.

## Existing contract CI integration (T03, 2026-12-03)

The existing public GitHub-hosted contract matrix prepares detached clean checkouts of the two public pinned dependencies under RUNNER_TEMP, without credentials or dependency installation. The S02 step runs conformance and replay in separate Python processes, compares JSON/CSV outputs byte-for-byte, and prints synthetic evidence in the job log. The existing manuscript discovery step runs S02 unittest tests with the same dependency roots. No new runner, workflow, secret, paid service or publication is introduced. Both HEAD and merge jobs must pass; configuration is not execution evidence. Inspect the exact SHA and step logs before acceptance.


## T05: synthetic queue record evidence (2026-12-24)

Executed a minimal isolated extraction of the public dependency `lib-events` at `786335535e7362626505e3dfe3a498d9ffd629ad`, path `migration/arc-adhd`. Verified Git blob SHA-1 against decoded file bytes before running; no dependency source was modified. Python 3.12.16; Linux x86_64, command `PYTHONPATH=. python3 -B -m unittest discover -s tests -p test_telemetry_queue.py -v`; exit 0. No participants or network transport.

| Input | Git blob |
| --- | --- |
| tests/test_telemetry_queue.py | f6baef13b714d7bee36f3b7578ce2131e6a4dba8 |
| scripts/validate_telemetry_queue.py | a54f49cd52e75539dd3c72ea6a9fbfe9e2c9c2b4 |
| examples/telemetry_queue.pending.json | 5de887e00cd67506515f6dd4efaea97f5b866372 |
| examples/telemetry_queue.acknowledged.json | 7b4901f1b95a47f6e1597c330affb24730a3ad37 |
| schemas/telemetry_queue_record.schema.json | bcd8f39cb0261be8e671ab68da52e77d1305ef5d |

Observed unittest transcript (outcomes, omitting docstrings):

```text
test_acknowledged_record_requires_ack_id ... ok
test_direct_identity_key_in_payload_is_rejected ... ok
test_pending_record_cannot_be_acknowledged ... ok
test_precise_location_key_is_rejected ... ok
test_reference_records_are_valid ... ok
test_same_event_id_with_different_payload_is_conflict ... ok
test_same_event_id_with_same_payload_is_idempotent ... ok
Ran 7 tests in 0.001s
OK
```

Raw local transcript SHA-256 `4ab9b00caca4bc60f75ef3c43b685876ffdb7277b0dec5a712c4e4664e039f39`; durable method and outcomes above, original local log not committed. These seven methods are finite assertions, not a population error rate, end-to-end queue test or clinical validation. No recovery-event regulator/transport test or schema-table drift execution is implied. T05 remains IN_PROGRESS; exact ARC CI and remaining artifact gates separate.


## T05: descriptive schema-table drift check (2026-12-24)

Executed a new independent regression `tests/test_schema_table.py` against the byte-verified ARC blobs `0a7ee0a3c7e8db771d64c2aa188692fbe0f6c751` (schema) and `5f0881600e5caa3e390721445ee68146ce6cfdd1` (table) from HEAD `01b9d5547d7ed67144f37e19f06a0f58e632f2ae`. The test computes expected rows from the schema top-level properties and selected-constraint convention, independently of the table formatting. It checks ordered identity, type, requiredness, selected constraints, version, and detects deliberate changes to a required flag and lower bound in memory. Python 3.12.16; `python3 -B -m unittest discover -s tests -p test_schema_table.py -v`; exit 0. Ran 3 tests, all OK (test_inventory, test_schema_version, test_detect_changed_requirement_and_constraint). All 41 rows and 32 required fields matched. Schema/table were not modified. This is a semantic drift regression, not recreation of the historical generator or a complete nested JSON Schema conformance result. Previous exact CI 51503532603 confirmed S02 PDF and sequence test on HEAD `01b9d5547d7ed67144f37e19f06a0f58e632f2ae` and merge `74da7c4fff734c2b9e1124ac423de29ad8f93473` (jobs 159167616599 and 159167616964). Current test CI and independent evidence-package review remain open; T05 IN_PROGRESS.
