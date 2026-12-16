# ARC-PAIN M02: Fear of Happiness, Anxiety and Uncertainty — quantitative evidence audit

**Audit date:** 2026-10-08. **Study type:** NON-EMPIRICAL critical synthesis; no new participants, analyses, or ARC-PAIN results. This is a targeted evidence review, NOT an exhaustive systematic review or a new meta-analysis. Companion: [six-paper statistical evidence matrix](STATISTICS_BY_MANUSCRIPT.md) and [machine-readable observations](EVIDENCE_STATISTICS.csv).

## Construct clarification

The proposition *happiness is followed by misfortune* (fear of happiness, FoH) is not the same as *I do not deserve happiness* (global self-devaluation), *I must suffer* (moralized self-punishment), *I fear losing control when happy* (fear of positive affect), or *other people should suffer* (interpersonal norm). In particular the **five-item Joshanloo FHS** mostly assesses expectation that happiness predicts negative consequences. The Gilbert measure bearing a similar label is not measurement-equivalent without further tests.

### Quantitative results verified from original papers

| Study | Sample/design | Endpoint | Statistic |
| --- | --- | --- | --- |
| [Gerbaka et al., 2026](https://doi.org/10.1017/gmh.2026.10178) | Lebanon, cross-sectional, **N=905** | FoH vs anxiety | **r=.38**, p<.001 |
| same | same | FoH vs prospective intolerance of uncertainty (IU) | **r=.39**, p<.001 |
| same | same | FoH vs inhibitory IU | **r=.38**, p<.001 |
| same | same | prospective IU vs inhibitory IU | **r=.77**, p<.001 |
| same | same | statistical indirect path prospective IU → FoH → anxiety | **B=.17**, bootstrap 95% CI [.10,.24] |
| same | same | statistical indirect path inhibitory IU → FoH → anxiety | **B=.23**, bootstrap 95% CI [.14,.32] |
| [El Khoury et al., 2026](https://doi.org/10.1371/journal.pone.0356389) | Lebanon, scale validation, **N=484** | FoH vs anxiety/depression/well-being | **r=.33/.34/−.25**, all p<.001 |
| same | same | FoH scale | **alpha=.95**, **omega=.95**, M=13.33, SD=7.19 |
| [Janus, 2023](https://doi.org/10.5604/01.3001.0016.3425) | Poland, **N=351** | Polish FHS internal consistency; Polish Fragility of Happiness Scale | **alpha=.85/.80** |
| [Gilbert et al., 2012](https://doi.org/10.1111/j.2044-8341.2011.02046.x) | nonclinical original study | FoH vs **depressive symptoms** | **r=.70** (not anxiety) |
| [Kock et al., 2023](https://doi.org/10.32872/cpe.10495) | Belgium, 128 adolescents recruited, baseline n=127, 2-month follow-up n=116 | FoH vs depression at baseline | **r=.45**; concurrent regression beta=.43, partial R2=.14 |
| same | same | FoH prospective incremental prediction of depression controlling T1 depression | **not significant** |

The Gerbaka paper's open peer reviews criticized a causal interpretation of cross-sectional statistical mediation and suggested the opposite arrow (anxiety → FoH) is equally plausible. The paper reports incompatible sample mean ages (29.90 in abstract, 27.38 in Results). The El Khoury paper reports some inconsistent metadata (108 participants described as 11.9% of N=484; abstract AVE=.87 vs body AVE=.89), so these conflicting fields should not be extracted without correction.

### Existing meta-analysis (PREPRINT, NOT established pooled estimate)

Collins & Coster (2025), *When happiness becomes aversive: A meta-analysis of fear of happiness in depression and anxiety*, DOI [10.31234/osf.io/8cng4_v1](https://doi.org/10.31234/osf.io/8cng4_v1), preprint hosted with accessible text at [ResearchGate](https://www.researchgate.net/publication/395440898_When_happiness_becomes_aversive_A_meta-analysis_of_fear_of_happiness_in_depression_and_anxiety):
- Across outcomes: **26 samples, 6604 unique individuals**.
- **Concurrent anxiety:** 12 samples from nine articles, **n=2588**, **Hedges g=.999**, SE=.142, **I²=97.13%**, p<.001. Egger asymmetry **p=.015**; adjusted small-study meta-regression **b=.239, 95% CI [−.407,.884]**, not significant.
- Scale-version moderation: Gilbert-version FHS **g=1.658** (k=3, n=495), Joshanloo FHS **g=.778** (k=9, n=2093), Q=16.251, p<.001. They are *not* interchangeable instruments.
- **Concurrent depression:** k=24, n=6317, **g=1.177 per Results; g=1.117 in abstract**, I²=97.76%. The disagreement requires author/source verification.
- **Longitudinal depression:** k=4, n=460, g=.481, I²=79.08%, but small-study-adjusted **b=−.108, CI [−.417,.201]**, not significant. The k=4 summary should not be treated as reliable causal prediction.
- Important: **Hedges g ≠ Pearson r**. This preprint's pooled values must not be combined with the direct correlations above into a single average. Analyses show extreme heterogeneity and small-study sensitivity.

### Related but nonidentical construct: fear of compassion

Kirby, Day, & Sagar (2019), DOI [10.1016/j.cpr.2019.03.001](https://doi.org/10.1016/j.cpr.2019.03.001): 19 studies, 22 independent samples, n=4723, 154 effects; fear of self-compassion / compassion for others / receiving compassion vs psychological difficulties **r=.49/.30/.48**. Varley et al. (2024), DOI [10.1016/j.paid.2023.112477](https://doi.org/10.1016/j.paid.2023.112477), n=3312, 98 effect sizes: attachment anxiety vs fear of receiving compassion **r=.48**; attachment avoidance vs fear of receiving compassion **r=.55**. Attachment anxiety is not future-oriented anxiety; compassion aversion is not FoH. Consider them **rival or associated latent constructs**, not convergent proof of moral deservingness.

## Scientific correction of ARC-PAIN

Replace a single automatic pathway (future anxiety → unconscious self-punishment → imposing suffering) with three candidate explanations:
- **Uncertainty avoidance:** expected reward minus a variance penalty; happiness is avoided because high-variance consequences are frightening.
- **Anticipated loss/backlash:** happiness is undervalued because of the learned expectation that joy predicts adversity. This is what standard FoH items mostly measure.
- **Moral desert:** self-benefit is judged wrong because of a moralized obligation to bear costs, independently of the objective loss probability.

The following are distinct: anxiety symptoms (GAD), prospective/inhibitory IU, worry, FoH version, fragility of happiness, fear of compassion, self-criticism, deservingness, self-handicapping, and deliberate imposition of burdens on other people.

**No new human studies necessary for present M02.** Formalize alternative utility functions, build synthetic benchmark scenarios (positive reward with known/unknown variance; identical probability without positive emotion; deservingness with objectively zero risk), and test parameter identifiability. All numerical simulation outcomes must be explicitly labeled **in silico** and cannot validate a causal mechanism in people. Secondary analysis of publicly reusable datasets is optional only after verifying measures and permissions.

**Critical publication warning:** Positive cross-sectional r (e.g., .38) does not establish direction. Statistical indirect effects from a cross-sectional survey do not prove mediation. Preprint effect g=.999 does not settle the question given I²>97% and nonsignificant adjustment. Moreover, the 2-month adolescent study reports no incremental prospective prediction. Claims of a universal fear-driven need for suffering must therefore be rejected or clearly labeled untested.

## Outstanding audits

(1) Full text, metadata, supplementary extraction and version history of Collins–Coster preprint incl. discrepancy 1.117/1.177; (2) independent appraisal of Polish FHS/Fragility scales; (3) longitudinal FoH-anxiety studies with baseline-adjusted effects; (4) participant overlap across included meta-analysis papers; (5) scale-version measurement invariance; (6) preregistered comparison of synthetic alternatives before any behavioral interpretation.