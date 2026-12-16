# Research agent working agreement — legacy P01–P06 evidence

**Scope (2026-12-05):** this agreement preserves scientific safeguards for the former six-paper programme M01–M06 (= P01–P06). The [repository AGENTS.md](../../../AGENTS.md), [current ten-paper PROGRAM.md](../PROGRAM.md) and each article's ROADMAP.md govern ongoing work. Legacy operating policies are superseded by current repository policy; this file grants no additional authorization.

## Submission-first editorial directive (2026-11-07)

Follow [RESEARCH.md](RESEARCH.md#submission-first-publication-policy-author-directive-2026-11-07): prioritize author-approved submission of a scientifically defensible, completed manuscript over indefinite polishing driven by fear of rejection. An achievable publication even at 20 verified Polish evaluation points is preferable to an unpublished manuscript, but points and acceptance are not guaranteed. Prepare a journal shortlist, requirements, submission package and author decision; after rejection, propose revision and resubmission. Never bypass evidence, ethics, consent, novelty, safety or author-approval gates; do not submit, contact publishers or incur APC without explicit author approval.


Project: ARC-PAIN legacy evidence. Read the [current programme](../PROGRAM.md), [legacy state](PROJECT_STATE.yaml), [research records](research/README.md), [historical ownership matrix](manuscripts/publication_matrix.yaml), [protocol index](protocols/README.md) and [research workflow](docs/research_workflow.md).

- P01–P06 retain their non-recruiting protocols. P07–P09 are prospective human-study plans and P10 is a prospective coder-validation plan. None authorizes recruitment, participant contact or data collection; required scientific, ethical and privacy approvals remain separate.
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

## GitHub Actions policy

Use the current [ARC Neuro CI and publication policy](../../../.github/ACTIONS_POLICY.md) and [repository AGENTS.md](../../../AGENTS.md): isolated, read-only public contract checks on exact PR HEAD and merge revisions; no privileged execution of untrusted code, disclosure of private data, extra cost or publication without authorization. The old manual-only policy from the standalone repository does not govern ARC Neuro PRs.

## Complete delivery before starting new work

Follow the current [repository workflow](../../../.github/AGENT_WORKFLOW.md). The historic standalone delivery pipeline is not a separate active controller or task queue.

Before starting a feature, read the complete current PR inventory and existing task ownership. Finish the repository's existing PR first. Reuse its branch for repairs.

Apply the current ARC-specific PR and branch limits in the repository AGENTS.md; retain existing PRs for repairs and do not start a parallel queue.

Prioritize repairs, validation, review, authorized merge and branch cleanup before new features. Handle security and dependency blockers first. Do not create a separate report-only PR for each validation run.

Use reusable validators from a trusted controller revision. Run one bounded batch per host, with isolated execution, exact source SHAs and separate check results. Record FAIL, BLOCKED, UNAVAILABLE and NOT_RUN without treating them as PASS. Syntax checks do not establish scientific validity or teaching-material correctness.

After the applicable checks, reviews and current GitHub rules pass, merge within existing user authorization. Do not request the same authorization again. Delete only a confirmed merged, owned branch after verifying its current SHA and that no dependent PR needs it. Merge does not authorize deployment or publication.

For blocked work, record the reason, required exit condition and next safe action. Continue unrelated authorized repairs without starting another feature in the blocked repository. Report completed merges, remaining PR age and blockers; do not use PR creation count as the progress metric.

## Dodatkowy kontrakt operacyjny (2026-10-31)
- Przed nowym zadaniem, rezerwacją Issue, użyciem skilli, zmianą kodu, testami i PR czytaj [procedurę autonomiczną](docs/development/agent-workflow.md). Stosuj ją wyłącznie w zakresie zgodnym z nadrzędnymi regułami ARC Neuro.
- Weryfikuj exact SHA, pochodzenie danych, wymagane zatwierdzenia GitHub i różnicę między merge, badaniem a wdrożeniem.

## Runbook (obowiązkowy)
Utrzymuj [runbook](docs/runbook.md) jako instrukcję odtwarzania historycznych artefaktów P01–P06. Aktualizuj go w tym samym PR co zmiana poleceń, środowiska lub procedur awaryjnych; nie usuwaj ani nie duplikuj.
