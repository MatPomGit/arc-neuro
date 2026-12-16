# M04–M06, polityka zgłoszeń i źródła

Część 2 z 2: [dokument główny](JOURNAL_TARGETS_2026-10-08.md). Zachowano oryginalną treść tej części.

### M04: Human Communication Research

- **Primary:** [Human Communication Research](https://academic.oup.com/hcr/pages/General_Instructions)
- **Backup:** [Communication Monographs](https://www.tandfonline.com/journals/rcmm20/about-this-journal)
- **Format:** Secondary empirical systematic review / meta-analysis (only if extractable)
- **Why this venue:** Publishes rigorous theory-driven human-communication effects research, and author guidelines explicitly address meta-analytic work. The novel estimand must concern differential responses to corrections in factual knowledge, moral norms and behavior, not another generic average correction effect.
- **Go/no-go before submission:** Verify enough truly matched correction-vs-comparator experiments with comparable accuracy and normative outcomes; cross-outcome covariance or prespecified bounds; preregistration, ROB appraisal, dependency model and transparent study list. If insufficient, do not promise this venue for a meta-analysis; consider an independent qualitative communication study or cancel the stand-alone paper.
- **When the backup is preferable:** Communication Monographs explicitly accommodates conceptual, theoretical and quantitative contributions to human communication, offering a route if the paper pivots to communication theory with a rigorous qualitative review.
- **Editorial state:** conditional_target_selected_not_submitted. No invitation or suitability decision from an editor has been obtained.

### M05: Neuroscience & Biobehavioral Reviews

- **Primary:** [Neuroscience & Biobehavioral Reviews](https://shop.elsevier.com/journals/neuroscience-and-biobehavioral-reviews/0149-7634)
- **Backup:** [Brain and Cognition](https://shop.elsevier.com/journals/brain-and-cognition/0278-2626)
- **Format:** Original high-value critical neuroscience review / methodological synthesis
- **Why this venue:** Explicitly considers integrative neuroscience–behavior reviews, including theoretical and computational perspectives, but expects exceptional conceptual significance and does not accept a simple meta-analysis or unintegrated list of brain regions.
- **Go/no-go before submission:** Complete reproducible multi-domain task/contrast-by-construct matrix, correct published corrigenda, audit overlap and Bayes-based reverse inference, specify cross-domain testable dissociations and demonstrate conceptual advance beyond the standard reverse-inference caution. If no such advance is established, merge core content into M01 instead of submitting independently.
- **When the backup is preferable:** Brain and Cognition welcomes theoretically substantive integrative reviews connecting cognitive mechanisms and neural evidence and may be more appropriate for a narrower contrast-based conceptual analysis.
- **Editorial state:** ambitious_conditional_target_not_submitted. No invitation or suitability decision from an editor has been obtained.

### M06: Journal of Artificial Societies and Social Simulation

- **Primary:** [Journal of Artificial Societies and Social Simulation](https://www.jasss.org/)
- **Backup:** [Journal of Computational Social Science](https://link.springer.com/journal/42001/aims-and-scope)
- **Format:** Computational social simulation / original agent-based modelling research
- **Why this venue:** JASSS specifically focuses on social processes investigated via simulation. The paper must explain when punitive transfer and compassionate/social-restorative pathways emerge under shared competing-agent environments, not merely illustrate chosen reward functions.
- **Go/no-go before submission:** Document model using ODD (Overview, Design concepts, Details); supply fully reproducible multi-agent code, substantive baselines, parameter recovery/equivalence, multi-seed uncertainty, alternative interaction networks, ablations and social relevance. Compare against established generalized compensation and avoid treating hard-coded social contagion as a finding.
- **When the backup is preferable:** Journal of Computational Social Science spans interdisciplinary computational analyses of social structures and simulation; choose it if the paper foregrounds broader computational social-science inference.
- **Editorial state:** target_selected_not_submitted. No invitation or suitability decision from an editor has been obtained.

## Cross-paper submission policy

These six manuscripts must not be treated as six accepted or independently publishable units simply because each has a separate folder. M01 (bounded integrative theory), M02 (formal identification of individual choice mechanisms), and M06 (interacting social-system dynamics) have the clearest distinct conceptual targets. M03 is acceptable as a stand-alone review only after systematic evidence charting. M04 should become a stand-alone communication-science meta-analysis only after effect-availability and specific-topic checks. M05 may be combined with M01 if its task-specific neurological inference audit does not deliver a distinctive contribution.

**Priority:** prioritize M01 theoretical completion, M02 model stress tests, and M06 rigorously compared simulations. M03/M04/M05 remain contingent, not submitted.

**Publication constraints:** A journal's declared scope is not assurance that the editors will accept an unsolicited theoretical/review paper. An unregistered scoping outline must not be labeled a completed review. A toy synthetic model does not establish human psychological mechanisms. For M03, note the APA Word-submission workflow and specific page/style limits (confirm current requirements at submission); source may remain in LaTeX with a separate venue export. For M06, an ODD specification and reproducibility archive are highly advisable. Explicitly disclose use of generative AI as required by each journal, and never assert that AI was not used when it was.

**Administrative validation to perform before submission:** check current author guide, publisher acceptance of the selected article format, preprint and AI policies, maximum length, open-access agreements and current APC; verify current indexing and applicable Polish ministerial list/points from an official source. Neither specific APC amounts nor Polish point values are asserted here because they were not independently checked for this decision.

## Official sources (as checked 2026-10-08)

- M01 original theoretical genre: https://shop.elsevier.com/journals/new-ideas-in-psychology/0732-118X
- M01 theoretical backup: https://journals.sagepub.com/author-instructions/tap
- M02 formal modeling scope: https://shop.elsevier.com/journals/journal-of-mathematical-psychology/0022-2496
- M02 backup computational journal: https://link.springer.com/journal/42113/aims-and-scope
- M03 APA review article types: https://www.apa.org/pubs/journals/rel
- M03 APA submission and manuscript formatting: https://www.apa.org/pubs/journals/rel/submit
- M03 psychology-of-religion alternative: https://www.tandfonline.com/journals/hjpr20/about-this-journal
- M04 meta-analytic studies in journal instructions: https://academic.oup.com/hcr/pages/General_Instructions
- M04 broad communication article scope: https://www.tandfonline.com/journals/rcmm20/about-this-journal
- M05 original interdisciplinary reviews: https://shop.elsevier.com/journals/neuroscience-and-biobehavioral-reviews/0149-7634
- M05 theory-linked neurological reviews: https://shop.elsevier.com/journals/brain-and-cognition/0278-2626
- M06 specialized social simulation journal: https://www.jasss.org/
- M06 recommended ODD model documentation: https://www.jasss.org/23/2/7.html
- M06 computational social-science alternative: https://link.springer.com/journal/42001/aims-and-scope

**Source of truth for the portfolio:** [PROJECT_STATE.yaml](../PROJECT_STATE.yaml), under `portfolio_control.papers[].target_venue`, `alternate_venue`, `target_venue_status`, and `journal_decision_source`.
