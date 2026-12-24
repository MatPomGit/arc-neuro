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

## Real PubMed positive-control request (2026-12-24)

Used the current script's QUERIES, request, search_result, parse_records and seed_controls functions from blob `fa8195b50a6bfe2eafc6fd99852e2531eb53c576` (local copy had one additional trailing newline only). NCBI ESearch returned successfully for each identifier-limited query. Restriction UID was `(35629153[uid] OR 34280103[uid] OR 36698168[uid])`; database pubmed, retmode=json, retmax=3. For each of broad and focused, the request was `(<unchanged QUERIES[variant]>) AND (<UID restriction>)`. These are bounded checks, not searches of the whole database.

| Request | Count | Returned PMIDs | SHA-256 of raw response bytes |
|---|---:|---|---|
| UID restriction only | 3 | 36698168, 35629153, 34280103 | `91a1f70091c09f0171068bee62f2d8cc395bcd52e5ac2a481b2c21a927f4bdc3` |
| broad AND UID restriction | 3 | same three | `d61301dafa4f89d473ccaea5da78dd7d95cc6a0c506576960bc84782f5c7c2ae` |
| focused AND UID restriction | 3 | same three | `5332545bcd92e36a8d65071d997adb5628fa7e007ac8b158c95f87ed86482d4c` |

No warninglist in any of these responses; querytranslation contained Title/Abstract, MeSH and the specified UID restriction. EFetch (retmode=xml, id=35629153,34280103,36698168) parsed the three records; seed_controls returned RETRIEVED_PAIR for all 3. Raw EFetch SHA-256 `01582626db84ed04dd224f1c41dcf5f7415081572aa9ad95c00fda452dc5f709`. Raw XML includes third-party abstracts and is not copied into the repository. No positive seed was missed under this bounded test. This supports syntax and known-item sensitivity, not overall recall, complete export, study eligibility or PRISMA counts. Unrestricted broad/focused runs, combined corpus and formal screening remain NOT_RUN. T03 BLOCKED pending reproducible full corpus and independent assessment.

[CI 51503520520](https://github.com/MatPomGit/arc-neuro/actions/runs/51503520520): exact previous HEAD `ed569df68ed468d6502150861320bcb8f70761f1`, job 159167577740; merge test `e99729a367027360be9e90a9455f9da83af54e47`, job 159167577477. Both logs 13/13 R02 tests and PDF PASS.

## Unrestricted PubMed pilot (2026-12-24)

The unchanged script (Git blob `fa8195b50a6bfe2eafc6fd99852e2531eb53c576`) ran against NCBI E-utilities from 2026-12-24T09:27:45.041050+00:00 to 2026-12-24T09:28:48.600042+00:00. A memory-backed output sink was required by the read-only filesystem; network requests, parsing, completeness checks and merging were the original script's actual functions. [Receipt](pubmed_pilot_2026-12-24.json) retains exact queries, query translations, ordered PMIDs, observed SHA-256 values and the manifest; [search log](../search_log.yaml) records both searches.

| Variant | ESearch count | EFetch records | Positive DOI–PMID pairs |
|---|---:|---:|---:|
| broad | 162 | 162 | 3/3 |
| focused | 102 | 102 | 3/3 |
| deduplicated union | 162 | 162 | 3/3 |

Focused is an exact subset of broad (102 overlap, 60 broad-only, 0 focused-only). There were no conflicting repeated PMID metadata; six union records lacked a DOI, so retain PMID as the primary key. ESearch reported an adjusted maximum of 9999, with no ignored or missing quoted phrases; returned identifier lists matched the counts and every EFetch batch matched its requested IDs. Raw XML (including abstracts) and extracted title CSVs were held in memory only, not committed; their observed checksums, unlike the retained PMID lists, do not establish persistent availability. No automatic exclusion by DOI, no study-level deduplication, and no eligibility decisions. Historical 828-record counts remain unverified. Other databases and independent screening remain unverified; T03 remains BLOCKED.
