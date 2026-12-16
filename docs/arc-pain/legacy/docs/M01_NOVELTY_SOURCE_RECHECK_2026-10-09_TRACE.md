# Wyszukiwanie, dostęp i kontrola techniczna

Część 2 z 2: [dokument główny](M01_NOVELTY_SOURCE_RECHECK_2026-10-09.md). Zachowano oryginalną treść tej części.

## Search and access record

Executed on 2026-10-09 UTC: 20 targeted web-discovery queries, exact strings in [query log](../../../../manuscripts/MSC-PAIN-P01/NOVELTY_SEARCH_2026-10-09.csv). Search engines were general web retrieval systems; official publisher, author-hosted text and institutional/index records were prioritized. No database export, complete hit count, deduplication, dual screening or language-complete search was performed. Direct opening/finding of source pages supplemented the queries; a reproducible query list is not a reproducible systematic search.

The [27-row current source recheck](../../../../manuscripts/MSC-PAIN-P01/SOURCE_RECHECK_2026-10-09.csv) covers the historical 25-source set plus two newly cited works. One historical source is excluded: **26 works are currently cited**. “Not revalidated this pass” preserves the historical inspection level and records failed substantive retrieval; it is not a negative finding about the publication. Access failures included publisher restrictions, bot checks and incomplete index-page rendering. Several previously accessible PMC articles could not be reread in this pass. Full-text labels in the earlier ledger must not be mistaken for fresh validation here.

Chen, Sun and Yu's 2024 historical corpus study of effort/efficiency/morality was inspected as contextual material but not added to the manuscript: aggregate semantic and time-series results do not establish an individual SSD transition. Bastian et al. 2011 and Nelissen 2012 were identified as further atonement/signaling candidates; substantive full-text retrieval was insufficient for an additional manuscript claim. No comprehensive latest-literature coverage or exhaustive correction/retraction sweep is claimed. New citations retain `retraction_check=not_checked`.

Shared bibliography: **51 entries**, 27 with metadata recorded verified and 24 pending. Verification provenance and notice states remain separate in [citation ledger](../research/citation_verification.csv). The [13-row claim map](../../../../manuscripts/MSC-PAIN-P01/claim_evidence_matrix.csv) adds the atonement comparator. Literature audit metadata are cross-linked from the claim and evidence registries, separately from the synthetic evidence array; no external finding is relabeled as ARC-PAIN data.

## Remaining gates and next work package

**Next work package:** obtain the remaining full texts, verify author-proof passages against final versions, and perform an independent human assessment focused on the four discriminant requirements above. Then decide whether a separate conceptual paper survives or should be consolidated. Notice checks, complete revised-PDF inspection and final author/journal disclosure approval remain open. The draft M01 protocol has no frozen commit or external registration; its rival/no-go wording was updated and this consequential decision recorded in the revision PR.

At least **two further review/revision iterations** are likely before a defensible submission package: independent scientific source/novelty review and author/editorial/PDF closure. A major redundancy finding would change the scope; no fixed iteration count or acceptance is promised. For this research repository, technical production of a PDF and scientific readiness are separate gates. Merging these draft corrections is not submission approval.

Validation: `make check` and PR LaTeX CI are the technical gates. The merge record in the PR supplies the definitive check results for this revision; earlier 38-page build/visual checks do not validate this new PDF. Automated checks do not validate psychological constructs or literature completeness.

## Technical validation record

On manuscript source SHA `c22f1cd754738383ea17c7657e11bb4f63b6144f`, [LaTeX CI 37927319433](https://github.com/MatPomGit/arc-pain/actions/runs/37927319433) and research-quality CI passed. PDF artifact `11615005489` has 39 pages; the final LaTeX pass contains no unresolved citations/references or overfull-box warnings. A pre-existing APA7 affiliation-command deprecation remains. An AI-assisted contact-sheet review covered all 39 pages; enlarged pages 7, 33, 36 and 39 showed no visible clipping or overlap. Text extraction found both added citations and no `??` markers. Local `make check` passed 20 tests and the other required checks; local PDF compilation lacked `apa7.cls`, so compilation evidence comes from CI. No scientific gate was upgraded.
