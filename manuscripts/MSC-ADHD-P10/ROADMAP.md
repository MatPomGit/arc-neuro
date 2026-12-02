# ROADMAP — MSC-ADHD-P10 — Wnioskowanie o czasie recovery przy cenzorowaniu i niepełnej obserwacji

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md), [MSC-ADHD-R01](../MSC-ADHD-R01/ROADMAP.md). Sprawdź bieżący stan i dowody przed wykonaniem; nie powielaj Issues. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P10 | Macierz dowodów i GO/NO-GO | brak | REVIEW_PENDING |
| T02 | Zdefiniować czas do recovery, początek ryzyka, cenzorowanie i zdarzenia konkurencyjne. | Zapisane definicje, estymand i plan analizy | T01 GO | BLOCKED |
| T03 | Zaimplementować estymatory czasu do zdarzenia oraz symulację informacyjnego cenzorowania i niepełnej obserwacji. | Reprodukowalny kod Python, konfiguracja i testy | T02 | BLOCKED |
| T04 | Porównać obciążenie i pokrycie przedziałów względem znanej prawdy; ustalić scenariusze nieidentyfikowalne. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | BLOCKED |
| T05 | Opracować analizę wrażliwości i warunki zastosowania do danych empirycznych. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: odbiór macierzy T01; T02 po pozytywnym odbiorze. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01. Macierz dowodów i wykonalność (2026-12-02)

Podstawa: main `13a51a9e9018313f85d8d7fdb938a6e1acff3009`, PR #112 `72ca1eab31ddb9a0ced4ebccff26d062ccbc7f45`. Kwerenda celowana, nie systematyczna: rekordy PubMed, abstrakty i fragmenty stron wydawców/PMC. Zapytania: Austin Lee Fine 2016 competing risks cumulative incidence Kaplan Meier overestimate; competing risks informative censoring sensitivity analysis simulation IPCW cumulative incidence interval censoring; ADHD frustration recovery time task abandonment emotion regulation children recovery latency study; time to task resumption interruption survival analysis task abandonment recovery latency competing risks; Graf Schmoor Sauerbrei Schumacher 1999 Brier score censoring Gerds Schumacher 2006; 37698941 frustration response regulation ADHD recovery; Morris White Crowther 2019 using simulation studies evaluate statistical methods ADEMP Monte Carlo standard error; competing risks interval censored data cumulative incidence nonparametric estimator interval censoring competing risks Hudgens; competing risks Brier score Schoop Graf competing risk prediction accuracy; Graf Schmoor Sauerbrei Schumacher 1999 assessment comparison prognostic classification schemes survival data 10474158; competing risks dependent censoring nonidentifiability sensitivity analysis bounds censoring survival data.

