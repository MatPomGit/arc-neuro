# Secondary longitudinal dataset screen for H1 and M04

Status: metadata-only feasibility screen; no participant records were requested,
downloaded, opened, or analysed.

Checked: 2026-10-18 against repository `main`
`0151ba7d16302ae54058eb6b75dd51bbbb17b20e`.

Migrated tracking issue: [#76](https://github.com/MatPomGit/arc-neuro/issues/76). Historical screen only; current terms and release metadata require fresh verification.

## Scope and decision rules

This is a bounded candidate screen, not a systematic review of every relationship
dataset. It applies the repository's low-cost evidence strategy: reuse existing data
only when their sampling, constructs, linkage, and access terms preserve the target
estimand. A large panel does not compensate for a missing momentary construct or an
incompatible interval.

For the current H1 comparable-lag question, a primary-use dataset would need all of
the following: repeated observations from eligible couples; separate perceived and
desired relational state; action after the state measurement; actual timestamps that
permit the prespecified same-day 1--4 hour lag; contact/context and missingness
information; and a defensible way to keep development and final evaluation separate.

For the current M04 primary bridge question, a dataset would need a defensible
baseline propensity score (or an explicitly preregistered established-trait fallback),
a later relational-action outcome, opportunity/context, timing and missingness, and
person/couple identifiers that allow whole people and dyads to remain in one split.
Similarity to attachment, satisfaction, stress, or relationship quality is not enough.

Verdicts:

- **GO**: the public documentation establishes the minimum design and construct fit;
  access and a preregistered analysis would still be required.
- **DEFER**: potentially useful for an adjacent or supplementary question, but the
  exact variables, linkage, release, or permissions must be verified first.
- **NO-GO**: the documented timing or construct structure cannot identify the stated
  primary question.

## Provenance-backed feasibility matrix

| Dataset and verified source | Population and timing | Relationship/dyad information established by inspected documentation | Access boundary | H1 primary | M04 primary | Permissible lower-cost use |
|---|---|---|---|---|---|---|
| **pairfam, release 14.2**. [GESIS overview](https://www.gesis.org/en/services/finding-and-accessing-data/selected-german-research-projects/pairfam), [data manual](https://www.pairfam.de/fileadmin/user_upload/redakteur/publis/Dokumentation/Manuals/Data_Manual_pairfam_Release_14.2.pdf), [scales manual](https://www.pairfam.de/fileadmin/user_upload/redakteur/publis/Dokumentation/Manuals/Scales_Manual_pairfam_Release_14.2.pdf) | German multi-actor panel, initially more than 12,000 anchors; annual collection over 14 waves. | Current partners are included. Partner files use corresponding partner variables; the scales manual documents repeated partnership constructs, including partnership instability. This establishes dyadic and longitudinal potential, not ARC construct equivalence. | Scientific Use File with a user contract. “Free of charge” does not mean unrestricted redistribution. Exact current contract and release citation must be accepted before data use. | **NO-GO**: annual spacing cannot recover the prespecified same-day 1--4 hour state-to-action lag; inspected documentation does not establish separate momentary perceived/desired closeness plus intervening actions. | **NO-GO** for the primary later-prompt endpoint. **DEFER** for an adjacent annual couple-level prediction or convergent benchmark after variable-level review. | Highest-priority metadata follow-up. Public codebooks can be screened for a preregistered, clearly adjacent annual relationship question without requesting new participants. |
| **Understanding Society main survey**. [data access guide](https://www.understandingsociety.ac.uk/documentation/mainstage/user-guides/main-survey-user-guide/data-access/), [linking household members](https://www.understandingsociety.ac.uk/documentation/mainstage/user-guides/main-survey-user-guide/linking-datafiles/), [main survey user guide](https://doc.ukdataservice.ac.uk/doc/6614/mrdoc/pdf/6614_main_survey_user_guide.pdf) | UK household panel; people are interviewed annually and can be linked within and across waves. | Whole-household coverage permits linkage of partners when both are respondents. Public documentation supports family/partnership content, but this screen did not verify ARC-equivalent momentary variables. | End User Licence, Special Licence, and Secure Data Access tiers differ. Only the least restrictive tier containing the prespecified variables may be used; no redistribution of licensed microdata. | **NO-GO**: annual measurement is incompatible with the H1 within-day lag and action-reference period. | **NO-GO** for the primary later-prompt endpoint. **DEFER** for an adjacent annual household/couple analysis after release-specific variable and licence checks. | Secondary robustness or external-context analysis only, with an independently stated estimand. It must not be described as a test of H1 or the M04 primary bridge. |
| **MIDUS National Study of Daily Experiences (NSDE)**. [official MIDUS project page](https://midus.wisc.edu/midus2/project2/), [public project README](https://midus-study.github.io/public-documentation/M1P2/M1_P2_README_20211209.pdf), [ICPSR MIDUS 3 daily-diary record](https://www.icpsr.umich.edu/web/NACDA/studies/38529/summary) | Daily telephone diary. MIDUS 1 participants completed up to eight consecutive daily interviews (mean 7.2); MIDUS 2 Project 2 contains 2,022 respondents. | Documentation establishes daily stress, affect, and broader psychosocial linkage. The inspected material does not establish romantic-partner dyads completing matched diaries, separate desired/perceived closeness, or actions measured after state within a day. Twin/sibling structure is not a substitute for romantic dyads. | Data are accessed through the official MIDUS/ICPSR route. Release-specific terms, account requirements, and citation must be checked before use; no data are copied into this repository. | **NO-GO**: one daily interview does not yield the prespecified 1--4 hour within-day sequence, and the required dyadic ARC variables are not documented. | **NO-GO** for the primary propensity-to-later-action endpoint. **DEFER** for methods work on daily missingness/stress reactivity if a separate question is justified. | Useful only as an adjacent daily-process benchmark. It cannot validate ARC, H1, or a relational-control propensity score. |

## Decision

No screened dataset receives GO for the current H1 or M04 primary estimand.
Therefore no existing panel should be forced into an apparently cheaper but invalid
substitute analysis. pairfam is the best next metadata-only candidate for a distinct,
supplementary annual dyadic question; Understanding Society is a second option if its
licence tier and variables are a better fit. MIDUS NSDE is intensive only at the daily
level and is not documented here as a matched romantic-dyad sequence.

This result does **not** authorize ESM recruitment. It only documents why these three
prominent secondary sources do not remove the need for momentary data if the original
H1 or M04 primary hypotheses are retained. All existing precollection, ethics,
instrument, burden, and sample-size gates remain in force.

## Authorized-data-only codebook

Populate release-specific variable names only from the official codebook after the
applicable agreement is accepted. Never infer names from article text or copy licensed
microdata into Git.

| Canonical field | Required meaning | Timing/linkage requirement | Current metadata status |
|---|---|---|---|
| `dataset_release` | Exact study and release/version | Constant for an analysis freeze | Known for pairfam 14.2; unresolved for any future UKHLS or MIDUS extraction |
| `person_id` | Pseudonymous respondent key | Stable across retained waves/days | Expected in all three; exact field intentionally not guessed |
| `dyad_id` | Couple key, with both members kept together | Stable over the analysed relationship spell | Potentially derivable for pairfam/UKHLS; not established for NSDE romantic couples |
| `observation_time` | Actual interview/prompt time, not wave label | Must support the target lag | Annual wave timing fails H1/M04 prompt timing; NSDE daily timing fails H1 1--4 hour timing |
| `perceived_state` | Current perceived closeness/bond | Measured before later action | Exact equivalent not established |
| `desired_state` | Current desired closeness/bond, separate from perceived state | Same source prompt as perceived state | Exact equivalent not established |
| `approach_action` | Approach action since the preceding prompt | Occurs after source state and before outcome | Exact equivalent not established |
| `distancing_action` | Distancing action since the preceding prompt | Kept separate from internal regulation | Exact equivalent not established |
| `contact_opportunity` | Whether meaningful partner contact/action opportunity occurred | Time-aligned with action window | Exact equivalent not established |
| `context_stressor` | Prespecified contextual stressor/impact | Time-aligned; no identifying narrative needed | Adjacent daily stress exists in NSDE; equivalence to H1 context not established |
| `missingness_status` | scheduled/delivered/opened/submitted or best available distinction | Must separate nonadministration, nonresponse, and technical failure | Requires release-specific documentation |
| `baseline_propensity` | Frozen M03 score or preregistered established-trait fallback | Measured before M04 outcome | Not available as the frozen M03 score in the screened sources |

## Staged extraction plan

1. **Metadata gate, no restricted data:** search public questionnaires and codebooks
   for the codebook meanings above. Record exact release, source URL, page/table,
   respondent (anchor/partner), waves, reference period, scale anchors, missing codes,
   and licence tier. Stop if perceived and desired state or temporal order is absent.
2. **Estimand gate:** write a separate supplementary question for any annual panel.
   Do not rename relationship satisfaction, support, strain, or instability as ARC
   discrepancy or action. Keep this question outside the frozen H1/M04 primary tests.
3. **Access gate:** obtain the required user agreement or institutional approval before
   download. Store restricted files only in the approved location; commit neither raw
   nor derived row-level data. Record the release checksum locally when permitted.
4. **Software gate:** implement import/validation against a schema and a fully
   synthetic fixture first. Validate unique keys, dyad membership, wave/time order,
   allowed missing codes, attrition, and relationship-spell changes before analysis.
5. **Analysis gate:** preregister or prospectively freeze the supplementary estimand,
   exclusions, missingness strategy, dependence model, split unit, multiplicity, and
   sensitivity analyses. Keep partners together and do not use a final split to select
   variables or lag definitions.
6. **Output gate:** export only disclosure-safe aggregates permitted by the licence,
   with denominators, uncertainty, provenance, and explicit “adjacent evidence”
   wording. A secondary-data association is not human validation of ARC.

## Cheapest scientifically justified next step

Complete a variable-level metadata crosswalk for **pairfam 14.2** from the public
questionnaires/codebooks. If it lacks a defensible prospective action outcome or
temporal order even for a distinct annual question, record NO-GO and stop before any
data application. This costs no participant burden and does not change a frozen
protocol.


## Aktualizacja metadanych 2026-12-03 (bez pobierania rekordów)

Weryfikacja publicznych opisów wydań, a nie danych uczestników. Rozszerzenie istniejącego screeningu o dwa badania ESM; poprzednie rozstrzygnięcia pozostają historyczne. GESIS potwierdza [pairfam 14.2.0](https://search.gesis.org/research_data/ZA5678), DOI [10.4232/pairfam.5678.14.2.0](https://doi.org/10.4232/pairfam.5678.14.2.0), datę wydania 2024-05-31. Roczna częstotliwość nadal wyklucza docelowy lag. Nie potwierdzono ponownie warunków dostępu do UKHLS i MIDUS.

| Wydanie ESM / źródło | Próba i harmonogram | Dopasowanie konstruktów i czasu | Dostęp i decyzja |
| --- | --- | --- | --- |
| [Zygar et al., 2018, v2.1.0](https://rdc-psychology.org/en/zygar_2018), DOI [10.5160/psychdata.zrce16dy99_v20100](https://doi.org/10.5160/psychdata.zrce16dy99_v20100) | 152 osoby/77 par bazowo, 130 osób w ESM, 14 dni, 5 pomiarów/dzień | Motywy bazowe, chwilowa motywacja, zachowanie własne/partnera, kontekst; [Hilligloh et al. 2026](https://doi.org/10.1525/collabra.169365) wykorzystuje 68 par i pomiary rozbieżności bliskości. Nie potwierdzono w udostępnionym wydaniu dokładnego czasu końca/otwarcia oraz zgodności O1/Y1 i odrębnych A1/A2. | Scientific Use, level 1; H1 DEFER (weryfikacja zegara i konstruktów); M04 NO-GO dla zamrożonej M03, DEFER dla odrębnego, prospektywnie uzasadnionego benchmarku motywacyjnego. |
| [Zygar et al., 2020, v2.0.0](https://rdc-psychology.org/en/zygar-hoffmann_2020), DOI [10.5160/psychdata.zrce18mo99_v20000](https://doi.org/10.5160/psychdata.zrce18mo99_v20000) | 576 osób/293 pary bazowo, 510 osób ESM, 28 dni, 4 pomiary w ciągu dnia i dzienniczek wieczorny | Publiczny codebook: participant_id i couple_id, eventIndex, eventName, eventState, eventDuration, answered; pingDate i eventStart jawnie ustawiono na NA. Rozbieżność bliskości tylko w dzienniczku wieczornym (Hilligloh et al., 2026). Nie można zastąpić rzeczywistego odstępu numerem pomiaru ani odtworzyć zamrożonego M03. | Scientific Use, level 1; H1 NO-GO dla 1–4 h, M04 NO-GO dla docelowego estymandu; DEFER dla odrębnego indeksowanego benchmarku motywacji/zachowania lub dziennej regulacji. |

**Rozstrzygnięcie:** brak GO dla docelowego empirycznego M04; nie występować o dane na potrzeby obecnego estymandu. Najbardziej obiecujący jest S1, lecz wyłącznie warunkowo dla odrębnego pytania lub H1 po sprawdzeniu czasu, pozycji i praw. Nie utożsamiać motywacji z M03, natężenia zachowania z inicjacją ani kontaktu z okazją. Kodbook S2 dokumentuje usunięcie dat, nie dowodzi dostępności czasów w innym wydaniu. Brak uprawnień do importu danych. Wymogi #76 dla pozostałych kandydatów pozostają otwarte; żadne zgody nie zostały rozszerzone.

**Minimalna ścieżka T02:** najpierw syntetyczny smoke test z istniejącego measurement_plan.md; niezależnie przejrzeć publiczny codebook S1 pod kątem A1/A2, okresu retrospekcji zachowania, O1/Y1, czasu końca i otwarcia, braków oraz par. Przy braku któregokolwiek niezbędnego pola utrzymać DEFER/NO-GO. Nie pobierać rekordów i nie projektować nowego badania empirycznego bez decyzji właściciela.

## S1: weryfikacja publicznego codebooka 2026-12-24

Źródło: [ZPID, Zygar et al., v2.1.0](https://rdc-psychology.org/en/zygar_2018), sekcje Codebook (kb3 i kb4, pierwsza strona) oraz Files. Nie pobrano rekordów ani archiwum.

| Pole | Mapowanie i ograniczenie |
| --- | --- |
| person_id / dyad_id | `code_new` / `paarid`; katalog opisuje tabelę łączącą, bez weryfikacji rekordów. |
| observation_time | `Day`, `EventIndex` dają porządek; `EventStartTime`, `EventStartedTime`, `EventCompletedTime` ustawiono na NA. |
| scheduled delay | `event.lag` oznacza opóźnienie startu względem planu, nie odstęp między pomiarami. |
| missingness_status | `Var.8`: 1 ukończony, 0 przerwany lub pominięty; NA brak. `EventState` w kb3 opisuje status, bez potwierdzonych kategorii. |
| baseline adjacent traits | Katalog wymienia PACT, ABC of Social Desires, CSI i Unified Motive Scales; brak równoważności z M03. |
| A1/A2, O1/Y1 | Dokładne pozycje, skale i okres retrospekcji pozostają niezweryfikowane. |

Dostęp: katalog oznacza również codebooki i materiały pozycji jako Sharing Level 1 (Scientific Use); nie potwierdzono pełnych warunków umowy ani prawa redystrybucji. Nie występowano o dostęp.

Decyzja dla tego wydania: H1 NO-GO (zamiast DEFER) dla rzeczywistego odstępu 1–4 h, ponieważ wymagane zegary usunięto; M04 primary NO-GO pozostaje, benchmark odrębny DEFER. Nie wnioskować o innych wydaniach. Zgodnie z bramką czasową zakończono screening S1 dla docelowego estymandu; brak pełnego mapowania pozycji nie stanowi dowodu ich nieistnienia. T02 PARTIAL, PLANNED; #76 pozostaje otwarte dla pozostałych kandydatów.

## Ocena wariantów 2026-12-31 (ASSESS, wyłącznie metadane)

Wybór dotyczy wykonalności odroczonego M04 ESM, nie aktywnego syntetycznego benchmarku. Ponowne sprawdzenie objęło publiczną dokumentację, bez dostępu do rekordów uczestników. [pairfam 14.2](https://www.pairfam.de/fileadmin/user_upload/redakteur/publis/Dokumentation/Manuals/QuickGuide_en_pairfam_Release_14.2.pdf) i [UKHLS](https://www.understandingsociety.ac.uk/wp-content/uploads/documentation/user-guides/6614_main_survey_user_guide.pdf#page=6) mają fale roczne; [MIDUS NSDE](https://midus.wisc.edu/midus2/project2/) pomiary dzienne. NO-GO dla docelowego rzeczywistego lagu 1–4 h. [S1 v2.1.0](https://rdc-psychology.org/en/zygar_2018) i [S2](https://rdc-psychology.org/en/zygar-hoffmann_2020) mają znaczniki czasu rozpoczęcia/końca albo zaplanowania niedostępne w opublikowanych codebookach. ZPID cytuje S2 jako v2.0.1, podczas gdy [opis PsychArchives](https://www.psycharchives.org/en/item/462cca50-c183-49c7-b5e0-041647cf6458) wskazuje v2.0.0; nie utożsamiano wydań, nie pobierano plików. NO-GO dla docelowego lagu na podstawie dostępnej dokumentacji, nie dla każdego możliwego wydania.

| Dodatkowy kandydat | Deklarowany zakres i dostęp | Rozstrzygnięcie |
| --- | --- | --- |
| [Zygar-Hoffmann et al. 2025, v1.0.0](https://rdc-psychology.org/en/zygar-hoffmann_2025), DOI 10.5160/psychdata.znce21em06 | 267 osób bazowo, 191 ESM, 28 dni, 3 pomiary/dzień i zdarzenia konfliktowe; Scientific Use Level 1. Publiczny codebook: pingDate/eventStart ustawione jako brakujące. | NO-GO dla obecnych H1/M04 (rzeczywisty lag, zgodność M03 i O1/Y1 nieustanowiona); DEFER dla osobnego pytania o regulację emocji. |
| [Rentzsch et al. 2022 Study 2](https://www.psycharchives.org/en/item/9cf18669-e1be-4fda-ae93-ec0633030b94), DOI 10.23668/psycharchives.7048 | 139 par, 7 dni ESM, percepcja wspólnych sytuacji i satysfakcja, publiczne materiały CC-BY 4.0. | DEFER dla odrębnego benchmarku. Metadane nie ustanawiają M03/O1/Y1, rzeczywistego lagu ani pełnego mianownika osób i okazji. Brak GO dla bieżącego estymandu. |

**Porównanie ścieżek:** wtórne dane zmniejszają koszt rekrutacji, ale nie pozwalają zastąpić brakujących konstruktów indeksami pomiarowymi i nie zapewniają niezależnego pełnego odniesienia przy MNAR. Nowe ESM umożliwiłoby zaprojektowanie czasu, pomiaru okazji i działania oraz mianownika; historyczny harmonogram 14 dni × 4 daje 56 zaplanowanych pomiarów/osobę, a ostateczne N, koszt, rezygnacja, obciążenie i licencje pozostają niezakwalifikowane. ESM nie usuwa automatycznie nieobserwowalności MNAR. Dla aktywnego celu metodologicznego syntetyczny benchmark pozostaje oddzielnym, najtańszym naukowo uzasadnionym rozwiązaniem, bo pełne odniesienie i mechanizm braków są znane w generatorze.

**Wynik ASSESS:** 7 kandydatur, 0 zakwalifikowanych GO dla oryginalnego M04/H1; 6 niezgodnych z wymogiem obecnego czasu, 1 DEFER dla odrębnego pytania. Nie inicjować dostępu do danych ani nowego ESM. Pierwotne ESM pozostaje DEFER do uzasadnionej decyzji o aktywacji i odrębnych zgód etycznych, prawnych, pomiarowych i budżetowych. W pierwszej kolejności realizować T02 syntetyczne zgodnie z istniejącymi progami i planem; nie zmieniać estymandu, statusów T/PUB ani hipotez. Screening nie jest przeglądem systematycznym ani dowodem, że adekwatne dane nie istnieją.
