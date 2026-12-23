# ROADMAP — MSC-ADHD-P07 — Indywidualny dobór strategii regulacji i skuteczność w kontekście

[Projekt](study.md), [manuskrypt](main.tex). Zależności: [#45](https://github.com/MatPomGit/arc-neuro/issues/45), [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md). Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P07 | Macierz dowodów i GO/NO-GO | brak | GO |
| T02 | Zdefiniować strategie regulacji, kontekst i efekt indywidualny; oddzielić wybór strategii od oceny skuteczności. | Zapisane definicje, estymand i plan analizy | T01 GO | GO |
| T03 | Zbudować symulator polityk stałych i personalizowanych z kontrolą selekcji i carryover. | Reprodukowalny kod Python, konfiguracja i testy | T02 | GO |
| T04 | Opracować warunkowy protokół porównań wewnątrzosobniczych, z bramką etyczną i bezpieczeństwem. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | GO historyczne; W PARTIAL |
| T05 | Ocenić heterogeniczność efektów oraz stabilność personalizacji bez ekstrapolacji klinicznej. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | GO |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Rekrutacja, pomiary i publikacja: osobne zgody.

## Ustalenia historyczne (2026-11-30/12-01)

Historyczne GO koncepcyjne; pierwotna macierz niedostępna, wówczas bez weryfikacji operacjonalizacji, symulacji i nowości.

## T01. Macierz dowodów i wykonalności (2026-12-02)

Podstawa: main `13a51a9e9018313f85d8d7fdb938a6e1acff3009`, HEAD E3 `80c9f1877ce468f0d3a3a9da88751332d777cdcc`. E4 (2 XII 2026): abstrakty i fragmenty PubMed, PMC, wydawcy, Uniwersytet w Hajfie. Zapytania: 40757988 ER SKILLS Astenvald multiple baseline ADHD emotion regulation adolescents session strategy; 41561809 ADHD emotion regulation task self report 176; 42999524 ADHD emotion regulation sex differences 341; 10.1155/cad/1976383 flexible emotion regulation choice children; 34111699 microtrial emotion regulation children externalizing. Brak pełnego logu E2, systematycznej selekcji i RoB. ER-SKILLS: fragmenty wydawcy, bez pełnego tekstu.

| Źródło | Dowód | Ograniczenie dla P07 |
| --- | --- | --- |
| Bonanno i Burton (2013), [PMID 26173226](https://pubmed.ncbi.nlm.nih.gov/26173226/) | Elastyczność: wrażliwość na kontekst, repertuar, reakcja na informację zwrotną. | Model teoretyczny. |
| Sheppes i in. (2011), [PMID 21960251](https://pubmed.ncbi.nlm.nih.gov/21960251/) | Manipulacja intensywnością, wybór dystrakcji lub reinterpretacji. | Preferencja nie identyfikuje efektu przydziału. |
| Troy i in. (2013), [PMID 24145331](https://pubmed.ncbi.nlm.nih.gov/24145331/) | N=170, reinterpretacja, kontrolowalność stresora i depresja. | Związki obserwacyjne, inny wynik i strategie. |
| Haines i in. (2016), [PMID 27738099](https://pubmed.ncbi.nlm.nih.gov/27738099/) | EMA, 74 zdrowe osoby, 10 pomiarów dziennie przez tydzień; dopasowanie strategii do sytuacji. | Nie randomizowano strategii. |
| Adolescents ER context (2022), [PMID 34459061](https://pubmed.ncbi.nlm.nih.gov/34459061/) | EMA, 178 adolescentów; kontekst, wybór i postrzegana skuteczność. | Samoopis i selekcja strategii. |
| ADHD adaptive regulation (2012), [PMID 22354493](https://pubmed.ncbi.nlm.nih.gov/22354493/) | Rzadziej deklarowane strategie problemowe w ADHD. | Częstość nie mierzy efektu przydziału. |
| Reappraisal TS/ADHD (2020), [PMID 31855740](https://pubmed.ncbi.nlm.nih.gov/31855740/) | Zadanie komputerowe, 160 dzieci 8–12, 26 z ADHD i 19 z TS+ADHD. | Inna strategia, brak testu naprawialności. |
| Liu i in. (2025), [PMID 39821692](https://pubmed.ncbi.nlm.nih.gov/39821692/) | 148 dzieci ADHD i 265 kontroli, 9–16 lat; rzadziej deklarowana reinterpretacja i tłumienie, związki z dysregulacją, fMRI w podpróbie. | Przekrojowe, mediacja nie dowodzi przyczynowości. |
| Astenvald i in. (online 2025), [PMID 40757988](https://pubmed.ncbi.nlm.nih.gov/40757988/) | ER-SKILLS: 7 dziewcząt 13–17, wielokrotna linia bazowa; sesja 7: elastyczność wyboru. Poprawa także w baseline; brak jednoznacznego replikowanego efektu ogólnej dysregulacji. | Nie MRT; mała próba. |
| Przegląd cyfrowej regulacji ADHD (2025), [DOI](https://doi.org/10.2196/56066) | Przegląd narracyjny interwencji dla adolescentów. | Zalecenia rozwojowe, nie dowód P07. |
| EMA ADHD, przegląd (2026), [PMID 42126465](https://pubmed.ncbi.nlm.nih.gov/42126465/) | Dynamiczna dysregulacja, zgodność 60–99%. | Nie przenosić zgodności na własny protokół ani utożsamiać EMA z MRT. |
| Rauschenberg i in. (2026), [DOI](https://doi.org/10.1038/s41398-026-04475-8), [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13615972/) | MRT AI4U, N=49, średni wiek 20,6; ML vs losowy dobór. Odporność psychiczna B=0,147 (95% CI 0,004–0,290), brak dowodu korzyści dla afektu. | Bliski precedens personalizacji; nie specyficzne ADHD ani wynik zadaniowy. Niekontrolowane zmiany przed i po nie są przyczynowe. |
| Klasnja i in. (2015), [PMID 26651463](https://pubmed.ncbi.nlm.nih.gov/26651463/); Boruvka i in. (2018), [PMID 30467446](https://pubmed.ncbi.nlm.nih.gov/30467446/) | MRT, moderacja efektów bliskich; ważona centrowana regresja. | Nie gwarantuje identyfikacji efektu jednostkowego ani wartości polityki. |
| Astenvald i in. (2026), [PMID 41561809](https://pubmed.ncbi.nlm.nih.gov/41561809/) | N=176, 10–17 lat; samoopis n=94 (13–17). Rzadsze strategie adaptacyjne w obu pomiarach ADHD. | Użycie nie jest skutecznością. |
| Różnice płci (2026), [PMID 42999524](https://pubmed.ncbi.nlm.nih.gov/42999524/) | N=341, 10–12 lat; eksploracyjna interakcja ADHD × płeć dla akceptacji. | Nie efekt randomizowanego doboru. |
| Enav i in. (2026), [DOI](https://doi.org/10.1155/cad/1976383) | N=30 walidacja bodźców, N=58 wybór reinterpretacji przy niższej i dystrakcji przy wyższej intensywności (10–12 lat). | Wybór, nie efekt przydziału. |
| te Brinke i in. (2021), [PMID 34111699](https://pubmed.ncbi.nlm.nih.gov/34111699/) | N=108, mikrotrial modułów; poprawa deklarowanych strategii, większy spadek problemów eksternalizacyjnych w kontroli; brak efektu kolejności. | Nie chwilowe MRT ani próba ADHD. |
| Binary causal excursion effects, [PMC8494142](https://pmc.ncbi.nlm.nih.gov/articles/PMC8494142/) | Metody MRT dla wyniku binarnego. | Skala ilorazowa nie jest skalą różnicy ryzyka; zachować kontrast H1. |

Odrębność na [HEAD E3](https://github.com/MatPomGit/arc-neuro/tree/80c9f1877ce468f0d3a3a9da88751332d777cdcc/manuscripts): P01 (sections/07a_estimand_robustness.tex, ROADMAP.md) ocenia interwencję Signal Gate i recovery, z osobnym wynikiem zewnętrznym; P07 moderację przydziału i wartość polityki. P02 (study.md) ocenia inkrement mimiki, P05 jakość EEG, P06 predykcję (Brier). Predykcja nie dowodzi korzyści decyzji; wspólna próba nie jest replikacją. P01 T01 REVIEW_PENDING; recovery niezweryfikowane. P07: właściciel lokalny, project_id null, populacja i N nieustalone; study.md vs main.tex ujednolicić w T02.

Kandydacka luka: różnica efektów przydziału podpowiedzi zmiany działania względem pauzy na prawdopodobieństwo powrotu w 30 s między kontekstami naprawialnym i nienaprawialnym. Naprawialność przed alokacją, obie strategie wykonalne i powrót do wspólnego celu możliwy w obu kontekstach. Wspólne t0 i równe okna oceny; pauza nie może mechanicznie skracać czasu powrotu. Odróżnić brak powrotu, brak pomiaru i przerwanie bezpieczeństwa. Pauza nie jest reinterpretacją, recovery nie jest kliniczną regulacją emocji.

T02 (2 XII): [definicje](study.md), [plan formalny](study.yaml), [estymand i analiza](main.tex). MRT, p=0,5 proponowane; wspólne t0, 30 s; różnica ryzyka, bootstrap osób, braki, efekty indywidualne i niezależna ocena polityk. E4: F01–F05, iloraz celu, koniunkcja H1, reset sekwencji, R/q i granice theta, osobne oceny polityki, MCSE. E5: odbiór naukowy T02 GO; T03 odblokowano. W T04 rozstrzygnąć definicję wyniku po przerwaniu bezpieczeństwa.

E5 T02 GO. CI osobno. NO-GO: ludzie, klinika, pierwszeństwo, publikacja, wdrożenie. #45 otwarte; ST-07 NOT_VERIFIED; app-regulation-mobile opcjonalna, lib-adapt i lib-events planowane; nie blokują projektu analizy offline. T01 GO; IDEA/DEFER bez zmian.

T03 GO E5: [kod](analysis/simulate.py), [config](analysis/config.json), [test E4](results/REVIEW_SMOKE.md). E5: 16/16, 80 replikacji, 576 pól i SVG identyczne; 22 scenariusze. Pełny NOT_RUN. T04 GO E5: [protokół/G1–G7](study.md), F01–F06; zgody brak, NO-GO empiryczne. T05 GO E5: [wyniki](results/T05_REVIEW.md), 25/25, 700+280; 6 replik, 510 pól identycznych. EB nieskalibrowane. T06 E5 [audyt](results/T06_AUDIT.md): F01–F05, PDF 9 str., 25/25 PASS; BLOCKED (decyzja właściciela).

T04 14 XII: H1 dla W (sukces bez STOP), [protokół](study.md), [plan](study.yaml), szkic 0.6.0. [DGP W i testy](analysis/README.md): 15/15 PASS E4 (F01–F05). Y bez zmian. Kwalifikacja W, G1/G5 otwarte; NO-GO empiryczne. T06: decyzja właściciela.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** badanie lub walidacja metodologiczna zgodnie z zakresem zaakceptowanych dowodów. Bramka wejściowa: T06; heterogeniczność efektów oraz stabilność personalizacji bez ekstrapolacji klinicznej. Obecne odroczenie/HOLD pozostaje w mocy; kolejne etapy możliwe tylko po dopuszczeniu odpowiedniego zakresu przez właściciela.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
