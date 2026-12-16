# M03 external evidence update: karma, target culpability, and punishment role (2026-10-28)

**Research status:** targeted semantic discovery and publisher/PubMed verification, with **published-version full-text extraction now complete for C006 and C007 only** (see `docs/M03_2025_FULLTEXT_AUDIT_2026-10-28.md` and `protocols/M03/fulltext_2025_study_units.csv`). **NOT** a comprehensive database search, protocol-governed screening, supplementary/preregistration audit, PRISMA-ScR evidence count or empirical contribution of ARC-PAIN. This document remains a candidate evidence triage. Preserve `protocols/M03/protocol.yaml` and the existing manuscript ownership.

## Sources independently checked against publisher or PubMed records

| ID | Version of record / DOI | Publisher-supported design/outcome | M03 interpretation and eligibility risk |
|---|---|---|---|
| C006 | Zhou, Baimel & White (2025), *Evolution and Human Behavior* 46(6), 106785; [10.1016/j.evolhumbehav.2025.106785](https://doi.org/10.1016/j.evolhumbehav.2025.106785) | Authors report **two preregistered experiments**. The first, **N=1603**, used US and Singapore adults to examine primed karma and decisions in a third-party punishment game; a subtler karma prime reportedly replicated the effect in the second. | Direct extension of supernatural delegation to **impersonal karma**, not a study of a personal deity. Publication is **Offloading punishment to karma**. Earlier PsyArXiv/OSF preprint `10.31234/osf.io/w5x23` and version `.../w5x23_v2` belong to the *same publication lineage* and **must not be counted as independent studies**. Source: https://www.sciencedirect.com/science/article/pii/S1090513825001345 |
| C007 | White & Van de Vondervoort (2025), *Journal of Experimental Social Psychology* 119, 104761; [10.1016/j.jesp.2025.104761](https://doi.org/10.1016/j.jesp.2025.104761) | Three preregistered studies, **combined N=3430**. Moral history affected judgments of interpersonal punishment and supernatural outcomes; third-party punishment was evaluated more negatively than reprimands/supernatural punishments in some conditions. | Directly addresses **culpability**, human versus cosmic justice and **appropriateness judgments**, but not automatically actual costly human punishment. Source: https://www.sciencedirect.com/science/article/pii/S0022103125000423 |
| C008 | Kriss, Weber & Xiao (2016), *Journal of Economic Behavior & Organization* 128, 159–177; [10.1016/j.jebo.2016.05.017](https://doi.org/10.1016/j.jebo.2016.05.017) | Experimental comparison found second-party punishment more persistent, whereas third parties sometimes avoided occasions to punish despite stated willingness. | Methodological counterexample to treating McKay's **second-party** and Laurin's **third-party** outcomes as interchangeable. No religious predictor reported in abstract, so may be **contextual only** under M03 PCC. Source: https://www.sciencedirect.com/science/article/pii/S0167268116300968 |
| C009 | Billingsley, Gomes & McCullough (2018), *Royal Society Open Science* 5, 170238, registered report; [10.1098/rsos.170238](https://doi.org/10.1098/rsos.170238) | Two experiments with evidence favoring a **null implicit religious-prime effect** on Dictator Game transfers; small explicit priming effects among religious participants in some analyses; meta-analysis of generosity literature. | **Outcome is generosity, NOT punishment**. Use only as contextual warning about cross-task generalization and priming robustness; likely **not eligible** as a primary punishment-outcome study. Source: https://pubmed.ncbi.nlm.nih.gov/30224974/ |
| C010 | Mitsuishi & Kawamura (2025), *Journal of Experimental Social Psychology* 116, 104695; [10.1016/j.jesp.2024.104695](https://doi.org/10.1016/j.jesp.2024.104695) | Experiment addresses opportunity to **avoid** an otherwise compulsory third-party punishment decision. | Potential baseline for selection into punishment; no religious predictor in publisher abstract, **contextual only until PCC assessed**. Source: https://www.sciencedirect.com/science/article/pii/S0022103124001082 |

The initial numbers came from journal abstracts; **C006/C007 have now been charted from author-hosted publisher PDFs**. They remain *author-reported final samples*, not independently reproduced participant counts. Their results and adverse/null comparisons are in the full-text audit and six-unit chart. C008-C010 remain abstract/contextual. No pooled estimate or study-level weights have been inferred.

## Mechanistic implications: hypotheses, not established ARC-PAIN effects

**H-M03-01 (norm salience vs delegated sanction):** Human enforcement after a moral violation can rise with activated norm salience and fall with attribution of sanction to an external supernatural agency. Predict competing directions, not a simple religiosity main effect. McKay (2011) and Laurin (2012) have different punishment roles and manipulation types, preventing direct effect pooling.

**H-M03-02 (deity-independent delegation):** If supernatural delegation is the operative cause, belief in **impersonal karmic justice** may have similar directional consequences to belief in interventionist divine control, conditional on the *perceived certainty of external sanction* rather than religious identity alone. This is a cross-study conjecture; Zhou et al. (2025) is relevant but does not independently establish equal mechanisms. Testable contrast: explicit supernatural-delegation cue versus general moral/religious cue at matched salience and baseline punishment motivation.

**H-M03-03 (punisher role and avoidability):** The magnitude and even direction of a cue-to-sanction association may differ by (a) directly harmed second party versus uninvolved third party, (b) compulsory sanction decisions versus avoidable decision opportunities and (c) actual monetary penalty versus hypothetical attitude. Kriss et al. (2016) and Mitsuishi & Kawamura (2025) motivate this heterogeneity but do not test religious delegation.

**H-M03-04 (target moral history):** Apparent willingness to punish depends on whether the person experiencing harm is a culpable violator versus an innocent third party. Do not equate social approval of harm to a culpable wrongdoer with compassion/harm outcomes for an innocent person; White & Van de Vondervoort (2025) supplies candidate evidence on judgment formation, not proof about helping behaviour.

## Priority charting and falsification requirements

1. Full texts of **C006 and C007** have been read and study/sample N, comparator, behavioral versus judgmental outcome, culture and main-text null effects provisionally charted. **Next:** independently inspect OSF datasets, preregistrations, supplemental sub-study analyses, and notice/correction status before adjudicating eligibility and confirming analyzable denominators.
2. Independently screen **C008 and C010** for methodological context under the existing PCC, but do **not** force eligible status without a religious/moral target variable consistent with `protocol.yaml`.
3. Preserve C009 as **outcome-external counterevidence**, not as a replication failure of McKay's punishment experiment. A Dictator Game transfer is not a sanction and cannot falsify a punishment-specific effect by itself.
4. Deduplicate by report DOI plus preprint lineage, then distinct constituent study ID; never add **N=1603 + 3430** as if these were one independent sample or an estimate of the entire M03 corpus.
5. Log exact database searches with queries, timestamps, exports and SHA-256 *only when executed*. The current SciSpace semantic-discovery/targeted publisher source checks were **not** a protocol-defined database search and supply **no PRISMA counts**.
6. Retain the unresolved Laurin study 4a inconsistency `N=25` versus `t(112)`; secondary cross-site PDF matches do not resolve primary data quality.

## Source status and next scientific decision

- **Source identity/abstract:** publisher/PubMed checked for C006–C010.
- **Full texts and numerical results:** C006/C007 author-hosted publisher versions independently extracted and adverse/null comparisons logged; C008–C010 full texts and supplemental details remain NOT charted.
- **Screening:** NOT RUN in protocol-governed database-search workflow.
- **Publication readiness:** NOT ESTABLISHED.

**Potential contribution to M03:** an evidence map organized by (1) punitive-agent ontology (personal divine agent / impersonal karma / human institution), (2) moral culpability, (3) punisher role, (4) sanction choice/avoidability and (5) outcome class. This proposed mapping is useful only if systematic charting confirms enough eligible independent research; otherwise consolidate it into M01 and do not claim a separate M03 article.


## Dalsze części dokumentu

- [Wyniki audytów pełnych tekstów i rozbieżności](M03_EXTERNAL_EVIDENCE_AND_GAPS_2026-10-28_FULLTEXT.md)
