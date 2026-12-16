# ARC-PAIN data management plan

Status: policy established, no new human-participant acquisition approved or planned.

## Types and provenance
1. Scientific knowledge: DOI, abstracts, bibliographic metadata and permissible article-level derived coding (may carry third-party copyright restrictions).
2. Research protocols: dated YAML, inclusion/exclusion rules, model parameters, pseudocode, negative controls and freeze identifiers.
3. Synthetic data: model-generated choice traces, policy action matrices, random seeds and derived tables. These are not human observations.
4. Secondary extracted published study data: effect estimates, sample sizes, covariance or assumptions, comparison arm, time point and exact source reference; extraction **not performed yet** for M04.
5. Potential future restricted data: human research data and personally identifying correspondence. Not to be stored in the Git repository; require prior approvals and secure data agreement.

## Traceable unit
Use an evidence ID from research/evidence_registry.yaml. Record origin, full generating command, source commit, seed, parameter manifest, dataset source or DOI, extraction version and SHA-256 of immutable artifact. Record whether a result is exploratory or frozen confirmatory. Missing provenance fields remain null rather than invented.

## Storage and retention
Commit source code, protocols, small anonymous derived datasets, data dictionaries, and permissible aggregate statistics. Do not commit copyright-protected full-text PDFs, unlicensed bulk downloads, private emails, real participant records, secrets, tokens or personally identifying material. Use access-controlled institutional storage for restricted/raw material; record actual location and recovery procedures when one exists. Do not invent an archive location or a retention deadline: apply institutional agreements and applicable law.

## Integrity and change control
Store primary source exports as read-only originals. Derive cleaned/encoded copies with scripts; annotate missingness and exclusions. Track all transformations and software revisions. Checksums are necessary but not sufficient to prove the scientific meaning of source records. On publication, produce an archive/release manifest with file path, SHA-256, code SHA, license status and permitted use. Redact sensitive paths, credentials and personal identifiers.

## Reuse and sharing
Verify terms for included published literature. Share only permitted metadata, independent annotations, analysis scripts and appropriately licensed synthetic data. Explain any access restrictions honestly in each submission. Do not claim FAIR compliance merely because metadata is in Git.

## Future ethics gate
If the study later adds participants or sensitive interviews, suspend collection pending an appropriate institutional ethics determination, privacy impact assessment, information sheet, consent procedure and separated identity keys. Modeling negative outcomes does not justify exposing participants to suffering.
