# M03: independent discrepancy adjudication, 2026-10-28

## Decision rule

Do not substitute an arithmetically plausible value for an independently verified participant-level statistic. Printed source contradictions remain `UNRESOLVED` until a source correction, original dataset, or reproducible analysis code establishes the value. Structural QA acceptance is not scientific verification.

## M03-QA-001: Laurin et al. (2012), Study 4a

DOI: https://doi.org/10.1098/rspb.2012.0615 . Primary text: https://pmc.ncbi.nlm.nih.gov/articles/PMC3385733/ .

The Participants subsection explicitly reports Study 4a **N=25** (Study 4b N=76), while Study 4a Results reports **t(112)** for three predictors in a regression of God beliefs. In an ordinary OLS model with an intercept and three predictors fitted to 25 independent people, residual degrees of freedom would be **21**, not 112. The published text therefore cannot justify treating the stated N and df as the same independent-person regression. Whether df is a typographical error, repeated-observation modelling, or a different analysis sample is **not verified**.

**Disposition:** retain N=25 *as the printed participant count only*, and t(112) *as the printed test label only*. Do not use either to infer numerical effect precision, reconstruct standard errors, or weight Study 4a. Obtain original analysis / electronic supplement or publisher correction. No silent replacement with t(21).

## M03-QA-002: Zhou, Baimel & White (2025), Experiment 1

DOI: https://doi.org/10.1016/j.evolhumbehav.2025.106785 . Publisher-version author PDF: https://www.cindelwhite.com/_files/ugd/47eddf_1b81f097cb5d4ba3bd6e8ee699cbd6ac.pdf .

The previously inspected article prints Singapore age M=37.29 and SD=71.52. An SD this large for adult ages is implausible, but a reasonable-looking replacement (e.g. moving a decimal) **cannot be inferred** from the available evidence. The author PDF was not retrievable anew during this pass and OSF https://osf.io/zdvs5/ returned access denial. No original-age distribution or erratum was validated.

**Disposition:** quarantine Singapore age SD from demographic summaries, moderator weighting and meta-regression. Do not alter published sample N=797 or punishment estimates on the basis of this metadata alone. Verify from raw ages or written correction; keep `UNRESOLVED`.

## M03-QA-004: White & Willard (online 2025; issue 2026), Study 2

DOI: https://doi.org/10.1177/01461672251313829 . Published text: https://journals.sagepub.com/doi/10.1177/01461672251313829 ; PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC13096616/ .

Published Study 2 Participants states India **236**, Singapore **208**, USA **413**; published Table 2 instead lists Singapore **413**. The article's abstract reports all three studies **N=6,049**.

Arithmetic using prose counts: Study 1 3239 + Study 2 (236+208+413=857) + Study 3 1953 = **6049**. Substitution of Table 2 Singapore 413 yields **6254**, a difference of 205. This is compelling evidence of an **internal table/text mismatch** and identifies 208 as **prose-consistent**, NOT independently validated raw-data N. The focal US Study 2 analytic subset (222 believers) is distinct from the full US count 413.

**Disposition:** retain Study 2 sample count 857 as *author-prose-derived provisional total*, explicitly tag Singapore 208 as provisional, and do not use its country N for statistical weighting until actual participant-level exclusion log/code or journal correction corroborates it. OSF https://osf.io/rjcsz/ could not be retrieved during this pass. Status `UNRESOLVED`.

## Second independent public-source check (2026-10-28)

- Laurin source: the N=25 (Study 4a) and N=76 (Study 4b) split is explicit in the primary open-access Participants subsection, not merely a secondary citation: https://pmc.ncbi.nlm.nih.gov/articles/PMC3385733/ . The author-associated Harvard manuscript copy is https://scholar.harvard.edu/files/henrich/files/laurin_shariff_henrich_kay_2012.pdf . Neither establishes a corrected test df without analysis inputs.
- White & Willard source: SAGE's published version https://doi.org/10.1177/01461672251313829 independently reproduces both Table 2 Singapore Study 2 N=413 and Participants prose N=208; abstract N=6049. The PMC article https://pmc.ncbi.nlm.nih.gov/articles/PMC13096616/ shows the same contradiction. This is therefore a **source-level discrepancy**, not an ARC-PAIN transcription error. Do not mark it resolved by simply replacing a cell.
- Zhou Singapore age: no independently authenticated replacement SD or publisher correction found in the accessible public records checked. Keep published number flagged; do not substitute SD=7.152, 17.52, or another guessed value.
- Evidence classification: **verified conflict in publication** is not **verified corrected statistic**. All three entries remain `UNRESOLVED`. Preserve both conflicting printed values and require an attributable source correction or reproducible analysis.

## Shared follow-up evidence gate

1. Archive publisher correction/erratum or verified analysis-file snapshot and its timestamp/license.
2. Independently derive the participant counts/df/age SD with reproducible code; distinguish retained from analysis samples.
3. Record precise evidence-file path, checksum, analyst method and result before moving any item to `RESOLVED`.
4. Re-run M03 structural tests and full `make check` after changes; treat source caveats as warnings until then.

This is a documentary adjudication of what the cited publications support, not independent reanalysis, PRISMA eligibility or new human-participant research.
