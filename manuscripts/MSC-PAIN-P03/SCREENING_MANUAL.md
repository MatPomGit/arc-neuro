# M03 screening and charting manual (operational draft)

**Status:** prospective data contract; no database search, screening, extraction or PRISMA counts are asserted by this document. The governing protocol remains `protocol.yaml` (0.1-draft, not externally registered). Any protocol freeze or material change must be recorded prospectively.

## PCC and unit of analysis

- **Population:** human participants or human-directed moral judgments/behaviour represented in empirical research; record sample and culture, without assuming cross-cultural generalizability.
- **Concept:** the association or manipulation of religious/supernatural agency, moral conviction or norm content with punitive enforcement, offender accountability, victim assistance, or costs to innocent targets.
- **Context:** experimental, observational, survey or field settings where the religious or moral variable and at least one outcome are identifiable. A nonreligious comparator is informative but not mandatory.
- **Unit:** one source record during deduplication, one eligible report during full-text charting. Multiple reports for the same study must receive distinct record IDs and a shared study ID to avoid double counting.

## Prospective eligibility decisions

Include primary empirical studies with identifiable human samples, operationalized moral/religious predictors or manipulations, and at least one target-specific punitive, accountability, helping or collateral-harm outcome. The full text must allow substantive extraction for charting; inaccessible texts remain **awaiting_access**, not automatically excluded. Record purely theoretical pieces, narrative reviews and commentaries as citation-chaining leads, not eligible primary studies. Exclude studies on generic religiosity without an identifiable moral target/outcome, unrelated clinical or neurological constructs, and nonhuman-only experiments. Never infer what an abstract fails to disclose.

Use `stage` = `title_abstract` or `full_text`; `decision` = `include`, `exclude`, `uncertain`, or `awaiting_access`. Exclusion must name one `reason_code` among `wrong_population`, `wrong_concept`, `wrong_outcome`, `nonprimary_report`, `nonempirical`, `duplicate`, `other`; explain `other` in notes. Do not create a full-text include entry without confirming the complete document was read. For full-text inclusion, set `full_text_access=yes`. Preserve superseded decisions in version control; reconciliation requires an explicit second decision and review note, not silent overwriting.

## Acquisition and search provenance

Before execution, record database, interface, complete literal Boolean expression, fields, date/time and filters. Keep each exported record file unchanged, with SHA-256 and operator noted in `search_log.csv`. Only report `returned_count` from the actual interface/export. Use stable IDs `DBYYYYMMDD-NNNN` where possible. Deduplicate using normalized DOI first, followed by verified title/year/author inspection; preserve a crosswalk for all merged search IDs. Do not consider matching titles alone conclusive. Citation chaining is a separate search channel with date and provenance.

## Charting and bias-sensitive distinctions

Enter only adjudicated eligible full-text reports in `charting_schema.csv`. Preserve the difference between **delegating justice to a deity**, **endorsing human punishment**, **helping victims** and **harming innocent outsiders**. Chart culpability and target role separately. Distinguish measured religiosity from assigned framing, punitive attitudes from actual behaviour, within-person contrasts from between-person contrasts, and cross-sectional association from causal manipulation. Add textual limits and source page for each substantive extracted claim. Ineligible records must not appear as empirical evidence.

## Minimum audit sequence

1. Version the exact database-specific queries and immutable exports.
2. Import unique records, log duplicates and audit the deduplication crosswalk.
3. Independently inspect title/abstract decisions and unresolved records.
4. Retrieve full text; record exclusion reason at the full-text stage.
5. Double-check charting of agency, culpability, target, design and null results.
6. Derive PRISMA-ScR flow solely from raw records and decisions; reconcile counts against exports.
7. Perform source-to-claim verification before drafting any completed evidence synthesis.

**Current gate:** NOT RUN. Empty CSV templates must never produce flow totals of zero presented as observed results. Without actual source screening the M03 contribution remains prospective, and journal suitability remains unconfirmed.
