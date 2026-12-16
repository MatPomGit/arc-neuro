# M03 reproducible search plan — prospective, not executed

Status: **DRAFT / NOT EXECUTED** (2026-10-27). Complements [protocols/M03/protocol.yaml](protocol.yaml), [SCREENING_MANUAL.md](SCREENING_MANUAL.md), and Issue #16. Queries below are candidates for recording *before* the first retrieval. Do not enter invented timestamps, hit counts, export hashes, or PRISMA flow totals.

## Search architecture and risk of selection bias

Three concept families are required: (A) religiosity, religious agency, supernatural monitoring or divine punishment; (B) punishment, accountability, moral enforcement, victim assistance or compassion; (C) target culpability, innocent victims, third-party punishment, or deservingness. An overly strict A AND B AND C search risks losing reports that chart culpability only in full text. Therefore search complementary A AND B and A AND C blocks, record the originating block per result, then apply eligibility in screening. Include secular moral conviction comparators through a separate B AND secular/moral-conviction block. Do not restrict to findings favorable to the main theory.

## Candidate database-specific queries

**PubMed (draft, broad; validate syntax live before run)**

```
((religios*[tiab] OR spiritual*[tiab] OR "divine punishment"[tiab] OR "supernatural monitoring"[tiab] OR "moralizing gods"[tiab] OR "religious priming"[tiab])
AND
(punish*[tiab] OR retribut*[tiab] OR "third party punishment"[tiab] OR "moral enforcement"[tiab] OR compassion*[tiab] OR help*[tiab] OR "victim support"[tiab]))
```

**OpenAlex (discovery/search, not a bibliographic database equivalent to PsycINFO).** Search separately for phrases `religiosity punishment compassion`, `divine punishment third-party punishment`, `supernatural monitoring prosociality`, and `religious conviction victim helping`; export returned OpenAlex IDs, DOI, title, publication year, authors, source, retrieval date, exact request and cursor/pagination metadata. Record limitations of rank-based search and coverage.

**PsycINFO / Scopus / Web of Science (access conditional).** Translate the concept blocks into the provider's exact field syntax when institutional access is available; never claim these sources searched because a query was drafted. For PsycINFO verify that thesaurus terms and abstract/title fields are supported in the actual interface.

**Citation chaining.** Forward and backward citation searching of verified eligible papers, logged independently with discovery source and date. Screening remains subject to the same predefined criteria.

## Decision points before any interpreted synthesis

1. Record exact database syntax, interface, filters, coverage interval, language policy and search date *as executed*. No post hoc alteration of search logs.
2. Export original records, preserve legal usage conditions, calculate SHA-256 and record pagination/truncation or request errors.
3. Preserve all raw IDs and a separate deduplication crosswalk; count reports and studies independently.
4. Obtain at least one auditable decision per screened record; record reviewer identities and adjudication when multiple decisions conflict.
5. Chart evidence separately by religious vs secular moral content, supernatural delegation vs personal punishment, offender culpability, target role, helping vs punitive outcomes, cultural setting, and design.
6. Report searches or data-access limitations and uncertain extraction explicitly; do not infer absence of evidence from inaccessible reports.
7. Publish a PRISMA-ScR flow only when counts reconcile against real exported records. Make negative/null results visible.

## Methodological boundary

This is a scoping review of reported studies, not a preregistered causal meta-analysis. Correlation does not imply intervention effects. The literature may contain opposing directions conditional on outcome and moral content. No new human recruitment is authorized. The exact final search strings require review against real interfaces before execution; the present file creates **no evidence rows**.