| Źródło | Dowód i ograniczenie |
| --- | --- |
| Austin i in. (2016), [PMID 26858290](https://pubmed.ncbi.nlm.nih.gov/26858290/) | CIF zamiast 1−KM przy zdarzeniach konkurencyjnych; przewaga asymptotyczna przy właściwych założeniach, nie gwarancja każdego małego zbioru. |
| Metaanaliza (2018), [PMID 29045808](https://pubmed.ncbi.nlm.nih.gov/29045808/) | Zawyżanie ryzyka przez KM w badaniach klinicznych; nie oszacowanie wielkości błędu recovery. |
| Graf i in. (1999), [PMID 10474158](https://pubmed.ncbi.nlm.nih.gov/10474158/) | Ocena błędu prognoz przeżycia; Brier nie jest miarą obciążenia CIF. |
| Gerds i Schumacher (2006), [PMID 17240660](https://pubmed.ncbi.nlm.nih.gov/17240660/) | Ważenie błędu predykcji przy cenzorowaniu zależnym od obserwowanych kowariant; nie dowód dla nieobserwowanych przyczyn utraty. |
| Hudgens i in. (2001), [PMID 11252621](https://pubmed.ncbi.nlm.nih.gov/11252621/) | NPMLE CIF dla danych przedziałowych; nie utożsamiać przedziału z dokładnym czasem zdarzenia. |
| IPCW (2026), [PMID 43000029](https://pubmed.ncbi.nlm.nih.gov/43000029/) | Ważony Aalen–Johansen w zależnym cenzorowaniu przy obserwowanych kowariatach; istnieją precedensy symulacyjne. |
| Regression Survival Analysis with an Assumed Copula (2008), [PMC4037927](https://pmc.ncbi.nlm.nih.gov/articles/PMC4037927/) | Zależne cenzorowanie bez dodatkowej informacji nieidentyfikowalne; analiza wrażliwości zależna od założeń. |
| Morris i in. (2019), [DOI](https://doi.org/10.1002/sim.8086) | ADEMP, bias, pokrycie, błąd Monte Carlo; nie przesądza parametrów symulacji. |
| Simulation Studies for Methodological Research in Psychology (online 2024), [PMID 39541533](https://pubmed.ncbi.nlm.nih.gov/39541533/) | ADEMP w psychologii; nie ustanawia nowości metod P10. |
| Frustration Response and Regulation (2024), [PMID 37698941](https://pubmed.ncbi.nlm.nih.gov/37698941/) | Utrzymujące się trudności w fazie recovery w podgrupie CI+ADHD; nie walidacja czasu do poprawnego powrotu. |
| Recovering from an interruption (2013), [PMID 23795978](https://pubmed.ncbi.nlm.nih.gov/23795978/) | Czas wznowienia i poprawność są odrębne; nie kliniczny punkt końcowy ADHD. |

### Granice odrębności

- [P01](../MSC-ADHD-P01/ROADMAP.md): interwencja, kalibracja i miara recovery; T02 zablokowane. P10 nie ustala klinicznego progu i nie estymuje efektu interwencji.
- [R01](../MSC-ADHD-R01/ROADMAP.md): przegląd miar oraz T04 benchmark dryfu, szumu, braków i cenzorowania. Ryzyko duplikacji realne. R01 zachowuje syntezę i odporność definicji/pomiaru, P10 koncentruje się na CIF przy terminalnym porzuceniu, identyfikowalności i pokryciu dla wspólnego estymandu. Nie powielać eksperymentów; współdzielić wyniki z proweniencją. Jeżeli R01 realizuje identyczny kontrast i scenariusze, połączyć wyniki zamiast osobnej publikacji. T01 R01 NOT_VERIFIED.
- [S02](../MSC-ADHD-S02/study.md): definicja zdarzeń i deterministyczny replay. Kontrakt recovery przed kalibracją; P10 analizuje zdefiniowane zdarzenia, nie implementuje ponownie klasyfikatora.
- [P08](../MSC-ADHD-P08/study.md): odroczony transfer i braki obserwacji w badaniu uczestników, nie benchmark CIF. P05 dotyczy synchronizacji i utraty okien EEG. Nie powielać analiz.
- P10 study.md nie podaje wyniku głównego, ale main.tex i study.yaml wskazują bezwzględne obciążenie estymacji CIF do 30 s. Uzgodnić w T02 bez zmiany H1; wersja 1.0.0 szkicu w main.tex nie dowodzi zatwierdzenia. Horyzont 30 s nie jest klinicznie zwalidowany.

### Decyzja i minimalny zakres

Warunkowe GO dla T02 po odbiorze T01: wyłącznie badanie metodologiczne na danych syntetycznych. Nowość aplikacyjna potencjalna, nie wykazana jako pierwszeństwo. H1 dotyczy znanej własności metod przy niezależnym cenzorowaniu, nie nowego twierdzenia. Wartość dodana: warunki wiarygodnego wnioskowania o recovery przy terminalnym porzuceniu i lukach obserwacji. Nie rozbudowywać katalogu estymatorów bez potrzeby.

Kandydat do T02: F_R(30)=P(T≤30,J=R) dla kwalifikowanych epizodów od ustalonego początku ryzyka. Rozróżnić poprawny powrót, definitywne porzucenie uniemożliwiające dalszy powrót w tym epizodzie, pełne okno bez zdarzenia, utratę obserwacji i przedział niepewności czasu. Brak zapisu nie jest dowodem porzucenia ani braku powrotu. Przy możliwości wznowienia doprecyzować terminalność. W T02 ustalić pierwszeństwo zdarzeń, horyzont i jednostkę analizy oraz obsługę powtarzanych epizodów.

Minimalny benchmark T03–T04: znana prawda generatora, 1−KM jako komparator, Aalen–Johansen dla dokładnych czasów i niezależnego cenzorowania, kontrola bez zdarzeń konkurencyjnych, cenzorowanie zależne od obserwowanej zmiennej (IPCW przy dodatniości i adekwatnym modelu), scenariusz zależności od nieobserwowanej zmiennej oraz luki/przedziały. W ostatnich dwóch przypadkach nie wymuszać punktowej identyfikacji przez przypisanie pozornej dokładności; rozważyć granice i analizę wrażliwości. Raportować bezwzględne obciążenie |średnia estymat − prawda|, znak bias, pokrycie, MCSE i nieudane replikacje. Parametry i metody przedziałów określi T02; nie zamrożono ich tutaj.

Wykonalność syntetyczna: Python na CPU, bez sprzętu, aplikacji, danych osobowych i wydatków. NO-GO dla danych empirycznych, kwalifikacji klinicznej, rekrutacji, publikacji i samodzielnego artykułu o powielonym wyniku. [#45](https://github.com/MatPomGit/arc-neuro/issues/45) OPEN. Zależności P01/R01 nieukończone; nie blokują abstrakcyjnego generatora, blokują twierdzenia o walidacji pomiaru. Prywatne źródła i pełny audit-live UNAVAILABLE: git ls-remote exit 128 (DNS github.com); bootstrap NOT_RUN. Odczyt GitHub działa. Weryfikacja dokumentacyjna, nie pełne CI; ryzyko R1. T01 REVIEW_PENDING; T02 BLOCKED do odbioru. IDEA/DEFER bez zmian.
