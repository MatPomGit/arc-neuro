# Research agent working agreement

## Submission-first editorial directive (2026-11-07)

Follow [RESEARCH.md](RESEARCH.md#submission-first-publication-policy-author-directive-2026-11-07): prioritize author-approved submission of a scientifically defensible, completed manuscript over indefinite polishing driven by fear of rejection. An achievable publication even at 20 verified Polish evaluation points is preferable to an unpublished manuscript, but points and acceptance are not guaranteed. Prepare a journal shortlist, requirements, submission package and author decision; after rejection, propose revision and resubmission. Never bypass evidence, ethics, consent, novelty, safety or author-approval gates; do not submit, contact publishers or incur APC without explicit author approval.


Project: ARC-PAIN. Read PROJECT_STATE.yaml, research/README.md, manuscripts/publication_matrix.yaml, protocols/README.md and docs/research_workflow.md first.

- No new human participant experiments are authorized or planned. Prefer nonharmful computational research and legitimate published/secondary evidence.
- Never invent papers, DOIs, PRISMA counts, data, effects, p-values, preregistrations, ethical approvals or journal acceptance.
- Distinguish reported literature, conceptual speculation, programmable toy outcomes and independently verified observations.
- Protocol DRAFT means not preregistered. Existing toy results predate the protocol templates; do not retroactively upgrade them.
- Record substantial novel facts in research/claim_ledger.yaml with research/evidence_registry.yaml links. A historical literature mapping does not satisfy a systematic search.
- Preserve valid negative results, failed model recovery, and all changes after a protocol freeze. Log consequential decisions and deviations.
- Require independent paper ownership; M04 and M05 are conditional candidates, not promised publications.
- Keep LaTeX sections modular and BibLaTeX citation keys consistent. Verify all bibliographic claims and compilation before a release.
- Use scripts/audit_research.py, scripts/verify_synthetic_baselines.py and the standard-library simulation unittest suite; passing CI verifies source/structure and model-output consistency only.
- Generate local SHA-256 manifests with scripts/create_evidence_manifest.py before preparing an evidence freeze. Do not equate a checksum with a validated experiment.
- Before working on a manuscript, read its protocol and journal target; do not claim submission readiness until the human-reviewed release checklist is complete.
- Avoid AI Scan, automatic publication or automatic participant interaction. No secrets, personal information or unlicensed PDFs in Git.

## Reguły GitHub Actions (AI)

- Wszystkie workflow działają **ręcznie** przez `workflow_dispatch`, wyłącznie na `main`. Nie wywołuj działań na gałęziach badawczych ani dla PR.
- Każdy job ma ochronę `github.ref == 'refs/heads/main'`. Celowo wyłączone eksperymenty (`if: false`) pozostaw wyłączone; nie znoszą ich potwierdzenia ani automatyczne akcje.
- Ciężkie kompilacje, testy naukowe, obliczenia i publikacje wymagają świadomej decyzji oraz kontroli zasobów. Automatyczne wyjątki mogą dotyczyć wyłącznie dobrze uzasadnionych `push.branches: [main]` z wąskimi filtrami `paths`.
- Zabronione obejścia: `pull_request`, `pull_request_target`, `workflow_run`, tag, push na inne gałęzie, `repository_dispatch`. Testy zmian wykonuj lokalnie, nie raportuj niesprawdzonych wyników.
- Zawsze wybieraj `main` w formularzu, ponieważ historyczne definicje na gałęziach mogą nie mieć ograniczeń.

## GitHub Actions execution policy (mandatory for AI agents)

1. **Manual by default.** Use `workflow_dispatch` for costly CI, model training, publications, Android builds, manuscript compilation, GPU jobs, benchmarks and research experiments. Do not add automatic runs unless explicitly justified.
2. Automatic workflows, where necessary, may run only on `push` to `main`, with `branches: [main]` and narrow `paths` filters where possible. Never use `pull_request`, `pull_request_target`, `merge_group`, or feature-branch push triggers.
3. Every job must have an effective `github.ref == 'refs/heads/main'` condition, including manual jobs. Retain all current approval inputs, disabled gates, permissions, runner labels, concurrency and secrets.
4. Preserve essential scheduled backups, critical service monitoring and scheduled maintenance after checking their purpose. They operate on the default `main` branch; do not silently disable them.
5. Run tests locally on development branches; GitHub Actions verification happens on `main`. Agents must not trigger Actions on feature branches. GitHub may record a skipped manual run, and old branch copies of workflows may not carry the new guards.
6. Before introducing or changing a workflow, inventory existing YAML files, verify triggers and job guards, and document any automatic-run exception. Check branch protection requirements when removing PR checks. Never claim successful CI without inspecting the real run.

## Repository GitHub Actions policy

AI agents **must** follow [`.github/ACTIONS_POLICY.md`](.github/ACTIONS_POLICY.md): private, manual-first workflows, automatic exceptions only on `main`, no PR or feature-branch CI, and no weakening of existing safety/approval gates.

## Complete delivery before starting new work

Follow the [shared delivery pipeline](https://github.com/MatPomGit/research-autopilot/blob/41ddb950a363df2ef78850ac9766c130880b2fd9/docs/architecture/DELIVERY_PIPELINE.md). Research Autopilot remains the sole controller.

Before starting a feature, read the complete current PR inventory and existing task ownership. Finish the repository's existing PR first. Reuse its branch for repairs.

Limit autonomous feature work to one active PR per repository and five across the managed portfolio. Count drafts, testing, review and repair as active work. A blocked PR does not free a feature slot.

Prioritize repairs, validation, review, authorized merge and branch cleanup before new features. Handle security and dependency blockers first. Do not create a separate report-only PR for each validation run.

Use reusable validators from a trusted controller revision. Run one bounded batch per host, with isolated execution, exact source SHAs and separate check results. Record FAIL, BLOCKED, UNAVAILABLE and NOT_RUN without treating them as PASS. Syntax checks do not establish scientific validity or teaching-material correctness.

After the applicable checks, reviews and current GitHub rules pass, merge within existing user authorization. Do not request the same authorization again. Delete only a confirmed merged, owned branch after verifying its current SHA and that no dependent PR needs it. Merge does not authorize deployment or publication.

For blocked work, record the reason, required exit condition and next safe action. Continue unrelated authorized repairs without starting another feature in the blocked repository. Report completed merges, remaining PR age and blockers; do not use PR creation count as the progress metric.

## Dodatkowy kontrakt operacyjny (2026-10-31)
- Przed nowym zadaniem, rezerwacją Issue, użyciem skilli, zmianą kodu, testami i PR czytaj [procedurę autonomiczną](docs/development/agent-workflow.md). Wszystkie powyższe reguły projektu nadal obowiązują.
- Weryfikuj exact SHA, pochodzenie danych, wymagane zatwierdzenia GitHub i różnicę między merge, badaniem a wdrożeniem.

## Runbook (obowiązkowy)
Utrzymuj [runbook](docs/runbook.md) jako kanoniczną instrukcję operacyjną. Aktualizuj go w tym samym PR co zmiana poleceń, środowiska lub procedur awaryjnych; nie usuwaj ani nie duplikuj.
