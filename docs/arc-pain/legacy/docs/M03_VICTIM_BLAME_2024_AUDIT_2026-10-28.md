# M03: victim-blaming evidence and study-denominator audit (2026-10-28)

**Source:** White, C. J. M., & Willard, A. K. (2024), *Victim blaming and belief in karma*, *Asian Journal of Social Psychology* 27(4), 1011–1024, DOI [10.1111/ajsp.12654](https://doi.org/10.1111/ajsp.12654). Primary open-access published text: https://onlinelibrary.wiley.com/doi/10.1111/ajsp.12654 . Repository metadata: https://bura.brunel.ac.uk/handle/2438/30006 .

**Scope/status:** independent paper-text extraction of reported methods and Tables 2–3, **not** OSF code/data reproduction, supplementary analysis, eligibility adjudication, or a completed M03 PRISMA-ScR review. No third-party full-text PDF is committed.

## Participant denominator is analytically conditional, not a single uniform N

- Published abstract reports preregistered cross-cultural experiment **N=831**.
- The manuscript Methods describe original retained country samples after data-quality exclusions of **India n=317, Singapore n=311, USA n=788**; their sum is **1416**, not 831.
- The *focal* US analyses include **n=203 karma believers**, excluding other US respondents for the preregistered analytic contrast. **317+311+203=831**, reconciling the abstract's N with the analysis sample rather than the overall survey sample. Therefore this is **not automatically a typographical inconsistency**: record `RECRUITED_N_VS_ANALYTIC_N`, not `SOURCE_N_CONFLICT`.
- Analyses using all respondents to assess belief variation may use other denominators. Never impute N=831 to the US recruited population or N=1416 to the believer-restricted primary estimate.

## Design and inference constraints

- Participants read one scenario of an ostensibly innocent sufferer, rated responsibility, positive and negative characteristics and self-victim similarity, were explicitly prompted to think about karma, and then rated a **different** victim scenario.
- **Within-person pre/post with no concurrently unprimed second-assessment control condition** as described in the primary article. Victim identity was randomized; a pure effect of the explicit prime on change in ratings still has potential **order, repeated-assessment, and task-demand confounding**. The authors present it as an intervention; conservative M03 inference should distinguish intervention association from a randomized prime-versus-neutral contemporaneous contrast.
- Outcomes are **observer-rated moral judgments**, not actual helping, actively imposing costs on victims, or objective victim culpability. A victim presented as innocent in a vignette is not equivalent to fully established true innocence.
- Individual differences in karma belief and belief in a just world are correlated and the measured belief association cannot identify the direct causal effect of religious belief.

## Primary numerical pattern, with opposing signs retained

From publisher Table 2, pooled models across the analytic country samples:
- Higher chronic karma belief associated with greater attributed **general victim responsibility**, `b=.47, 95% CI[.34,.61], p<.001`, and greater responsibility for deeds in a **past life**, `b=.81, CI[.66,.95], p<.001`.
- Within-person explicit karma framing associated with a **small** increase in general responsibility, `b=.16, CI[.00,.31], p=.045`, but **past-life responsibility framing main effect not significant**, `b=.11, CI[-.01,.24], p=.081`.
- Karma-belief-by-prime interaction general responsibility `p=.301` (**null**) versus past-life responsibility `b=.13, CI[.01,.25], p=.039`. The two target estimands must be distinguished.

Publisher Table 3, pooled models:
- Explicit karma framing: less favorable overall impression `b=-.34, CI[-.48,-.19], p<.001`; fewer positive traits `b=-.31, CI[-.41,-.20], p<.001`; slightly more negative traits `b=.12, CI[.01,.23], p=.032`; lower similarity `b=-.14, CI[-.26,-.02], p=.020`.
- Yet the chronic-belief **main effects** for favorable impressions (`b=.42`) and positive traits (`b=.40`) were themselves positive, as were negative traits (`b=.36`), all `p<.001`. Do not simplify this multidimensional pattern to "karma believers universally dislike victims".
- Belief-by-frame interactions for impression, positive traits, negative traits, and similarity were all **non-significant**: `p=.103, .951, .179, .377`.
- Country-wise framing effect on *negative trait count* was **not significant in any individual country** despite pooled `p=.032`; the US overall-impression contrast was non-significant `p=.13` whereas India and Singapore differed.

## Cross-report evidence map (not pooled effects)

| Report | Manipulation / predictor | Directly observed outcome | Target / norm role | Causal limit |
| --- | --- | --- | --- | --- |
| McKay et al. 2011 | Subliminal religious prime; prior donation moderator | Second-party punishment decision | Offender punished by harmed person | No general prime effect; subgroup interaction |
| Laurin et al. 2012 | Salience of divine-control belief / stable belief | Hypothetical and incentivized third-party punishment; punishment-policy rating | Offender sanctioned by uninvolved observer or state | No randomized change in religious belief; S4a source N/df conflict |
| Zhou et al. 2025 | Explicit or subtle karma reflection | Lottery-linked third-party punishment | Culpable actor in economic game | S2 aggregate p=.189 vs mixed model p=.019; chronic-belief and cue directions differ |
| White & Van de Vondervoort 2025 | Moral-history, perceived cosmic justice | Approval of harm/reprimand | Targets with moral histories | Moral judgment, not paid sanction or helping |
| White & Willard 2024 (this audit) | Karma prompt with change of evaluated victim | Victim derogation/responsibility and similarity ratings | Ostensibly innocent sufferer | Before/after order and changed-target confound; no helping behavior |
| White & Willard 2026 issue / 2025 online | Karma frame; external vs internal cause for hardship | Hypothetical and lottery-linked helping allocation | Recipient needy through no fault of own vs plausible agency | Responsibility manipulation also shifts perceived need/deservingness; Study 2 source N inconsistency |

**Proposed falsifiable synthesis distinction:** a supernatural justice cue may simultaneously (i) change retrospective explanations of victims' hardship, (ii) motivate prospective generosity for expected karmic rewards, and (iii) change willingness to personally enforce norms. These **three effects cannot be assumed to represent a common latent causal effect**. Treat victim blaming as a separate outcome from victim helping, and observe whether a change in judgments predicts allocation after balancing perceived need and temporal framing. No new human recruitment is authorized; evidence synthesis must remain secondary.

## Provenance gates

- The publisher article claims preregistration and a source OSF archive: https://osf.io/axt82/ . Archived contents, date and code **NOT independently inspected**; no preregistration compliance claim is made.
- Potential overlapping recruitment or datasets between this 2024 report and the 2025/2026 White–Willard giving study **NOT ruled out**. Distinct DOIs alone do not guarantee independent participants or avoid cross-article dependence.
- Publisher correction notices, individual-culture sample-specific models and missingness not independently checked. Study 2 Singapore count conflict in *2026 helping paper* `208 vs 413` remains unresolved and unrelated to this article's reconciled `831 vs 1416` denominator definitions.
- **Current status:** candidate `M03-C012`, full text read, prospective PCC screening, independent dual extraction and preregistration reconciliation pending.
