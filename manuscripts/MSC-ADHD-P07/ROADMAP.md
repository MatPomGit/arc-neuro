# ROADMAP — MSC-ADHD-P07 — Indywidualny dobór strategii regulacji i skuteczność w kontekście

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: [#45](https://github.com/MatPomGit/arc-neuro/issues/45), [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md), [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md), [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md), [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md), [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md). Sprawdź bieżący stan i dowody przed wykonaniem; nie powielaj Issues. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P07 | Macierz dowodów i GO/NO-GO | brak | REVIEW_PENDING |
| T02 | Zdefiniować strategie regulacji, kontekst i efekt indywidualny; oddzielić wybór strategii od oceny skuteczności. | Zapisane definicje, estymand i plan analizy | T01 GO | BLOCKED |
| T03 | Zbudować symulator polityk stałych i personalizowanych z kontrolą selekcji i carryover. | Reprodukowalny kod Python, konfiguracja i testy | T02 | BLOCKED |
| T04 | Opracować warunkowy protokół porównań wewnątrzosobniczych, z bramką etyczną i bezpieczeństwem. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | BLOCKED |
| T05 | Ocenić heterogeniczność efektów oraz stabilność personalizacji bez ekstrapolacji klinicznej. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: odbiór macierzy T01; T02 po pozytywnym odbiorze. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Ustalenia wstępne T01/T1 (2026-11-30/12-01)

Wstępna ocena podstaw teoretycznych i randomizacji była pozytywna wyłącznie koncepcyjnie. Zalecane rozdzielenie średniego efektu strategii, moderacji przez kontekst oraz heterogeniczności indywidualnej. Operacjonalizacja kontekstu, efekty indywidualne i symulacja wymagają dopracowania; nowość niepotwierdzona. T01 otwarte, IDEA/DEFER bez zmian.

Zachowano wyłącznie dostępne streszczenie wcześniejszego przeglądu dokumentacyjnego. Pełna macierz dowodów i pierwotne materiały nie są dostępne; aktualny audyt źródeł i testy nie zostały wykonane. Notatka nie zmienia kryteriów odbioru, statusu naukowego ani zgód.


## T01. Macierz dowodów i wykonalności (2026-12-02)

Podstawa: main `13a51a9e9018313f85d8d7fdb938a6e1acff3009`, HEAD roboczy `3066184229bf4fead81d6a2cb26141ac2bb3f60a`. Kwerenda celowana WWW (PubMed, wydawcy, PMC), 2 XII 2026; abstrakty i fragmenty, bez systematycznej selekcji i RoB. Zapytania: emotion regulation strategy context controllability Troy Shallcross Mauss 2013; emotion regulation strategy choice Sheppes 2011; ADHD emotion regulation ecological momentary assessment strategy effectiveness children adolescents; Boruvka Almirall Witkiewitz Murphy time varying causal effect moderation; micro randomized trial emotion regulation strategies adolescents just in time adaptive intervention ADHD 2026; Haines 2016 strategy situation fit daily life controllability. Rauschenberg dostępny w PMC; pełny tekst ER-SKILLS zablokowany (403).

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
| ER-SKILLS (2025), [DOI](https://doi.org/10.1080/16506073.2025.2537812) | Wielokrotna linia bazowa, trening regulacji adolescentów z ADHD. | Nie MRT dwóch podpowiedzi; dostęp ograniczony. |
| Przegląd cyfrowej regulacji ADHD (2025), [DOI](https://doi.org/10.2196/56066) | Przegląd narracyjny interwencji dla adolescentów. | Zalecenia rozwojowe, nie dowód P07. |
| EMA ADHD, przegląd (2026), [PMID 42126465](https://pubmed.ncbi.nlm.nih.gov/42126465/) | Dynamiczna dysregulacja, zgodność 60–99%. | Nie przenosić zgodności na własny protokół ani utożsamiać EMA z MRT. |
| Rauschenberg i in. (26 IX 2026), [DOI](https://doi.org/10.1038/s41398-026-04475-8), [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13615972/) | MRT AI4U, N=49, średni wiek 20,6; ML vs losowy dobór. Odporność psychiczna B=0,147 (95% CI 0,004–0,290), brak dowodu korzyści dla afektu. | Bliski precedens personalizacji; nie specyficzne ADHD ani wynik zadaniowy. Niekontrolowane zmiany przed i po nie są przyczynowe. |
| Klasnja i in. (2015), [PMID 26651463](https://pubmed.ncbi.nlm.nih.gov/26651463/); Boruvka i in. (2018), [PMID 30467446](https://pubmed.ncbi.nlm.nih.gov/30467446/) | MRT, moderacja efektów bliskich; ważona centrowana regresja. | Nie gwarantuje identyfikacji efektu jednostkowego ani wartości polityki. |
| Binary causal excursion effects, [PMC8494142](https://pmc.ncbi.nlm.nih.gov/articles/PMC8494142/) | Metody MRT dla wyniku binarnego. | Skala ilorazowa nie jest skalą różnicy ryzyka; zachować kontrast H1. |

Odrębność na przypiętym HEAD: P01 (sections/07a_estimand_robustness.tex, ROADMAP.md) ocenia interwencję i recovery w Signal Gate, ma wspólne próby i osobny wynik zewnętrzny. P07 dotyczy moderacji chwilowego efektu przydziału dwóch podpowiedzi przez naprawialność oraz wartości polityki. P02 (study.md) ocenia wartość dodaną mimiki, P05 jakość EEG i synchronizacji, P06 inkrementalną predykcję (Brier). Predykcja nie dowodzi korzyści decyzji. Wspólna próba nie jest niezależną replikacją. P01 T01 REVIEW_PENDING; brak potwierdzonego pomiaru recovery. P07 paper.json: właściciel lokalny, project_id null; study.yaml: populacja i N nieustalone. study.md nie uwzględnia wyniku z main.tex; ujednolicić w T02.

Kandydacka luka: kontrast różnic prawdopodobieństwa poprawnego powrotu w 30 s dla przydziału podpowiedzi zmiany działania względem pauzy pomiędzy kontekstem naprawialnym i nienaprawialnym. Nie nazywać pauzy reinterpretacją. Naprawialność ustalona przed alokacją, możliwość powrotu do wspólnego celu identyczna w obu kontekstach, inaczej interakcja będzie artefaktem. Wspólny probe; rozróżnić ważną próbę bez powrotu, brak pomiaru i przerwanie bezpieczeństwa. Wynik zadaniowy nie jest kliniczną regulacją emocji; rozważyć niezależną miarę afektu.

T02: estymand przydziału, nie wybranej lub wykonanej strategii; log dostępności, znane prawdopodobieństwa i historia przed decyzją, dodatniość w obu kontekstach, okno 30 s bez nakładania podpowiedzi, zależność epizodów od wcześniejszych decyzji. Oddzielić moderację populacyjną, efekty indywidualne (skurcz, niepewność, powtórzenia) i wartość polityki (stałe reguły jako komparatory, niezależna ocena poza próbką uczenia, carryover). Symulacja T03 nie zastąpi badania. Nie deklarować nowości samej personalizacji.

Decyzja: warunkowe GO dla dokumentacyjnego T02 po odbiorze T01. NO-GO dla badań z ludźmi, klinicznych wniosków, deklaracji pierwszeństwa, publikacji i wdrożenia. #45 otwarte; ST-07 NOT_VERIFIED; app-regulation-mobile opcjonalna, lib-adapt i lib-events planowane; nie blokują projektu analizy offline. Lokalny git ls-remote nieudany (DNS github.com); checkout i audit-live UNAVAILABLE, walidatory repozytorium i symulacje NOT_RUN. T01 REVIEW_PENDING, T02 BLOCKED; IDEA/DEFER bez zmian.
