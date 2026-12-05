# Research workflow and audit trail

1. **Question:** assign one primary contribution/estimand owner in manuscripts/publication_matrix.yaml. Record rivals and conditions that would refute the proposed account.
2. **Protocol:** prepare the paper-specific document under protocols/M01–M06 and mark DRAFT. Distinguish a genuine registered freeze (external ID required) from a versioned internal protocol.
3. **Source screening:** literature-search records include exact queries, dates, counts, deduplication and decisions. The historical targeted map is not a systematic review.
4. **Model/data preparation:** use ethical nonharmful methods. Synthetic runs must have recorded code, parameters, seeds, splits and class label; secondary effects must retain source location and unit.
5. **Analysis:** implement independent controls, negative/boundary cases, uncertainties and sensitivity analyses. Avoid post hoc substitution of a favorable contrast for a preregistered primary target.
6. **Evidence:** register artifact IDs, hashes only when computed, source commit and provenance. Append scientific nulls and failures in research/negative_results.md.
7. **Claims:** update research/claim_ledger.yaml only when the relevant evidence supports the specified strength and class. A convincing citation to external evidence is not a validation of ARC-PAIN's own causal mechanism.
8. **Audit:** perform static repository validation, numerical regression tests, citation consistency and independent review. Status is defined in research/quality_manifest.yaml, not inferred from presence of files.
9. **Submission:** enforce docs/publication_release_checklist.md, current journal instructions, authorship/CRediT, conflicts, funder/AI disclosures, code and data availability and transparent limits.
10. **After feedback:** log decisions and deviations; preserve provenance and any negative results. Release a new version rather than silently rewriting reported artifacts.

Do not run human experiments because a publication plan asks for them; user preference and scientific necessity both prioritize published/secondary evidence and harmless numerical models.
