# M01: scientific and submission-readiness record

**Date:** 2026-10-09. **Revision:** follow-up source recheck and comparative-framework reframing. Historical source audit and PDF checks below refer to earlier revisions. **Scientific category:** integrative nonempirical psychological theory. **Draft status:** full argument drafted, pending external source audit, independent novelty assessment and final author verification. **Target:** *New Ideas in Psychology*; backup *Theory & Psychology*. No journal submission.

## Substantive content

- [x] Title, author/affiliation draft metadata, structured English abstract and keywords in `main.tex`.
- [x] Introduction with nearest prior (generalized compensation), self/other distinction, explicit novelty limitation.
- [x] Literature integration (self-blame, immanent/ultimate justice, victim compassion, restoration, harm avoidance and effort paradox).
- [x] Four candidate content domains specified: SSD, MH, ISN and OSI; their empirical independence is unvalidated.
- [x] Formal conditional graph plus editable schematic in `figures/conditional_paths.tex`.
- [x] Counterfactual fair low-harm feasibility criterion for classifying OSI.
- [x] Eight rival-discriminating propositions (P1-P8), seven conceptual stress-test cases, and additional noncircular construct and SSD-by-compensation comparison tables.
- [x] Nonempirical theory-development method, discussion, limitations and conclusion.
- [x] Eight question-led SciSpace searches documented in [docs/M01_SCISPACE_LITERATURE_2026-10-08.md](../../docs/arc-pain/legacy/docs/M01_SCISPACE_LITERATURE_2026-10-08.md).
- [x] All 26 currently cited M01 references have bibliographic metadata entered as verified; the follow-up adds two guilt-related self-punishment sources and excludes Twardawski from current citations. The historical snapshot had 25 references; a 25-row source-to-claim audit classifies the actual inspection level from bibliography only through open full text. Bastian 2014 correction considered, along with Qi et al. 2020. The other correction/retraction searches and independent full-text audit remain open.
- [x] Thirteen claim-to-source/claim-to-hypothesis tracking rows in `claim_evidence_matrix.csv`.
- [x] Historical citation-level claim-boundary audit completed for the then-cited 25 works, with full-text versus abstract-only evidence categories documented in [SOURCE_CLAIM_AUDIT_2026-10-09.csv](SOURCE_CLAIM_AUDIT_2026-10-09.csv).
- [ ] Exhaustive independent **full-text** source-to-claim validation and correction/retraction audit for all 26 currently cited references.
- [x] Internal adversarial novelty critique recorded in [PEER_REVIEW_PREP.md](PEER_REVIEW_PREP.md), including victim entitlement and generalized compensation rivals.
- [x] Second-pass critical literature desk assessment (AI-assisted, not human peer review) documented in [M01_NOVELTY_DESK_ASSESSMENT_2026-10-09.md](../../docs/arc-pain/legacy/docs/M01_NOVELTY_DESK_ASSESSMENT_2026-10-09.md); new competitor Celniker et al. 2023 integrated.
- [x] Follow-up [novelty/source recheck](../../docs/arc-pain/legacy/docs/M01_NOVELTY_SOURCE_RECHECK_2026-10-09.md) corrects Wang first-party coverage, acknowledges prior self-deservingness and atonement, and splits compassion results. The [27-row recheck](SOURCE_RECHECK_2026-10-09.csv) includes one excluded source; not every article was retrieved in full.
- [ ] Independent external human scholarly novelty review remains required.
- [x] Internal methodological revisions for circularity, fairness ambiguity, causal identification and sensitivity documented in [responses](REVIEW_RESPONSE_R1_R7.md).
- [ ] Independent scholarly assessment of construct circularity, fairness and cross-cultural validity.
- [x] Official Elsevier journal scope confirmed; previous 37-page PDF visually spot-checked on title/table/figure pages. [EDITORIAL_PREFLIGHT_2026-10-09.md](EDITORIAL_PREFLIGHT_2026-10-09.md).
- [ ] Confirm final journal-specific formatting, figure/table and anonymization guidance; the live author guide was not accessible to automated inspection.
- [x] Draft AI-use and no-original-data statements inserted before references; explanatory-figure caption now discloses AI assistance.
- [ ] Final human author approval of wording, source claims, funding, acknowledgments, affiliation, CRediT contributions, conflicts and AI disclosure.

## Numerical and ethical boundaries

This manuscript includes no original participant study, estimated effect, simulation-generated behavioral result, metaanalysis, systematic review, clinical diagnosis, or external preregistration. All case descriptions are `conceptual`. In particular, the five-experiment (N=1107), six-study (N=2152) and seventeen-experiment (N=9676) totals refer to existing publications, **not** ARC-PAIN data.

Reviewers should demand that a newly proposed SSD construct predict something that generalized compensation, immanent justice, retribution and effort valuation do not. Absent that contribution, the stand-alone manuscript should be reframed or consolidated.

## Technical and editorial quality gates

