# ARC-PAIN: literature discovery log and systematic-review upgrade protocol

**Search date:** 2026-10-08 (Europe/Warsaw).  
**Discovery interface:** SciSpace semantic paper search, followed by targeted verification with PubMed, PubMed Central, primary journal pages and DOI records.  
**Search type:** targeted research mapping. **NOT** a completed, reproducible database-wide systematic search.

## 1. Exact natural-language discovery questions submitted to SciSpace

### First-pass questions
1. Which theoretical and empirical findings distinguish self-punishment, deservingness of suffering, self-verification, moralized suffering and the endorsement of suffering imposed on others, and what counterevidence or neglected moderators challenge an overarching pathway?
2. What do systematic reviews and empirical studies reveal about intolerance of uncertainty, fear of future happiness, defensive pessimism, self-handicapping and choosing predictable suffering, especially paradoxical or opposite effects?
3. What research distinguishes punitive versus compassionate moral conviction, moralized suffering, deservingness beliefs, religious coping, scrupulosity, religiosity and aggression or prosociality, especially meta-analyses and surprising moderators?
4. How do studies of belief correction, psychological reactance, identity-protective cognition, moral conviction, emotion and aggression distinguish fact updating from attitude change, and what evidence contradicts claims of inevitable backfire?
5. Which meta-analyses and neuroscientific studies examine overlapping or dissociable neural systems for uncertain threat anticipation, moral judgment, religious belief, cognitive control and aggression, and what reverse-inference and reproducibility concerns exist?
6. What longitudinal, dyadic and meta-analytic evidence links experiences of suffering, self-punishment, interpersonal victimhood, perceived injustice, partner-directed punitive behaviors and empathy or prosociality, including surprising null or protective effects?

### Second-pass questions
7. What do rigorous reviews or replicated studies reveal about self-punishment, masochism, deservingness and retributive versus deterrent punishment motivations, especially when one form of suffering is projected onto other people?
8. What surprising associations have been documented between intolerance of uncertainty, fear of happiness, self-handicapping, defensive pessimism and the expectation that future well-being will be punished?
9. What meta-analytic results challenge the assumption that religiosity or moral conviction predicts punitive punishment instead of altruism, compassion, forgiveness or moral restraint?
10. What do meta-analyses, preregistered replications and experiments find about backfire effects of correcting misinformation, psychological reactance, moral identity threats, anger, disagreement and actual aggression?
11. What are the strongest reproducible neural correlates and network models of uncertain threat anticipation, religious cognition and moral judgment, and why is reverse inference unsafe?
12. What longitudinal or meta-analytic evidence shows that adversity, empathy, compassion, moral outrage and indirect punishment can lead to helping rather than aggression or interpersonal punishment?

### Additional SciSpace enrichment
- For one moral/religious search result batch, added the `conclusions` column to five identifiable papers.
- The `methodology` enrichment was unavailable for those entries (returned no methodology content). This does **not** constitute an independent full-text methods appraisal.
- Search outputs included duplicate records and multiple study types; duplicate counts and a complete PRISMA flow diagram were **not** generated.
- The screening was interpretive/targeted; no completeness claim is justified.

## 2. Inclusion and exclusion principles for a later formal search

### Study universe
Studies of (a) experienced/anticipated suffering, self-blame and self-punishment; (b) deservingness, proportionate justice and punishment; (c) fear of happiness or uncertainty; (d) moral and religious conviction; (e) reactions to factual correction; (f) neural moral/threat tasks; and (g) compassion, prosocial behavior and punitive decisions.

### Exclusion
- Purely philosophical opinion without a psychological construct or a justified role as a historical/conceptual comparator.
- Pain or neuroimaging studies without a bridge to relevant appraisal or social decisions, unless they clearly bound a neural claim.
- Studies about sexual masochism used as if they validated ordinary social self-punishment.
- Claims inferring a person's hidden motive or diagnosis from religion, trauma, a single self-report item, or activation of one brain region.
- Duplicate indexing of one publication as independent evidence.

### Essential extraction columns
`paper_id`, `doi`, `study_id`, `authors`, `year`, `population`, `design`, `self_suffering_construct`, `anticipated_threat`, `religious_content`, `moral_content`, `target_role`, `victim_culpability`, `action_type`, `help_outcome`, `punishment_outcome`, `factual_accuracy`, `anger`, `observed_aggression`, `measurement_reliability`, `estimand`, `effect`, `uncertainty`, `risk_of_bias`, `notes`, `source_url`.

### Quality standards
- Affected constructs cannot be inferred from a topic word in an abstract; verify methods and measures in full texts.
- Assess nonindependence (multi-sample and multieffect articles), risk of bias, publication bias and pre-registration when available.
- Separate randomized experiments, observational surveys, longitudinal studies, formal meta-analyses, narrative reviews, theoretical arguments and in-silico simulation.
- Contrast *punishment of known offenders* with *unnecessary burden imposed on innocent others*.
- Preserve protective, null and contradictory results.

## 3. Proposed full systematic-search upgrade

For M03 (scoping) and M04 (conditional secondary meta-analysis), formalize:

1. Database-specific Boolean syntax for PsycINFO, PubMed, Scopus/Web of Science and relevant disciplinary indexes.
2. Frozen dates and search strings, language/year filters justified prospectively, saved raw result exports and deduplication counts.
3. Title/abstract and full-text screening with documented reasons for exclusion and independent verification.
4. Data coding protocol and agreement checks.
5. Appropriate reporting (PRISMA-ScR for scoping, PRISMA 2020 for systematic meta-analytic review), risk of bias and heterogeneity assessment.
6. No premature effect-size pooling: verify comparability of outcomes, design and variance; implement multiple-effect or robust-variance methods where appropriate.
7. Explicit limitations for inaccessible or paywalled papers; do not infer results from abstracts when full-text methods or uncertainty are necessary.

**Important:** This is a *forward-looking protocol*, not a representation that the above full search has already been completed.

## 4. Non-empirical and empirical separation

- M01/M02/M03/M05/M06: **NON-EMPIRICAL** (theory, reviews and model-generated in-silico work; no human study required).
- M04: **EMPIRICAL SECONDARY ONLY, planned**; numerical findings only after extraction and analysis. Fallback to non-empirical qualitative systematic review if compatible data do not exist.
- Neuroimaging and psychometric studies cited from existing literature are **empirical source studies**, but do not make the ARC-PAIN manuscript containing their synthesis an original human empirical experiment.

For the evidence-to-manuscript mapping, see [Literature Review](LITERATURE_REVIEW_2026-10-08.md), [Manuscripts Programme](../manuscripts/PROGRAM.md), and [BibLaTeX references](../manuscripts/references.bib).
