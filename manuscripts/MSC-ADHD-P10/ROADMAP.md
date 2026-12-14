# ROADMAP — MSC-ADHD-P10 — Wnioskowanie o czasie recovery przy cenzorowaniu i niepełnej obserwacji

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md), [MSC-ADHD-R01](../MSC-ADHD-R01/ROADMAP.md). Sprawdź bieżący stan i dowody przed wykonaniem; nie powielaj Issues. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P10 | Macierz dowodów i GO/NO-GO | brak | GO |
| T02 | Zdefiniować czas do recovery, początek ryzyka, cenzorowanie i zdarzenia konkurencyjne. | Zapisane definicje, estymand i plan analizy | T01 GO | GO |
| T03 | Zaimplementować estymatory czasu do zdarzenia oraz symulację informacyjnego cenzorowania i niepełnej obserwacji. | Reprodukowalny kod Python, konfiguracja i testy | T02 | GO |
| T04 | Porównać obciążenie i pokrycie przedziałów względem znanej prawdy; ustalić scenariusze nieidentyfikowalne. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | NOT_VERIFIED |
| T05 | Opracować analizę wrażliwości i warunki zastosowania do danych empirycznych. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T04 (syntetyczne).  Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01. Macierz dowodów i wykonalność (2026-12-02)

Podstawa: main `13a51a9e9018313f85d8d7fdb938a6e1acff3009`, E1 `72ca1eab31ddb9a0ced4ebccff26d062ccbc7f45`. [E3](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6146776365), [E5](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6146800396), E4 02 XII: ponowna celowana weryfikacja rekordów, abstraktów i fragmentów PMC/wydawców; bez systematycznej selekcji. Log E1 nieodtworzony. E4: wyszukiwanie PMID 29045808, 11252621, 23795978, 39541533, 37698941, 17240660, 43000029, 10474158, PMC4037927, tytułów i DOI; bezpośredni PubMed 29045808 i 39541533 zwrócił stopkę, użyto indeksowanych rekordów i stron wydawców/PMC. Hudgens i Brumby: abstrakty PubMed dostępne w E4. Zabor/Eaton: fragmenty pełnego tekstu PMC13748472. Nie przypisuje się tej weryfikacji wstecz do E1.

