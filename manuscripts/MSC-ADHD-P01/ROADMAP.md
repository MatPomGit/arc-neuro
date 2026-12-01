# ROADMAP — MSC-ADHD-P01 — Gra zamkniętej pętli: wyzwanie, regulacja i powrót do celu u dzieci z ADHD

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: [#45](https://github.com/MatPomGit/arc-neuro/issues/45), niniejszy plan. Sprawdź bieżący stan i dowody przed wykonaniem; nie powielaj Issues. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P01 | Macierz dowodów i GO/NO-GO | brak | REVIEW_PENDING |
| T02 | Zdefiniować kwalifikowane epizody wyzwania, okna referencyjne i recovery; zamrozić miarę i zasady cenzorowania. | Zapisane definicje, estymand i plan analizy | T01 GO | BLOCKED |
| T03 | Zbudować deterministyczny replay gry i testy zgodności pomiaru; oddzielić kalibrację od efektu interwencji. | Reprodukowalny kod Python, konfiguracja i testy | T02 | BLOCKED |
| T04 | Opracować protokół współprojektowania i wykonalności; po zgodach przeprowadzić pilotaż z randomizacją i komparatorem. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | BLOCKED |
| T05 | Oszacować efekt według zamrożonego estymandu; oddzielić wynik pilotażu od ewentualnego badania potwierdzającego. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: odbiór macierzy T01; T02 po pozytywnym odbiorze. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Ustalenia wstępne T01/T1 (2026-11-30/12-01)

Wstępnie rozpatrywano adaptacyjną grę zamkniętej pętli dla dzieci w wieku 8–12 lat, Signal Gate jako mechanizm pomiarowy i EDI Reactivity jako kandydacki wynik. Polska walidacja narzędzia, zamrożenie protokołu i wyniki empiryczne nie zostały potwierdzone. Do zamknięcia T01 konieczna weryfikacja nowości i zależności wobec P04. GO dla prac koncepcyjnych i metodologicznych, NO-GO dla rekrutacji, pomiarów i wniosków o skuteczności klinicznej.

Zachowano wyłącznie dostępne streszczenie wcześniejszego przeglądu dokumentacyjnego. Pełna macierz dowodów i pierwotne materiały nie są dostępne; aktualny audyt źródeł i testy nie zostały wykonane. Notatka nie zmienia kryteriów odbioru, statusu naukowego ani zgód.

## Kryteria szczegółowe zachowane w konsolidacji

- Core measurement and endpoint freeze: Specify eligible challenge events, matching reference windows, recovery feature candidates, invalid/missing/censored observations and external endpoint psychometrics. Freeze only after measurement calibration and rights clearance.
- Phase 0 and co-design protocol: Prepare measurement-only calibration and child-centered co-design protocol, eligibility, stopping rules and analysis. Obtain required approvals before participant contact; preserve negative results.
- Core feasibility study: Define feasibility endpoints, recruitment and retention criteria, safety and GO/AMEND/STOP rules. Conduct only after approvals and device acceptance; record actual evidence.
- randomized pilot and analysis: Specify comparator, allocation, fidelity, estimands, missingness and reproducible analysis; conduct only after feasibility and ethics gates.
- confirmatory trial protocol: Develop a separately gated confirmatory protocol, primary endpoint, sample-size justification and analysis plan informed by feasibility evidence, not synthetic efficacy claims.

Stan: NOT_VERIFIED do czasu weryfikacji dowodów w odpowiednich etapach. Nie jest to dodatkowa kolejka.

## T01. Audyt dowodów i wykonalności (2026-12-02)

Podstawa: arc-neuro `13a51a9e9018313f85d8d7fdb938a6e1acff3009`, arc-xr `9aafd33d065e755e75a92426c9a3ca64c6e22161`. Celowana kwerenda PubMed i wydawców: ADHD children serious game emotion regulation frustration recovery adaptive closed loop; RAGE Control heart rate biofeedback; ADHD children frustration recovery challenge; EDI Polish validation; STARS ADHD. Abstrakty i fragmenty pełnych tekstów, bez przeglądu systematycznego i oceny RoB.

| Źródło | Dowód | Ograniczenie dla P01 |
| --- | --- | --- |
| Kollins i in. (2020), [PMID 33334505](https://pubmed.ncbi.nlm.nih.gov/33334505/) | RCT AKL-T01, wiek 8–12, TOVA. | Adaptacyjna gra ADHD nie jest nowością; uwaga nie jest regulacją emocji. |
| Groves i in. (2022), [PMID 36561637](https://pubmed.ncbi.nlm.nih.gov/36561637/) | RCT CET vs ICT, 94 dzieci ADHD 8–13, regulacja emocji. | Związek treningu wykonawczego i regulacji jest już badany. |
| Ducharme i in. (2021), [DOI](https://doi.org/10.3389/fpsyt.2021.591906) | RAGE-Control z biofeedbackiem HR, trening gniewu vs sham. | Bezpośredni precedens gry wymagającej regulacji; nie walidacja T_rec ani wyłącznie ADHD. |
| Mightier (2023), [PMID 37204317](https://pubmed.ncbi.nlm.nih.gov/37204317/) | RCT gry z biofeedbackiem HR na obozie. | Inna populacja i kontekst. |
| Pilot relaksacji (2024), [PMID 39441503](https://pubmed.ncbi.nlm.nih.gov/39441503/) | 39 osób 7–17 lat z nasilonym gniewem, kontrola bez zatrzymania gry przy wzroście HR. | Bliski precedens pętli regulacji, nie dowód dla ADHD 8–12. |
| MOON (2025), [DOI](https://doi.org/10.2196/59124) | RCT gry na regulację emocji w ADHD, główna hipoteza zmiany SDQ niepotwierdzona. | Nie zakładać skuteczności ani transferu. |
| Lin i Chang (2025), [DOI](https://doi.org/10.2196/60937) | Przegląd gier ADHD, wyszukiwanie do I 2024. | Heterogeniczność; brak nowszych badań. |
| STAR RUCKUS (2026), [DOI](https://doi.org/10.1038/s41746-026-02721-3) | RCT 122 dzieci 6–12, adaptacyjny trening wielozadaniowy, sham. | Sama adaptacja trudności nie jest luką. |
| Regulacja trudności (2026), [PMID 42275637](https://pubmed.ncbi.nlm.nih.gov/42275637/) | Wtórna analiza RCT, adaptacja na podstawie trafności i związki z objawami. | Związek obserwacyjny, nie efekt samego kontrolera. |
| Frustration Response and Regulation (2024), [PMID 37698941](https://pubmed.ncbi.nlm.nih.gov/37698941/) | Trudności recovery FGNG w podgrupie przewlekłej drażliwości z ADHD. | Recovery ma precedens; podgrupa nie reprezentuje wszystkich ADHD. |
| Neural Correlates (2017), [PMID 28500470](https://pubmed.ncbi.nlm.nih.gov/28500470/) | Bloki baseline, frustration, suppression, recovery u dzieci 4–7 z objawami ADHD i bez nich. | Inny wiek, ERP, brak walidacji Signal Gate. |
| Mazefsky i in. (2018, 2021), [PMID 29624893](https://pubmed.ncbi.nlm.nih.gov/29624893/), [PMID 31910035](https://pubmed.ncbi.nlm.nih.gov/31910035/) | EDI Reactivity/Dysphoria, IRT i późniejsza próba reprezentatywna. | Polska walidacja i responsywność w ADHD 8–12 niepotwierdzone. |

Odrębność: [pomiar P01](sections/05_measurement_framework.tex), [estymand](sections/07a_estimand_robustness.tex), [Phase 0](contracts/docs/phase0_protocol.md) i [audyt miar](contracts/docs/outcome_measure_audit.md) dokumentują rdzeń stacjonarny: kwalifikacja przed zmianą reguły Signal Gate, osobna referencja reguły docelowej, strategia i powrót do celu, wspólny probe i warunkowa kalibracja. [P04, roadmapa](https://github.com/MatPomGit/arc-xr/blob/9aafd33d065e755e75a92426c9a3ca64c6e22161/manuscripts/MSC-ADHD-P04/ROADMAP.md): kontrasty stacjonarny/ucieleśniony bez AR/AR i osobne randomizowane badanie transferu kontekstu. [Starszy kontrakt P04](https://github.com/MatPomGit/arc-xr/blob/9aafd33d065e755e75a92426c9a3ca64c6e22161/manuscripts/MSC-ADHD-P04/contracts/docs/study_protocol.md) obejmuje też szeroki pilot core i wspólne miary: ryzyko nakładania. Rozdzielić pytania, estymandy i zbiory analiz; wspólna próba nie jest niezależną replikacją. P04 nie blokuje dokumentacyjnego T02 P01.

Kandydacka luka: prospektywna kwalifikacja przełączenia reguły, dopasowana referencja, ograniczony czas recovery, identyczny probe obu ramion i niezależny wynik zewnętrzny. Nie deklarować pierwszeństwa. T_rec oznacza powrót zachowania do kryterium, nie bezpośrednią zmianę emocji; konkurencyjne wyjaśnienia to uczenie reguły, praktyka motoryczna, spontaniczny powrót i oczekiwania. Zachować kontrolę bez przełączenia, jeśli wykonalna, test zakłócenia oraz brak retrospektywnej selekcji według odpowiedzi.

Decyzja: warunkowe GO dla dokumentacyjnego T02 po odbiorze T01. Istniejące kontrakty porównać, nie powielać; oddzielić zamrożenie planu od empirycznego zamrożenia miary po kalibracji. NO-GO dla rekrutacji, akwizycji, zamrożenia niezwalidowanej miary, deklaracji klinicznych i publikacji. Issue #45 otwarte. ST-07 i zależności programowe niezweryfikowane według study.md. Lokalny checkout i audit-live UNAVAILABLE (DNS github.com); odczyt GitHub działa. Testy repozytorium i kalibracja NOT_RUN. ACTIVE bez zmian; T01 REVIEW_PENDING, T02 BLOCKED.
