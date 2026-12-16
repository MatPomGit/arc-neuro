# Wyniki audytów pełnych tekstów i rozbieżności

Część 2 z 2: [dokument główny](M03_EXTERNAL_EVIDENCE_AND_GAPS_2026-10-28.md). Zachowano oryginalną treść tej części.

## 2026-10-28 full-text findings that constrain theory

- Zhou S1: experimental karma reminder lowered sanctioning in both national samples, **but** chronic karma belief *positively* predicted punishment and did not moderate the reminder effect. Zhou S2: aggregate t-test **p=.189 (null)** versus multilevel analysis **p=.019**; do not report a uniformly significant replication without specifying model and outcome aggregation.
- White Study 1 uses two independent samples aggregated for main-text analysis; Study 2 and 3 are distinct. Their endpoints are **ratings of moral acceptability and explanations** of harm, not 3PPG punishment choices. Study 3 human-harm cost main effect **p=.70 (null)** and knowledge-by-cost **p=.54 (null)**, whereas verbal reprimand was viewed favorably.
- Zhou S1 Singapore age SD is printed as **71.52** with mean **37.29**, an unusual source statistic requiring verification. Do not auto-correct. A model with repeated trials may legitimately report `df > participant N`; avoid false quality flags.

## 2026-10-28 extension: recipient helping and source conflict

C011 is a publisher full-text candidate on karma, blame, and generosity: White & Willard (online 2025, issue 2026), DOI 10.1177/01461672251313829, three preregistered studies, reported total N=6049. See `docs/M03_KARMA_HELPING_FULLTEXT_AUDIT_2026-10-28.md` and `protocols/M03/karma_helping_2026_study_units.csv` for model-specific nulls and denominators. The PDF Table 2 Study 2 Singapore N=413 contradicts prose N=208; 208 is consistent with abstract N, but remains **unresolved** and not silently corrected. C011 studies test hypothetical or lottery-incentivized giving, **not offender punishment**; external-cause recipient framing also changes perceived need and deservingness, not only culpability. Do not pool across outcomes or assume causal mediation. OSF and supplementary analyses remain unverified.

## Complementary evidence on ostensibly innocent victims (C012)

White & Willard (2024), DOI 10.1111/ajsp.12654, is a directly relevant *victim appraisal* report rather than observed helping. The original retained sample (India 317, Singapore 311, USA 788) is **N=1416**, while the preregistered believer-focused analyses select 203 US karma believers, yielding the **reported abstract N=831** (317+311+203). These are distinct denominators, not an unresolved arithmetic contradiction. Details and null effects: `docs/M03_VICTIM_BLAME_2024_AUDIT_2026-10-28.md`, `protocols/M03/karma_victim_blame_2024_study_unit.csv`. Before/after explicit priming without an unprimed second-time control cannot by itself separate time/target confounds. Do **not** conflate victim derogation with actual help withdrawal. C011 2026 helping paper continues to have an unrelated, unresolved Table-2-versus-prose Singapore Study-2 N contradiction.


## 2026-10-28 mechanism distinction and controlled evidence ledger

Two further primary publisher-abstract candidates were registered: **C013** Goyal & Miller (2023), DOI `10.1002/ejsp.2933`, four studies / abstract N=1114 on karmic inevitability and revenge; **C014** Willard et al. (2020), DOI `10.1016/j.evolhumbehav.2020.07.001`, preregistered Study 1 N=582 on anticipated consequences and Study 2 N=830 on afterlife versus ancestral cue effects in hypothetical generosity. Details, falsification conditions and reasons **not** to pool these with punitive or victim-help outcomes: `docs/M03_COMPETING_MECHANISMS_2026-10-28.md`. Full texts, preregistrations and independent effect extraction for C013/C014 remain **NOT_VERIFIED**.

An explicit cross-paper quality register now lives at `protocols/M03/source_discrepancy_ledger.csv` (five findings: three unresolved, one different statistical estimand, one reconciled recruited-versus-analytic denominator). A dedicated standard-library structural validator `scripts/validate_m03_evidence_map.py` is now wired into `make check`, with `scripts/test_validate_m03_evidence_map.py` containing eight synthetic-fixture tests. The new **Python test suite has not yet run in a checked-out private repository**; a read-back check of eight linked registry/code paths, 14 unique DOIs, 10 newly charted sample units and author-reported denominator totals passed structurally. No PRISMA counts or scientific validation are implied.
