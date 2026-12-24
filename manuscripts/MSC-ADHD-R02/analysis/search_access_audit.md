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
