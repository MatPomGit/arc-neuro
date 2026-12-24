# T03 search access audit

Date: 2026-12-24. Status: PARTIAL; no formal search export.

Baseline commit: `a7a6e2f5827d72950f629c5c98f7ea66f1b57eaa`. Canonical search script blob: `8580a82967904e2df0d9f526c5ca207fdd8cddc5`.

The tracked search log has an empty searches list. The analysis tree contains README.md, pilot_extraction.csv and pubmed_search.py, but no complete search checkpoint.

## Positive control candidates

The preceding conversational audit reported the following DOI–PMID pairs. Raw source responses were not retained; independently verify these mappings before treating them as validated evidence.

| DOI | Reported PMID |
|---|---|
| 10.3390/jpm12050731 | 35629153 |
| 10.1109/TNSRE.2021.3097551 | 34280103 |
| 10.1186/s13034-022-00539-x | 36698168 |

Exact DOI lookup is not a test of broad/focused query recall. All three positive controls in search_sensitivity_set.yaml require checking against the actual exported corpus.

## Access limitations

Earlier conversational attempts reported DNS failure for E-utilities and internal errors for PubMed web and Europe PMC access. Raw error logs are unavailable in this checkpoint. No successful export, query counts or response checksums are available. Counts are UNAVAILABLE, not zero. No PRISMA counts or independent screening decisions may be inferred. Existing pilot extraction remains unchanged.


## Identifier and parser verification, 2026-12-24

A new targeted lookup of the three exact DOIs returned the public PubMed records. Cross-checking the DOI and PMID fields confirmed all three reported pairs: [R02-SEED-001](https://pubmed.ncbi.nlm.nih.gov/35629153/), [R02-SEED-002](https://pubmed.ncbi.nlm.nih.gov/34280103/), [R02-SEED-003](https://pubmed.ncbi.nlm.nih.gov/36698168/). These are indexed identifier checks (3/3), not evidence that the broad or focused protocol queries retrieved them. No raw API corpus was accessed, no inference about recall or eligibility is made, and no search counts are updated.

On PR #204 baseline `a5d4e6e1298709b47895e7a425369ddae4bcab5d`, the pilot parser was extended to record all three controls per variant and combined, distinguish retrieval of an exact pair from PMID-only and not retrieved, preserve ESearch warnings and translations, reject malformed counts and identifiers, detect inconsistent DOI–PMID pairs, and reject conflicting repeated PMID metadata rather than overwriting it. The original seed_found value is preserved for compatibility. Missing controls trigger a documented review of the query; failure is not proof of non-indexing. Eligibility stays NOT_PERFORMED.

Local synthetic/offline receipt: Python 3.12.16; `python -m unittest discover -s tests -p test_pubmed_search.py -v`: 13/13 PASS on source blob `fa8195b50a6bfe2eafc6fd99852e2531eb53c576`, tests blob `fead8c17f29ce35c26ecf3d39ab41675df517f63`. Includes mocked successful export with overlapping variants and checksum assertions, and incomplete EFetch preserving a FAILED manifest rather than a combined result. Fake records are testing fixtures, not a literature search. CI of the future commit and actual execution of the two protocol queries NOT_RUN. T03 remains BLOCKED pending corpus and independent screening; no change to T04–T06.
