# M03 morality and religiosity TODO (reviewed 2026-10-09)
Status: scoping review planned; historical targeted map is not systematic screening.
- [ ] P0: run dated reproducible database searches, deduplicate and screen. Acceptance criterion: PRISMA-ScR flow and exclusion log.
- [ ] P0: chart religious/secular agency, target culpability, culture and null results. Acceptance criterion: auditable evidence matrix.
- [ ] P1: confirm journal accepts review type; write source-verified synthesis. Acceptance criterion: completed review, not merely protocol.

## Full-text quality gate (2026-10-28; PR #27)

- [x] Identify original McKay (2011) and Laurin (2012) PDF versions and record SHA-256 fingerprints in [M03_NUMERICAL_PROVENANCE_AUDIT_2026-10-28.md](../MSC-PAIN-P01/all_pain_manuscripts/docs/M03_NUMERICAL_PROVENANCE_AUDIT_2026-10-28.md).
- [x] Distinguish McKay's second-party punishment from Laurin's third-party and state-punishment outcomes.
- [x] Flag **Laurin Study 4a**: published N=25 is incompatible with reported t(112). Do not silently adjust N/df or use as a quantitatively weighted effect pending corroboration.
- [x] Flag **McKay**: N=304 refers to all game participants, not necessarily the punishment-outcome analysis sample (player B).
- [ ] Resolve the Laurin 4a source inconsistency using authentic supplement, correction notice, data or author clarification; preserve unresolved status otherwise.
- [ ] Check Laurin 4a/4b item-level analyses (punishment-delegation scale alpha=.58), and independent replication/notice status.
- [x] Consolidated manuscript tests and isolated compilation passed in [CI PR #117](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828).
- [ ] Independently review the source matrix and outstanding discrepancies; software checks do not constitute scientific acceptance.
- [ ] Execute logged database-specific search and independent source-screening; do not mark PRISMA-ScR flow as complete.

**Paper eligibility remains conditional.** This is targeted full-text evaluation, not PRISMA-compliant search completion, author adjudication or a meta-analysis.


## Recent publisher-verified candidate evidence (2026-10-28)

- [x] Locate the published 2025 journal version of *Offloading punishment to karma*, DOI 10.1016/j.evolhumbehav.2025.106785; link OSF `w5x23` preprint lineage without double counting.
- [x] Add *Third-party punishment, vigilante justice, or karma?*, DOI 10.1016/j.jesp.2025.104761, to assess recipient culpability and differences between interpersonal/cosmic justice.
- [x] Register second-party versus third-party punishment and avoidable-punishment methodological counterexamples; retain the null implicit-prime **generosity** result as contextual, **not** a punishment replication.
- [x] P0: inspect author-hosted **published full texts** for C006–C007; chart six independently recruited samples with endpoint class, author-reported sample N, effect contrasts and null results in [fulltext_2025_study_units.csv](fulltext_2025_study_units.csv).
- [ ] P0: independently inspect C006/C007 supplementary data/code, preregistration versions and author-reported exclusion/subgroup denominators. Current chart is **provisional full-text extraction**, not reproduced analysis.
- [ ] P0: resolve new metadata anomaly in Zhou Study 1 Singapore age `M=37.29, SD=71.52` from source data or clarification, without silently editing it.
- [ ] P0: retain Zhou Study 2 pre-registered aggregate **p=.189** (null) and multilevel **p=.019** together; track their different analysis units.
- [ ] P0: perform protocol-defined source screening, recording explicit **PCC inclusion/exclusion** of contextual C008–C010; no automatic inclusion on the basis of relevance to theory.
- [ ] P0: check source notices/retractions and Laurin 4a unresolved `N=25` versus `t(112)`. No downstream quantitative use until adjudicated.
- [ ] P1: evaluate whether agency ontology (personal God vs impersonal karma), culpability, punisher role and sanction avoidability jointly define a genuinely new evidence map; if not, consolidate the contribution with M01.

Source audit: [M03_EXTERNAL_EVIDENCE_AND_GAPS_2026-10-28.md](../MSC-PAIN-P01/all_pain_manuscripts/docs/M03_EXTERNAL_EVIDENCE_AND_GAPS_2026-10-28.md). Status remains **targeted discovery, not systematic review**.

## Karma victim-helping full-text gate (2026-10-28)

- [x] Identify published C011 DOI `10.1177/01461672251313829`, online 2025/issue 2026; distinguish this from a separately indexed preprint.
- [x] Chart Studies 1–3, country samples and US believer analysis subsets, outcome types, main positive and null results in [karma_helping_2026_study_units.csv](karma_helping_2026_study_units.csv).
- [x] Flag original publisher source inconsistency: Study 2 Singapore N=413 in Table 2, N=208 in narrative; only 208 reconciles reported cross-study N=6049. Flag `SOURCE_N_TABLE_TEXT_CONFLICT`, no silent replacement.
- [ ] Reconcile Study 2 Singapore sample with data/code or publication correction; quantify denominator for each model.
- [ ] Retrieve and independently compare the three OSF preregistrations, data and supplement (not inspected), document post hoc changes.
- [ ] Independently adjudicate C011 and conduct systematic database search and PRISMA-ScR source flow before stating review outcomes.

## Innocent-victim appraisal candidate C012 (2026-10-28)

- [x] Full-text publisher extraction White & Willard 2024 DOI `10.1111/ajsp.12654`; separate recruited N=1416 from focal analytic N=831, preserving country-specific USA believer subset.
- [x] Chart victim responsibility, trait/impression ratings and null belief-by-frame interactions; preserve alternative order/vignette confounding.
- [ ] Obtain data/analysis source to verify focal N, preregistration and whether participants overlap across White–Willard 2024 and 2026 studies.
- [ ] Formal PCC adjudication and publication-level dependence map for C006, C007, C011, C012; no pooled effect across punishment, judgment and helping.

## New mechanistic discrimination and source data integrity (2026-10-28)

- [x] Publisher-abstract verify C013 Goyal & Miller 2023 DOI 10.1002/ejsp.2933 (inevitable self-sanction and revenge; four studies, reported N=1114) and C014 Willard et al. 2020 DOI 10.1016/j.evolhumbehav.2020.07.001 (afterlife versus ancestral cues; two preregistered studies N=582/830).
- [x] Separate possible external delegation, anticipated **self**-punishment, norm activation, parochial giving, victim blaming and victim helping in [M03_COMPETING_MECHANISMS_2026-10-28.md](../MSC-PAIN-P01/all_pain_manuscripts/docs/M03_COMPETING_MECHANISMS_2026-10-28.md).
- [x] Preserve 5 audit findings in [source_discrepancy_ledger.csv](source_discrepancy_ledger.csv), including 3 **unresolved** original-source issues, 1 non-contradictory model-dependent result, and 1 reconciled recruited/analytic N distinction.
- [x] Add [validate_m03_evidence_map.py](../MSC-PAIN-P01/all_pain_manuscripts/scripts/validate_m03_evidence_map.py) and 8 synthetic-fixture unit tests, and wire cross-register validation into `make check` (historical test-execution status; consolidated CI PR #117 subsequently passed manuscript tests).
- [ ] Independently examine C013 and C014 full texts, preregistration, sample-level nulls and overlap before PCC eligibility decision.
- [ ] Run exact-HEAD tests on an authorized complete repository checkout and then release a PR slot; structural checks alone cannot authorize merge.

Current acceptance: [ROADMAP](ROADMAP.md). Existing targeted full-text extraction is reused; formal search and screening logs remain incomplete.