| Źródło | Dowód i ograniczenie |
| --- | --- |
| Austin i in. (2016), [PMID 26858290](https://pubmed.ncbi.nlm.nih.gov/26858290/) | CIF zamiast 1−KM przy zdarzeniach konkurencyjnych; przewaga asymptotyczna przy właściwych założeniach, nie gwarancja każdego małego zbioru. |
| Metaanaliza (2018), [DOI](https://doi.org/10.1016/j.jclinepi.2017.10.006), PMID 29045808 | Zawyżanie ryzyka przez KM w badaniach klinicznych; nie oszacowanie wielkości błędu recovery. |
| Graf i in. (1999), [PMID 10474158](https://pubmed.ncbi.nlm.nih.gov/10474158/) | Ocena błędu prognoz przeżycia; Brier nie jest miarą obciążenia CIF. |
| Gerds i Schumacher (2006), [DOI](https://doi.org/10.1002/bimj.200610301) | Ważenie błędu predykcji przy cenzorowaniu zależnym od obserwowanych kowariant; nie dowód dla nieobserwowanych przyczyn utraty. |
| Hudgens i in. (2001), [DOI](https://doi.org/10.1111/j.0006-341x.2001.00074.x) | NPMLE CIF dla danych przedziałowych; nie utożsamiać przedziału z dokładnym czasem zdarzenia. |
| Zabor i Eaton (2026), [DOI](https://doi.org/10.1002/pst.70138), [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13748472/) | Bezpośredni precedens AJ/IPCW i symulacji zależnego cenzorowania przy kowariatach bazowych; uwzględnić estymację wag w wariancji. |
| Huang i Zhang (2008), [DOI](https://doi.org/10.1111/j.1541-0420.2008.00986.x) | Zależne cenzorowanie bez dodatkowej informacji nieidentyfikowalne; analiza wrażliwości zależna od założeń. |
| Morris i in. (2019), [DOI](https://doi.org/10.1002/sim.8086) | ADEMP, bias, pokrycie, błąd Monte Carlo; nie przesądza parametrów symulacji. |
| Siepe i in. (online 2024), [DOI](https://doi.org/10.1037/met0000695) | ADEMP w psychologii; nie ustanawia nowości metod P10. |
| Frustration Response and Regulation (druk 2024, online 2023), [DOI](https://doi.org/10.1080/15374416.2023.2246557) | Utrzymujące się trudności w fazie recovery w podgrupie CI+ADHD; nie walidacja czasu do poprawnego powrotu. |
| Brumby i in. (2013), [DOI](https://doi.org/10.1037/a0032696) | Czas wznowienia i poprawność są odrębne; nie kliniczny punkt końcowy ADHD. |

### Granice odrębności

- [P01](../MSC-ADHD-P01/ROADMAP.md): interwencja, kalibracja i miara recovery; T02 zablokowane. P10 nie ustala klinicznego progu i nie estymuje efektu interwencji.
- [R01](../MSC-ADHD-R01/ROADMAP.md): przegląd miar oraz T04 benchmark dryfu, szumu, braków i cenzorowania. Ryzyko duplikacji realne. R01 zachowuje syntezę i odporność definicji/pomiaru, P10 koncentruje się na CIF przy terminalnym porzuceniu, identyfikowalności i pokryciu dla wspólnego estymandu. P10 utrzymuje jeden generator i tabelę wyników CIF w swoim analysis/ i results/ (plan T03–T04); R01 T04 odsyła do przypiętej rewizji tych wyników dla wspólnych scenariuszy, bez kopiowania kodu i ponownej symulacji. R01 zachowuje własne scenariusze błędu klasyfikacji recovery. Jeżeli R01 realizuje identyczny kontrast i scenariusze, połączyć wyniki zamiast osobnej publikacji. T01 R01 NOT_VERIFIED.
- [S02](../MSC-ADHD-S02/study.md): definicja zdarzeń i deterministyczny replay. Kontrakt recovery przed kalibracją; P10 analizuje zdefiniowane zdarzenia, nie implementuje ponownie klasyfikatora.
- [P08](../MSC-ADHD-P08/study.md): odroczony transfer i braki obserwacji w badaniu uczestników, nie benchmark CIF. P05 dotyczy synchronizacji i utraty okien EEG. Nie powielać analiz.
- P10 study.md nie podaje wyniku głównego, ale main.tex i study.yaml wskazują bezwzględne obciążenie estymacji CIF do 30 s. Uzgodnić w T02 bez zmiany H1; wersja 1.0.0 szkicu w main.tex nie dowodzi zatwierdzenia. Horyzont 30 s nie jest klinicznie zwalidowany.

### Decyzja i minimalny zakres

GO dla T02: wyłącznie badanie metodologiczne na danych syntetycznych. Nowość aplikacyjna potencjalna, nie wykazana jako pierwszeństwo. H1 dotyczy bezwzględnego bias względem CIF w określonych scenariuszach, nie przewagi w każdej próbie. 1−KM przy cenzorowaniu konkurencji estymuje ryzyko netto, nie CIF. AJ/IPCW i ich porównanie mają bezpośredni precedens Zabor/Eaton. Wartość dodana: warunki wiarygodnego wnioskowania o recovery przy terminalnym porzuceniu i lukach obserwacji. Nie rozbudowywać katalogu estymatorów bez potrzeby.

Zakres T02–T04: definicje zdarzeń, CIF do 30 s, 1−KM, AJ, IPCW, MNAR i obserwacja przedziałowa. Szczegółowy plan i reguły niepewności: [study.md](study.md). Brak obserwacji nie oznacza porzucenia. IPCW nie identyfikuje MNAR; nie imputować pozornej dokładności czasu. Raportować bias, pokrycie, MCSE i niepowodzenia.

Wykonalność syntetyczna: Python na CPU, bez sprzętu, aplikacji, danych osobowych i wydatków. NO-GO dla danych empirycznych, kwalifikacji klinicznej, rekrutacji, publikacji i samodzielnego artykułu o powielonym wyniku. [#45](https://github.com/MatPomGit/arc-neuro/issues/45) OPEN. Zależności P01/R01 nieukończone; nie blokują abstrakcyjnego generatora, blokują twierdzenia o walidacji pomiaru. Prywatne źródła UNAVAILABLE w zakresie audytu; nie sprawdzano ponownie ich dostępności. Audit-live/bootstrap NOT_RUN; odczyt GitHub działa. T01 GO (E5); T02 NOT_VERIFIED. IDEA/DEFER bez zmian.

T02 E2–E4: projekt SAP `da95c05a797b9c122dc699bf162c65272f31b638`, synchronizacja dokumentacji `93f1e7083473609813e044849ccd16531a312c9f`, reguły CI/MCSE `db6a1a960234a0005cc11d8de043868a3a8ed5ab`. Szczegóły w Git i study.md.

T02 E5: GO metodologiczne dla syntetycznego T03 na podstawie `5dde4f1417ec894c3be2ccd35972c62119e6dd63`; definicje, estymand i SAP zapisane. CI run 47011322737 w toku przy odczycie; kompilacja NOT_VERIFIED. Bez zamrożenia empirycznego i zgody na merge. Skonsolidowano powtórzenia T01; wcześniejszy zapis zachowany w Git.

T03 E5: GO na `8f6061cb72a66e3a45f38243fe5a458a9cac3051`; zapis 11/11 testów, 6/6 blob SHA. Szczegóły w historii Git, bez merge.

T04 PARTIAL: [pilotaż](results/T04-pilot.md), [partie](results/batches), 6120/12000 prób (B=399); S01/S02/S06 komplet zakresów dla obu N; S03 N=200: 120/1000. Pozostało 5880. [Historyczne dowody](https://github.com/MatPomGit/arc-neuro/blob/2b16de31b97909f2553dfeb98e564040584c41ee/manuscripts/MSC-ADHD-P10/ROADMAP.md).

F04: commity `f78a2b28d1831f32081444401316302ae1368ba5`, `48521694a310d33b48d27fa1819f0651a722b88b`: walidacja checkpointów, zgodność generatora v1/v2, blokada niepełnej agregacji. [CI 888](https://github.com/MatPomGit/arc-neuro/actions/runs/47049904312) dla `2b16de31b97909f2553dfeb98e564040584c41ee`: testy manuskryptów HEAD/merge PASS; nie odtworzenie benchmarku. T04 otwarte.

T04 (2026-12-03): [S02 N=500, replikacje 500–504](results/batches/S02-500-500-505.json), zapis `09ba3054859f51ce53567519f8bf824022ce830e`, blob `497da9b96c91badb3c38fb1ef1cdc211417f252c` zgodny z lokalnym plikiem, SHA256 `425d5f6f5d9c67c07bc0fb44befa877284abedb31d4df6c97e5967633abd0d2e`. Python 3.13.5, NumPy 2.3.5; 4/4 zgodne blob SHA generatora i konfiguracji z przypiętym HEAD 8706969d36fd8a204af3ab5ec18ebf83e5e6dc8e; kontrola kompletności kluczy, zakresów CI i 399/399 bootstrapów dla wszystkich 15 rekordów PASS. Pełny walidator checkpointów NOT_RUN; CI nowego HEAD NOT_VERIFIED. Dane wyłącznie syntetyczne, bez interpretacji H1. Historyczny punkt wznowienia [505,1000), zastąpiony poniżej. T04 PARTIAL.


## Decyzja audytu 2026-12-13

Choose by identification assumptions. With exact event types/times and independent observation loss, use Aalen-Johansen (AJ); if loss is conditionally independent given observed X, with adequate positivity and a qualified censoring model, use IPCW-AJ. 1-KM is a net-risk comparator only. With unobserved informative loss report horizon bounds and explicit sensitivity assumptions, not an identified point; with interval/gap data use existing horizon bounds, never midpoint imputation. With S02 rates, analytic CIF is 0.5191750127 versus 0.6522516436 for hypothetical marginal risk if abandonment is removed (difference 0.1330766308, Python direct evaluation); the latter is not necessarily the marginal limit of 1-KM under heterogeneous risks. Thus the estimands differ before Monte Carlo comparison. Retain H1 and paired absolute-bias contrast. Complete the checkpoint grid without duplicating valid batches; report empirical coverage with failed fits in denominator separately, MCSE and positivity diagnostics. Existing incomplete checkpoints do not establish benchmark PASS; 30 s inclusive endpoint here is distinct from the strict confirmation boundary in P01.

T04 (2026-12-15): [S02 N=500, 505–509](results/batches/S02-500-505-510.json), commit `4e4257fdca07eda17b7c1bc9ac5078cf215b0c61`, blob `02e746739ce397a74b1a4a2a7b3f4e9bf22ae446`, SHA256 `1852d39dc3fe1bed57464034f4643cb31cc2b8b31dc16c1aa458560aa94f39c0`. Python 3.13.5, NumPy 2.3.5, seed 20261203, 5/5 blob SHA źródeł i konfiguracji zgodne z bazą `c12b8232d636cf45b60ac387959f4cf346fd4dfc`; kanoniczny validate_checkpoint PASS (15/15 rekordów, każdy 399/399 bootstrapów), zdalny odczyt zgodny bajtowo. T04 PARTIAL; historyczny punkt wznowienia [510,1000). Bez interpretacji H1 i zmian zgód.

T04 (2026-12-15): [S02 N=500, 510–529](results/batches/S02-500-510-530.json), commit `89b9b392b38f2bec813df43442d7307020c7b0b6`, blob `d99c1db333680b5fd082b9c4a161677c98d9d1ec`, SHA256 `a66bfbc6819b68230402b0c5f5817364d56fc21b82fa4465106f8f1317c1ebbb`. Python 3.13.5, NumPy 2.3.5, seed 20261203, 6/6 zgodnych blob SHA (batch.py, batch_generator.py, checkpoint_validation.py, config.json, recovery.py, simulate.py) na HEAD `f888285bb3a3ff60d53851ca7f54eedc4f37822b`. Kanoniczny CLI i ponowna walidacja PASS: 60/60 rekordów, 23 940/23 940 bootstrapów, zdalny blob identyczny z lokalnym. T04 PARTIAL; historyczny punkt wznowienia [530,1000). Bez interpretacji H1, zmian zgód i statusu naukowego.

T04 (2026-12-15): [S02 N=500, 530–629](results/batches/S02-500-530-630.json), commit `8366f826c03961526f9bb6d826b06bf3a3c37d3c`, blob `20b24873ce06171a92a117c24d22acd8278341db`, SHA256 `f598b1e6a4f150b33ee32d8322005d3f56160cc6e9a3b59a003ff3217dad7c76`. Python 3.13.5, NumPy 2.3.5, seed 20261203, 6/6 blob SHA źródeł i konfiguracji zgodnych z HEAD `f9b860c049241838c9642f73eb891e738cd2ae93`. Kanoniczny CLI i validate_checkpoint PASS (300/300 rekordów, 119700/119700 bootstrapów); kompaktowy transport float64 z lokalną kontrolą pełnej równości obiektów JSON, ponowną walidacją i zgodnością zdalnego blob SHA. Oryginał CLI SHA256 `a922dcf94957d6549e3d38c4c9366ce15e9c17fcec06ed95b3b7fa201306efa9`. T04 PARTIAL; historyczny punkt wznowienia [630,1000). Bez interpretacji H1 ani zmian zgód.

T04 (2026-12-15): [S02 N=500, 630–729](results/batches/S02-500-630-730.json), commit `ffa99fe05c73c4b8afcc5a1ad6721c52e75dff4b`, blob `ca2bb26cdc67d3fa762eb3ec16e9d2570764a459`, SHA256 `01488d275721e24d75498a2377bc30a7f784f47e0ed10ecbb179be19c47871d3`. Python 3.13.5, NumPy 2.3.5, seed 20261203, 6/6 blob SHA źródeł i konfiguracji zgodnych z HEAD `f49c46d0a5e9fdf5ded36a33c80e0cad25913b72`. Kanoniczny CLI i validate_checkpoint PASS (300/300 rekordów, 119700/119700 bootstrapów), równość obiektów JSON po dekodowaniu, zgodność zdalnego blob SHA. Oryginał CLI SHA256 `9e88413ff567153e0f84179d1d11d98f5246dc5a633f547c39a5a9d2762caf6c`. T04 PARTIAL; historyczny punkt wznowienia [730,1000). Bez interpretacji H1 ani zmian zgód.

T04 (2026-12-15): [S02 N=500, 730–829](results/batches/S02-500-730-830.json), commit `9d22e8f263c7f2297e41b2cd8a62f48454669adc`, blob `baf480be3e62fdd5a036f4c581e23c11223aee45`, SHA256 `eae1245ccb86398275e5b8529727695b2d60a5367e0c85b8928b8409e70545a6`. Python 3.13.5, NumPy 2.3.5, seed 20261203, 6/6 blob SHA źródeł i konfiguracji zgodnych z HEAD `d93b6e7ed542a86a87dc8b7bb68dc9d1f07f340e`. Kanoniczny CLI i validate_checkpoint PASS (300/300 rekordów, 119700/119700 bootstrapów), równość obiektów JSON po dekodowaniu, zgodność zdalnego blob SHA. Oryginał CLI SHA256 `71a1147dc983f70db9da7c583315eb2c62bd5313c38809161a6400f228feed1c`. T04 PARTIAL; historyczny punkt wznowienia [830,1000). Bez interpretacji H1 ani zmian zgód.

T04 (2026-12-15): dokończono S02 N=500 [830,1000), 170 replikacji, 510 rekordów, 203490/203490 poprawnych bootstrapów. Python 3.13.5, NumPy 2.3.5, seed 20261203, 6/6 blob SHA kanonicznych źródeł i konfiguracji zgodnych z HEAD `99368ffea4b3787cfea722ce6bb0ad9246ea20ff`. Próba jednej partii przekroczyła limit czasu bez checkpointu; cztery mniejsze zakresy wykonano kanonicznym CLI, validate_checkpoint PASS przed i po bezstratnym kodowaniu, pełna równość obiektów JSON i zdalne blob SHA PASS. Dowody (zakres; commit; blob; SHA256 kompaktowego JSON):

- [830–839](results/batches/S02-500-830-840.json); `248e12963d1e74599d99d68fb41665ebae0d91e4`; `9e2e3373ccf68aa6b758e6fd1ebdaac6de095a9f`; `419b047bf249b6e83f10af5ba38085f0730c97143af4b8f81f123690a53e4129`.
- [840–879](results/batches/S02-500-840-880.json); `db815e03320973c3131d71a459c0e897a03910e7`; `e257a096c36b741284e1496d64bcc480826fd241`; `80a6c5b5061519a65cbe9261547f57341cd8d243f1bf2e78bd9ffc2a6975117e`.
- [880–939](results/batches/S02-500-880-940.json); `6e049b1ba4804ad8e3b1744f854f8df842cdca1b`; `df8d88227964f8ac1f61fb95b33418a90c0f8d53`; `18f836ba31ba016a2c9b46b6cf9656b78d9c05d0d3d8739ee0cf2c5ed12031a3`.
- [940–999](results/batches/S02-500-940-1000.json); `8c5570633cd613e9f218d6ce16648a0f064e0de4`; `4c53188604969248d6096769810320e8117afe15`; `dc9cb550f695b6fb2dffdd73cc8a7b0fa9cf335bdead69a327d3259095790d3b`.

T04 PARTIAL; historyczny punkt wznowienia S03 N=200 [0,1000). Nie wykonano pełnej agregacji ani weryfikacji H1; brak zmian zgód.

T04 (2026-12-15): [S03 N=200, 0–39](results/batches/S03-200-0-40.json), commit `8c53a2cf1c94d7cc447afe8820fc91cbc80af2f2`, blob `53331b73806393fa038f14220f2c8375f8918202`, SHA256 `0aa6fe5b940fe02d8e26c841cab8daaf54b69fc7de2908df0749d57d3a2212b7`. Python 3.13.5, NumPy 2.3.5, seed 20261203, 6/6 blob SHA kanonicznych źródeł i konfiguracji zgodnych z HEAD `79e4e6172a77fe546e9edf549e5522a749932e23`. Kanoniczny CLI (7,787 s) i validate_checkpoint PASS: 120/120 rekordów, 47880/47880 bootstrapów. Transport 11 wartości float64/replikację (w tym wagi i ESS IPCW) bez przybliżeń, lokalna równość obiektów JSON i ponowna walidacja PASS, zdalny blob identyczny. Oryginał CLI SHA256 `e95874694421c4188891cdf1736220790c5903f7b7034631a5809ff23b1d29e4`. T04 PARTIAL; historyczny punkt wznowienia S03 N=200 [40,1000). Bez interpretacji H1 ani zmian zgód.

T04 (2026-12-15): [S03 N=200, 40–89](results/batches/S03-200-40-90.json), commit `f62c5be1fd6404c65a13b33f75cc397351d05bfd`, blob `d28a5643fabf9ce5af2eb73adce1bdd777ec7e62`, SHA256 `74f6c29323e4825748f78f8af546ad5a2d9e911e73c5495342297773892a0190`. Python 3.13.5, NumPy 2.3.5, seed 20261203, 6/6 blob SHA kanonicznych źródeł i konfiguracji zgodnych z HEAD `78f8b97704bc13944a4d2c799325a8025a26ad5f`. Kanoniczny CLI (9,715 s) i validate_checkpoint PASS: 150/150 rekordów, 59850/59850 bootstrapów. Transport 11 wartości float64/replikację, pełna równość obiektów JSON i zdalny blob identyczny. Oryginał CLI SHA256 `d49ffbd79fa2ddcd80a61655a4e95f3f6a240295956cee7e8087359a49e5b668`. T04 PARTIAL; historyczny punkt wznowienia S03 N=200 [90,1000). Bez interpretacji H1 ani zmian zgód.

T04 (2026-12-15): [S03 N=200, 90–119](results/batches/S03-200-90-120.json), commit `df3b73ef946c7408a8e9d1ac5a6d3d31dc7a9a96`, blob `fcb8a13dd29c9d12ee5864d10fb5c5ea2912a590`, SHA256 `88fae5cedc40166d0b5b1e2f06fa8a5554a8aae6da26d686d8be345af2a03440`. Python 3.13.5, NumPy 2.3.5, seed 20261203, 6/6 blob SHA kanonicznych źródeł i konfiguracji zgodnych z HEAD `df348b47e56a27a9742e4b19dccb132fbf22499e`. Kanoniczny CLI (5,62 s) i validate_checkpoint PASS: 90/90 rekordów, 35910/35910 bootstrapów. Transport 11 wartości float64/replikację, pełna równość obiektów JSON i zdalny blob identyczny. Oryginał CLI SHA256 `a1a3720a738eac1852c3b3374349c3ea8a9910232fa34063c82e354bce674bb8`. T04 PARTIAL; następny zakres S03 N=200 [120,1000), następnie S03 N=500 i S04–S05. Bez interpretacji H1 ani zmian zgód.
