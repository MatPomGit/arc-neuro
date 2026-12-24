# ROADMAP — MSC-ADHD-P01 — Gra zamkniętej pętli: wyzwanie, regulacja i powrót do celu u dzieci z ADHD

Kanoniczny rejestr planu i dowodów; Issues dla usterek i zależności.

Plan prospektywny: [projekt](study.md), [manuskrypt](main.tex), [#45](https://github.com/MatPomGit/arc-neuro/issues/45). Sprawdź dowody; bez duplikacji Issues i zmiany zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P01 | Macierz dowodów i GO/NO-GO | brak | GO |
| T02 | Zdefiniować kwalifikowane epizody wyzwania, okna referencyjne i recovery; zamrozić miarę i zasady cenzorowania. | Zapisane definicje, estymand i plan analizy | T01 GO | PARTIAL |
| T03 | Zbudować deterministyczny replay gry i testy zgodności pomiaru; oddzielić kalibrację od efektu interwencji. | Reprodukowalny kod Python, konfiguracja i testy | T02 | BLOCKED |
| T04 | Opracować protokół współprojektowania i wykonalności; po zgodach przeprowadzić pilotaż z randomizacją i komparatorem. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | BLOCKED |
| T05 | Oszacować efekt według zamrożonego estymandu; oddzielić wynik pilotażu od ewentualnego badania potwierdzającego. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

T02: [projekt](study.md), SAP i manuskrypt 0.1.1; granice braków sond w SAP (`c4d6c4998b7b3bc4d92216a61e4f08144d4a5ab2`), test algebraiczny syntetyczny PASS; kalibracja, odbiór i zamrożenie otwarte.

T02 (13 XII): [kalibracja, §11.1–11.2](contracts/docs/recovery_metric_calibration_plan.md), [PR #138](https://github.com/MatPomGit/arc-neuro/pull/138): E5-138-01/02, braki końcówki, skrajne bramki siatki; 9 testów syntetycznych PASS. Bez zamrożenia.

T02 (14 XII): [§16 planu kalibracji](contracts/docs/recovery_metric_calibration_plan.md) — syntetyczne obliczenie obwiedni 30 s, Python PASS; 10 prób nominalnie i 11 po pojedynczej delecji. Sekwencyjne 1800 ms nie spełnia minimum. Rzeczywisty dry-run i bezpieczeństwo nadal wymagane; PARTIAL.

## Ustalenia historyczne (2026-11-30/12-01)

Wstępny audyt NOT_VERIFIED: Signal Gate, dzieci 8–12 lat, kandydat EDI Reactivity, GO koncepcyjne. Pierwotna macierz niedostępna. Polska walidacja, zamrożenie i pomiary niepotwierdzone.

## Zachowane kryteria szczegółowe

- T02: kwalifikacja epizodów, dopasowane referencje, kandydaci miary recovery, nieważne/brakujące/cenzorowane obserwacje, psychometria wyniku zewnętrznego. Zamrożenie po kalibracji i wyjaśnieniu praw.
- T04: Phase 0, kalibracja pomiarowa i współprojektowanie z dziećmi; kwalifikacja, reguły przerwania, analiza; przed kontaktem zgody, zachować wyniki negatywne. Wykonalność: rekrutacja, retencja, bezpieczeństwo, GO/AMEND/STOP; badanie po zgodach i odbiorze urządzeń, dowody wykonania.
- T04–T05: pilotaż randomizowany, komparator, alokacja, wierność, estymandy, brakujące dane i reprodukowalna analiza po bramkach wykonalności i etyki.
- Osobny protokół potwierdzający: główny wynik, uzasadnienie liczebności i analiza na podstawie wykonalności, bez syntetycznych twierdzeń o skuteczności.

## T01. Audyt dowodów i wykonalności (2026-12-02)

Podstawa: arc-neuro `13a51a9e9018313f85d8d7fdb938a6e1acff3009`, arc-xr `9aafd33d065e755e75a92426c9a3ca64c6e22161`. E4 (02 XII): wyszukiwarka WWW, rekordy PubMed i wydawców, abstrakty i fragmenty pełnych tekstów; bez systematycznej selekcji i RoB. Zapytania: Remberk Focus Calm ADHD 1908545 2026; 37698941 frustration response regulation ADHD 63; 10.2196/60937 Lin Chang search February 2025; 10.2196/59124 MOON ADHD 76; 42275637 Neuro World ADHD adaptive difficulty; 42138030 EDI self report age 11; 10.3389/fpsyt.2021.591906 RAGE control anger; 36561637 Groves central executive training ADHD emotion regulation; Emotion Dysregulation Inventory Polish validation Polish translation EDI Mazefsky. Log E2 nieodtworzony.

| Źródło | Dowód | Ograniczenie dla P01 |
| --- | --- | --- |
| Kollins i in. (2020), [PMID 33334505](https://pubmed.ncbi.nlm.nih.gov/33334505/) | RCT AKL-T01, wiek 8–12, TOVA. | Adaptacyjna gra ADHD nie jest nowością; uwaga nie jest regulacją emocji. |
| Groves i in. (2022), [PMID 36561637](https://pubmed.ncbi.nlm.nih.gov/36561637/) | RCT CET vs ICT, 94 dzieci ADHD 8–13. | Dwa aktywne treningi, bez kontroli pasywnej. |
| Ducharme i in. (2021), [DOI](https://doi.org/10.3389/fpsyt.2021.591906) | RAGE-Control z HR, trening gniewu vs sham; efekt ekspresji, nie odczuwanego gniewu. | Nie walidacja T_rec ani wyłącznie ADHD. |
| Mightier (2023), [PMID 37204317](https://pubmed.ncbi.nlm.nih.gov/37204317/) | RCT gry z biofeedbackiem HR na obozie. | Inna populacja i kontekst. |
| Pilot relaksacji (2024), [PMID 39441503](https://pubmed.ncbi.nlm.nih.gov/39441503/) | 39 osób 7–17 lat z nasilonym gniewem, kontrola bez zatrzymania gry przy wzroście HR. | Bliski precedens pętli regulacji, nie dowód dla ADHD 8–12. |
| MOON (2025), [DOI](https://doi.org/10.2196/59124) | RCT N=76; farmakoterapia w obu grupach, kontrola bez gry; główna hipoteza SDQ niepotwierdzona. | Nie zakładać skuteczności ani transferu. |
| Lin i Chang (2025), [DOI](https://doi.org/10.2196/60937) | Przegląd gier ADHD; wyszukiwanie I 2024 i II 2025. | Heterogeniczność; brak najnowszych badań. |
| STAR RUCKUS (2026), [DOI](https://doi.org/10.1038/s41746-026-02721-3) | RCT 122 dzieci 6–12, adaptacyjny trening wielozadaniowy, sham. | Sama adaptacja trudności nie jest luką. |
| Regulacja trudności (2026), [PMID 42275637](https://pubmed.ncbi.nlm.nih.gov/42275637/) | Post hoc Neuro-World, n=35 z ramienia interwencji; adaptacja i związki z objawami. | Związek obserwacyjny, nie efekt samego kontrolera. |
| Frustration Response and Regulation (2024), [PMID 37698941](https://pubmed.ncbi.nlm.nih.gov/37698941/) | N=63; 18 dodatnich przesiewów ADHD, nie diagnoz. Efekt recovery FGNG napędza CI+ADHD+. | Recovery ma precedens; nie uogólniać. |
| Neural Correlates (2017), [PMID 28500470](https://pubmed.ncbi.nlm.nih.gov/28500470/) | Bloki baseline, frustration, suppression, recovery u dzieci 4–7 z objawami ADHD i bez nich. | Inny wiek, ERP, brak walidacji Signal Gate. |
| Mazefsky i in. (2018, 2021), [PMID 29624893](https://pubmed.ncbi.nlm.nih.gov/29624893/), [PMID 31910035](https://pubmed.ncbi.nlm.nih.gov/31910035/) | EDI Reactivity/Dysphoria, IRT i późniejsza próba reprezentatywna. | Polska walidacja i responsywność w ADHD 8–12 niepotwierdzone. |
| Remberk i in. (27 XI 2026), [DOI](https://doi.org/10.3389/fpsyt.2026.1908545) | Focus&Calm: adaptacja VR, oddech, wizualny biofeedback, ruch. 23 randomizowanych, 21 ukończyło (7 VR/14 kontrola aktywna). | Brak istotnych różnic między grupami; analiza kończących, 1 rezygnacja VR z zawrotami/bólem głowy; szkody niesystematycznie oceniane. |
| Mazefsky i in. (2026), [PMID 42138030](https://pubmed.ncbi.nlm.nih.gov/42138030/) | EDI-SR od 11 lat ([NIMH](https://nda.nih.gov/data_structure_history.html?short_name=emdi01)). | Nie zastępuje EDI informanta dla całego wieku 8–12. |

Odrębność: [P01 na base SHA](https://github.com/MatPomGit/arc-neuro/tree/13a51a9e9018313f85d8d7fdb938a6e1acff3009/manuscripts/MSC-ADHD-P01) (sections/05_measurement_framework.tex, 07a_estimand_robustness.tex, contracts/docs/phase0_protocol.md, outcome_measure_audit.md): stacjonarny Signal Gate, kwalifikacja przed zmianą reguły, referencja reguły docelowej, strategia, recovery, wspólna próba pomiarowa. [P04 na base SHA](https://github.com/MatPomGit/arc-xr/tree/9aafd33d065e755e75a92426c9a3ca64c6e22161/manuscripts/MSC-ADHD-P04) (ROADMAP.md i contracts/docs/study_protocol.md): kontrasty stacjonarny/ucieleśniony bez AR/AR, osobny transfer kontekstu; starszy kontrakt obejmuje też pilot core. Rozdzielić pytania, estymandy i analizy; wspólna próba nie jest replikacją. Focus&Calm ogranicza nowość obu prac, nie testuje estymandu Signal Gate. P04 nie blokuje dokumentacyjnego T02.

Kandydacka luka: prospektywna kwalifikacja przełączenia reguły, dopasowana referencja, ograniczony czas recovery, identyczny probe obu ramion i niezależny wynik zewnętrzny. Nie deklarować pierwszeństwa. T_rec oznacza powrót zachowania do kryterium, nie bezpośrednią zmianę emocji; konkurencyjne wyjaśnienia to uczenie reguły, praktyka motoryczna, spontaniczny powrót i oczekiwania. Zachować kontrolę bez przełączenia, jeśli wykonalna, test zakłócenia oraz brak retrospektywnej selekcji według odpowiedzi.

EDI: brak odnalezionej polskiej walidacji nie dowodzi jej nieistnienia. Joint Commission wskazuje domenę publiczną, lecz formularz EDI zawiera zastrzeżenie praw. U właściciela ustalić wersję, warunki tłumaczenia i scoring, bez domniemania zgody.

Decyzja: GO dla dokumentacyjnego T02. Istniejące kontrakty porównać, nie powielać; oddzielić zamrożenie planu od empirycznego zamrożenia miary po kalibracji. NO-GO dla rekrutacji, akwizycji, zamrożenia niezwalidowanej miary, deklaracji klinicznych i publikacji. Issue #45 otwarte. ST-07 i zależności programowe niezweryfikowane według study.md. Historycznie checkout/audit-live UNAVAILABLE; E4 ich nie uruchamia, kalibracja NOT_RUN. CI osobno w PR. ACTIVE bez zmian; F01–F04 odebrane zakresowo, T01 GO. E5 całego PR i pełny CI osobno.


## Decyzja audytu 2026-12-13

Retain B as the default behavioral feature model, delta=0.50 and w=3 as the nominated engineering candidate; the existing six-pair and four-model gates remain authoritative, not a freeze. Timing enrichment requires a demonstrated measurement failure that it resolves. Nominate a 30 s monitoring-anchored horizon, conditional on a dry-run proving eight valid trials and three consecutive computable updates can occur strictly before closure, the common probe budget and safety approval. If timing cannot be supported, revise the horizon prospectively before an independent round, not based on observed recovery. Plan 20 child-caregiver dyads in Phase 0 (two rounds of 10, subject to safety stop), 40 children for Phase 1 feasibility, neither an efficacy sample. Select caregiver-rated EDI Reactivity as the single provisional external endpoint for later trial planning, with independent teacher or blinded behavioral corroboration where feasible; not ERICA, BRIEF2 ERI or broad CBCL dysregulation as interchangeable substitutes. The published EDI evidence supports the candidate (10.1002/aur.1947; 10.1080/15374416.2019.1703710); Polish ADHD-specific measurement and longitudinal responsiveness are not established by those studies. Before endpoint freeze verify rights, exact version, scoring, Polish adaptation, age-specific validity, responsiveness and burden; absent adequate evidence defer definitive trial rather than substitute a score after seeing outcomes. Phase 2/3 N depends on endpoint qualification and precision. No recruitment or freeze.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** badanie lub walidacja metodologiczna zgodnie z zakresem zaakceptowanych dowodów. Bramka wejściowa: T06; zamrożony estymand powrotu do celu; oddzielić pilotaż od badania potwierdzającego. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |


T02 (24 XII): [uzupełnienie audytu EDI](contracts/docs/outcome_measure_audit.md), commit `31d58ecdcd40e3cbed41f40cda54394530d878cf`. Zachowano kandydaturę krótkiej skali Reactivity; DOI 10.1002/aur.1947 i PMID 31910035 nie potwierdzają polskiej adaptacji. Prawa do tłumaczenia, dokładny scoring i polska responsywność pozostają nierozstrzygnięte. PARTIAL; bez zamrożenia i nowych badań.
