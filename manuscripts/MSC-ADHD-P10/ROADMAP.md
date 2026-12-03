# ROADMAP — MSC-ADHD-P10 — Wnioskowanie o czasie recovery przy cenzorowaniu i niepełnej obserwacji

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md), [MSC-ADHD-R01](../MSC-ADHD-R01/ROADMAP.md). Sprawdź bieżący stan i dowody przed wykonaniem; nie powielaj Issues. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P10 | Macierz dowodów i GO/NO-GO | brak | GO |
| T02 | Zdefiniować czas do recovery, początek ryzyka, cenzorowanie i zdarzenia konkurencyjne. | Zapisane definicje, estymand i plan analizy | T01 GO | NOT_VERIFIED |
| T03 | Zaimplementować estymatory czasu do zdarzenia oraz symulację informacyjnego cenzorowania i niepełnej obserwacji. | Reprodukowalny kod Python, konfiguracja i testy | T02 | BLOCKED |
| T04 | Porównać obciążenie i pokrycie przedziałów względem znanej prawdy; ustalić scenariusze nieidentyfikowalne. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | BLOCKED |
| T05 | Opracować analizę wrażliwości i warunki zastosowania do danych empirycznych. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T02 (syntetyczne).  Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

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

Kandydat do T02: F_R(30)=P(T≤30,J=R) dla kwalifikowanych epizodów od ustalonego początku ryzyka. Rozróżnić poprawny powrót, definitywne porzucenie uniemożliwiające dalszy powrót w tym epizodzie, pełne okno bez zdarzenia, utratę obserwacji i przedział niepewności czasu. Brak zapisu nie jest dowodem porzucenia ani braku powrotu. Przy możliwości wznowienia doprecyzować terminalność. W T02 ustalić pierwszeństwo zdarzeń, horyzont i jednostkę analizy oraz obsługę powtarzanych epizodów.

Minimalny benchmark T03–T04: znana prawda generatora, 1−KM jako komparator, Aalen–Johansen dla dokładnych czasów i niezależnego cenzorowania, kontrola bez zdarzeń konkurencyjnych, cenzorowanie zależne od obserwowanej zmiennej (IPCW przy dodatniości i adekwatnym modelu), scenariusz zależności od nieobserwowanej zmiennej oraz luki/przedziały. IPCW wymaga warunkowej niezależności cenzorowania i dodatniości; nie rozwiązuje MNAR. W T02 zaplanować wariancję z ponownym dopasowaniem wag w bootstrapie. Rozdzielić brak rodzaju zdarzenia, utratę obserwacji i niepewność czasu: znany pierwszy powrót w przedziale całkowicie do 30 s rozstrzyga wynik dla horyzontu, choć czas jest nieznany. Przedział przecinający horyzont lub nieustalony typ mogą wymagać granic i analizy wrażliwości; nie przypisywać pozornej dokładności. Ustalić warunki identyfikacji w T02. Raportować bezwzględne obciążenie |średnia estymat − prawda|, znak bias, pokrycie, MCSE i nieudane replikacje. Parametry i metody przedziałów określi T02; nie zamrożono ich tutaj.

Wykonalność syntetyczna: Python na CPU, bez sprzętu, aplikacji, danych osobowych i wydatków. NO-GO dla danych empirycznych, kwalifikacji klinicznej, rekrutacji, publikacji i samodzielnego artykułu o powielonym wyniku. [#45](https://github.com/MatPomGit/arc-neuro/issues/45) OPEN. Zależności P01/R01 nieukończone; nie blokują abstrakcyjnego generatora, blokują twierdzenia o walidacji pomiaru. Prywatne źródła UNAVAILABLE w zakresie audytu; nie sprawdzano ponownie ich dostępności. Historyczna deklaracja DNS exit 128 niepotwierdzona w tej rewizji. Audit-live/bootstrap NOT_RUN; odczyt GitHub działa. Weryfikacja dokumentacyjna, nie pełne CI; ryzyko R1. T01 GO (E5); T02 NOT_VERIFIED. IDEA/DEFER bez zmian.

T02 E2 (2026-12-03): [projekt estymandu i SAP](study.md#t02-projekt-estymandu-i-plan-analizy-2026-12-03), commit `da95c05a797b9c122dc699bf162c65272f31b638`. Definicje, generator i parametry prospektywne; synchronizacja main.tex/study.yaml, testy i odbiór E5 pozostają otwarte. T02 NOT_VERIFIED; IDEA/DEFER bez zmian.

T02 E3 (2026-12-03): zsynchronizowano main.tex, study.yaml i CHANGELOG.md (wersja szkicu 0.1.1), zapis `93f1e7083473609813e044849ccd16531a312c9f`. H1 bez zmian; kompilacja, walidacja i odbiór E5 otwarte. T02 NOT_VERIFIED.

T02 E4 (2026-12-03): audyt dokumentacji na `ec6a552ae05055f508eb439116f3a4a537824b1d`; doprecyzowano CI, MCSE i obsługę nieudanych replikacji w study.md (`db6a1a960234a0005cc11d8de043868a3a8ed5ab`). CI poprzedniego HEAD w toku przy odczycie (run 47011192913), kompilacja lokalna NOT_RUN. T02 NOT_VERIFIED do odbioru E5.
