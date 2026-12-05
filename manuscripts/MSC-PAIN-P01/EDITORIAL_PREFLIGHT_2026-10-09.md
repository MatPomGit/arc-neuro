# M01 editorial preflight for *New Ideas in Psychology*

**Checked:** 2026-10-09. **Status:** internal preparation completed where indicated; actual submission blocked by human approvals and remaining scholarly verification.

## Journal-specific confirmations and open questions

- **Confirmed from the official [Elsevier journal description](https://shop.elsevier.com/journals/new-ideas-in-psychology/0732-118X):** original theoretical contributions, critical reviews, debates and commentaries are in scope.
- **Unverified and not assumed:** current journal-specific length cap, whether review is single- or double-anonymized, highlights and graphical-abstract requirements, initial-submission bibliography style, and whether a particular APA7 document class is accepted as final source.
- **Journal's [Guide for Authors URL](https://www.sciencedirect.com/journal/new-ideas-in-psychology/publish/guide-for-authors)** could not be retrieved by the current web browser (403). The author should open it in a regular browser before submission. Do not substitute the guide of another Elsevier journal or an outdated third-party copy.
- **Confirmed from [Elsevier's AI author policy](https://www.elsevier.com/en-gb/about/policies-and-standards/generative-ai-policies-for-journals):** substantial AI-assisted drafting and literature work require an explicit disclosure statement; human author is accountable; AI-generated conceptual explanatory figure assistance must also be disclosed in the caption.
- **Current version:** nonempirical integrative theory with no original study, no human subjects, no ethics approval number, and no newly acquired data. A data-availability statement should say this, rather than imply a nonexistent dataset.

## Proof-read of actual previously generated PDF

**Source file:** GitHub Actions artifact `arc-pain-m01-manuscript`, run [37865896949](https://github.com/MatPomGit/arc-pain/actions/runs/37865896949), PDF generated 2026-10-09 00:42 UTC before the latest source-novelty edits.

- [x] The PDF exists, is readable and has 37 US-letter pages (pdfinfo).
- [x] Text extraction shows a references section, four tables and a diagram.
- [x] Images of pages 1, 34 and 37 were inspected: title-page author line readable; Table 2 and conceptual figure are legible at preview resolution; no obvious image clipping on those pages.
- [x] Four tables and the figure are placed after the reference list, a consequence of the APA7 `man` format rather than necessarily an accidental floating failure.
- [x] Extracted text contains no obvious unresolved `??` cross-reference tokens.
- [ ] Entire 37-page PDF has **not** been visually proofread page-by-page. Some tables have narrow columns and generous blank areas. Final PDF needs inspection after the changes in this branch.
- [ ] Full log review for significant overfull lines after the final build, DOI formatting, citation-to-reference balance and metadata checks.
- [ ] Confirm copyright and final reviewer-anonymization choices from the journal's current guide.

## Before submission

- [ ] Author makes a substantive intellectual review of all AI-assisted prose, theory and diagram.
- [ ] Author verifies their name, affiliation, corresponding email/address and other title-page facts.
- [ ] Author confirms or replaces the draft AI-use declaration. Funding, conflicts, copyright/permissions, contributions and acknowledgements must be accurate.
- [ ] Complete any independent human expert critique of theoretical originality and respond with actual modifications.
- [ ] Read final journal instructions in ordinary browser; if double-anonymized review, create anonymized manuscript and separate title page, remove author identifying PDF metadata and blind identifying GitHub URLs.
- [ ] Perform final figure/table/pagination inspection for the newest PDF and sign off.
- [ ] Submit only after all publication gates; no submission has been made.

## Suggested editorial package

The repository should contain main manuscript TeX/BibLaTeX, reproducible generated PDF through GitHub Actions, this preflight log, source-claim audit, response to internal review, and a separate author-approved AI disclosure. Do not present manuscript artifacts as results of an executed human experiment.

## Revised artifact inspection (2026-10-09)

The current revision was compiled successfully in [GitHub Actions run 37886386999](https://github.com/MatPomGit/arc-pain/actions/runs/37886386999) on head SHA `343338f29b938d813f6252a8b568e848dcb20eef`. The resulting PDF contains **38 pages** and correctly populated PDF title/author metadata. Text extraction shows the AI-use declaration, no-original-data statement, bibliography, tables and figure; no obvious unresolved `??` cross-reference symbols were observed. The final figure (page 38) and declaration/data statement (page 30) were inspected visually, with no evident clipping or illegibility. Additional selected pages and the preceding full-document thumbnail overview were examined. This is **not an independent final human page-by-page proof** or a guarantee that every DOI and reference is scientifically correct.

The PDF is retained in the run artifact `arc-pain-m01-manuscript`. Post-merge document-only commits do not invalidate the compiled TeX snapshot but the final submitting author must approve the precise source version and confirm any journal-specific format or anonymization.
