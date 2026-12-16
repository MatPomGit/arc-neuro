# ARC-PAIN: research governance and provenance

This is the evidence audit trail for the legacy P01–P06 subprogramme (historical M01–M06). It complements the scoped PROJECT_STATE.yaml. The [current P01–P10 programme](../../PROGRAM.md) and individual roadmaps govern the ten-paper portfolio.

Latest M01 source and novelty recheck: [audit](../docs/M01_NOVELTY_SOURCE_RECHECK_2026-10-09.md), [current source-level record](../../../../manuscripts/MSC-PAIN-P01/SOURCE_RECHECK_2026-10-09.csv). Historical inspection levels are retained separately.

## Records
- [claim_ledger.yaml](claim_ledger.yaml): scoped, refutable scientific propositions; separate hypotheses, external evidence, and code-generated observations.
- [evidence_registry.yaml](evidence_registry.yaml): IDs and traceability of candidate evidence, including synthetic artifacts. Registration does not establish validity.
- [risk_register.yaml](risk_register.yaml): currently open scientific and reproducibility risks with documented exit criteria.
- [quality_manifest.yaml](quality_manifest.yaml): status of every research-quality artifact, not a checklist falsely marked complete.
- [literature_search_log.yaml](literature_search_log.yaml): imported historical targeted mapping and future systematic search runs.
- [citation_verification.csv](citation_verification.csv) and [CITATION_AUDIT.md](CITATION_AUDIT.md): historical DOI, corrections and source-to-claim verification queue; use each recorded verification state, not the initial state.
- [negative_results.md](negative_results.md): valid failures and nulls; do not erase disconfirming outcomes.
- [Decisions](decisions/README.md) and [deviations](deviations/README.md): append-only scientific decisions and changes to frozen protocols.
- [Protocols](../protocols/README.md): manuscript-specific methods, research gates, review protocols, and computational preregistration drafts.
- [Research workflow](../docs/research_workflow.md): decision flow from question to publication release.

## Evidence classes and safe use
- EXTERNAL: verified published or preprint source; journal, bibliographic identity, setting, study design and quoted results must be traced to an individual record.
- THEORETICAL: a proposed mechanism or formal deduction; cannot be promoted to an observed fact.
- SYNTHETIC: a generated model/software output, useful for implementation tests, not for population-level human claims.
- SECONDARY: genuinely extracted quantitative or qualitative published results; no registration without an executed extraction.
- HUMAN: newly acquired observations; none acquired under this legacy programme. Prospective P07–P10 plans require applicable scientific/ethics/governance review and data protection before execution.

**Trace:** CLAIM-ID -> EVIDENCE-ID -> source path -> generator/analysis commit -> locked protocol/configuration -> release manifest -> publication claim. If a link is unavailable, state unresolved, never invent a hash, approval or registration number.

Treat all existing M01-M06 manuscript titles and venue targets as provisional. Protocol files say DRAFT; none are preregistrations deposited at an external registry. Avoid duplicate primary claims across manuscripts. Record both null results and protocol deviations if they occur.

See ../docs/data_management_plan.md, ../docs/reproducibility.md, ../docs/statistical_reporting_policy.md and ../docs/publication_release_checklist.md.
