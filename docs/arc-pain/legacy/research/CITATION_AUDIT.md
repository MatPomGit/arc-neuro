# Citation and source-claim verification procedure

**Current snapshot, 2026-10-09:** 51 shared bibliography entries: 27 have metadata recorded as verified and 24 remain pending. M01 currently cites 26 works; metadata checks do not imply full-text or correction/retraction validation. Consult `citation_verification.csv`, the historical M01 source audit and `manuscripts/01_core_model/SOURCE_RECHECK_2026-10-09.csv` for inspection levels and limitations. The initial 2026-10-08 snapshot had 39 pending entries; it is historical, not the current status. This ledger remains a work queue, not a literature quality endorsement.

For each `citation_key`:

1. Resolve `doi_as_recorded` at the publisher's official page or an authoritative metadata registry. Compare exact author list, article title, publication year, journal, volume, page/eLocator and DOI. Check preprint versus peer-reviewed status.
2. Check retractions, expressions of concern, corrigenda, and study limitations at the time of the check.
3. Read the relevant methods/results passage rather than relying on abstract language or repeated secondary quotations. Record whether the study is a causal experiment, observational cross-section, review, meta-analysis or model. Check sample, population, outcome and uncertainty when reporting statistics.
4. Link the supported manuscript claim(s), source page/table or section and the exact corrected citation. An authentic publication can still be irrelevant to the statement for which it is cited.
5. Record verification date, authoritative URL(s), and remaining ambiguities in `notes`. Set `metadata_verification=verified` only after step 1; keep separate `retraction_check` and `claim_support_check` statuses until steps 2 and 3 are complete.

Allowed categorical values:
- metadata_verification: `pending_external_check`, `verified`, `correction_required`.
- retraction_check: `not_checked`, `checked_no_notice_as_of_date`, `notice_found`.
- claim_support_check: `not_checked`, `supports_specific_claim`, `background_only`, `needs_rewrite`.

**Submission gate:** every manuscript's material empirical claim needs a source with verified metadata and an explicit claim-support check. A successful LaTeX compilation and the existence of a DOI do not satisfy this requirement. Retraction status and journal policies must be rechecked near submission.

Do not copy third-party copyrighted PDFs into the repository. Record permissible bibliographic metadata and short independent critical notes, with the original publisher URL. Do not fabricate verification timestamps or studies.