- [x] Python/GitHub structural audit validates LaTeX citation keys and repository research metadata.
- [x] Earlier M01 revision compiled to 38-page PDF by [LaTeX CI run 37886386999](https://github.com/MatPomGit/arc-pain/actions/runs/37886386999); all workflow steps passed on source SHA 343338f29b938d813f6252a8b568e848dcb20eef.
- [x] Selected earlier-revision PDF pages (1, 30, 32, 33, 37 and 38) were rendered for layout review; actual figure on page 38 and declaration on page 30 were inspected. PDF text extraction found references and no obvious unresolved `??` markers.
- [ ] Comprehensive independent page-by-page human proof and final bibliographic reference content check.
- [ ] All APA7 bibliographic formatting and PDF cross-references manually inspected.
- [ ] No unresolved compilation warnings relevant to missing citations, labels or line overflow.
- [ ] Independent editorial suitability decision from target venue (not requested).

**Remaining publication gate:** Scientific source checking and independent theory novelty assessment take precedence over a technically successful PDF build.

The follow-up revision compiled successfully to **39 pages** on source SHA `c22f1cd754738383ea17c7657e11bb4f63b6144f`: [LaTeX CI 37927319433](https://github.com/MatPomGit/arc-pain/actions/runs/37927319433), artifact `11615005489`. The final LaTeX pass had no unresolved citation/reference or overfull-box warnings; the pre-existing APA7 affiliation-command deprecation remains for editorial cleanup. All 39 pages were rendered in contact sheets; detailed views of the new background on page 7, references on page 33, Table 2 on page 36 and Figure 1 on page 39 showed no visible clipping or overlap. Extracted text had no `??` markers and contained both new citations. This is an AI-assisted layout review, not complete independent human proof.

Local `make check` passed all 20 unit tests, governance/citation contracts, deterministic baselines and source checks. GitHub research-quality CI passed on the same source SHA. The local LaTeX attempt stopped because `apa7.cls` is not installed; the CI build supplies compilation evidence. Scientific and final author gates remain open.

## Current technical evidence (2026-12-05)

[CI PR #117](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) passed manuscript tests and isolated LaTeX compilation on the consolidated HEAD and merge. Historical page counts and page-specific inspections above refer to their recorded revisions, not the current committed PDF. Independent novelty, complete source-to-claim verification, final author review and current release PDF inspection remain open. See [ROADMAP](article.yaml) and [PROGRAM](../../docs/arc-pain/PROGRAM.md).

## Navigation

- [Manuscript entrypoint](main.tex)
- [Publisher/source discovery audit](../../docs/arc-pain/legacy/docs/M01_SCISPACE_LITERATURE_2026-10-08.md)
- [Claim-by-claim traceability](claim_evidence_matrix.csv)
- [Point-by-point response R1–R7](REVIEW_RESPONSE_R1_R7.md)
- [Protocol, explicitly draft](protocol.yaml)
- [Legacy P01–P06 evidence state](../../docs/arc-pain/legacy/PROJECT_STATE.yaml)
- [Journal-target decision](../../docs/arc-pain/legacy/docs/JOURNAL_TARGETS_2026-10-08.md)

## T01.3: updated novelty assessment (2026-12-05)

[Comparative desk audit](../../docs/arc-pain/legacy/docs/M01_NOVELTY_SOURCE_RECHECK_2026-12-05.md) identifies achievement-value protection, perceived difficulty and target moral-character appraisal as additional material rivals. Recommendation REVISE / DEFER; independent scholarly assessment remains required. Historical counts and earlier source-inspection levels above are unchanged. Five additional references are now integrated into the LaTeX draft and shared bibliography (Kim, Ruttan, Koo, Yu, Cimino); the scope of source inspection is recorded in the citation ledger. Full-text and notice checks remain open for the appropriate sources. No submission readiness granted.


## Decyzja audytu 2026-12-13

Decyzja zakresowa: preferować porównawczy artykuł teoretyczny/taksonomię zamiast zgłaszać SSD–MH–ISN–OSI jako nowy mechanizm przyczynowy. Zachować rozdzielenie osobistej moralnej stosowności kosztu, wymogu wysiłku, normatywnej preskrypcji i niezależnie kodowanego wyboru dodatkowego kosztu. Rdzeń porównania: model znanych mechanizmów (kompensacja, ochrona wartości osiągnięcia, sprawiedliwość, trudność/kontrolowalność, wina, ogólna sztywność norm) versus rozszerzenie o SSD i ISN mierzone niezależnie od OSI. Kluczowy kontrprzykład: identyczny cel, korzyść, sprawiedliwość, reputacja i brak winy, ale dostępna alternatywa bez dodatkowego kosztu; jeśli różnica wynika wyłącznie z rywali lub normę zdefiniowano przez wybór, odrzucić dodatkowy konstrukt. Nie dodawać własnego eksperymentu do tego artykułu teoretycznego. P02/P07/P08/P09 mogą testować wybrane odrębne kontrasty, nie dowodzą całego łańcucha. GO dla pracy nad porównawczą taksonomią, REVISE/DEFER dla roszczenia o odrębnym mechanizmie i publikacji; niezależna recenzja i pełnotekstowy audyt pozostają wymagane. Jeśli taksonomia nie wnosi samodzielnej wartości porządkującej, skonsolidować, zamiast wymuszać nowy konstrukt.

## Revision 0.1.0 | 2026-12-15

- Comparative taxonomy implemented in the manuscript: seven action modes; separate evaluator, chooser and recipient; recorded reference arrangement and evidence class; three-valued fairness-sensitive classification. The illustrative decision is hypothetical.
- Four targeted full-text section rechecks and one indexed-abstract check integrated into the existing claim-evidence matrix; this is not exhaustive full-text or correction clearance.
- Prospective base-versus-augmented predictive comparison specified without fitting models; descriptive coding, prediction and causal identification remain separate.
- Eight propositions and seven named cases retained. No participant data, new research protocol, independent novelty endorsement, instrument validation, causal conclusion, recruitment, or journal submission.
- Remaining scientific work: independent review of taxonomy and of rival-construct separation, complete source and corrigendum audit, and final author review. PDF/CI acceptance for this revision must refer to the exact revision, not the historical PR #117.
