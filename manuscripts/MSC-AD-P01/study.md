# Prospektywny plan badania: MSC-AD-P01

scientific_owner: Mateusz Pomianek (MatPomGit)

Status: IDEA_HOLD; protokół niezamrożony, brak wyników.

## Pytanie badawcze

Czy spersonalizowane wskazówki kontekstowe poprawiają realizację odroczonych intencji względem neutralnych przypomnień i wspomagają odtwarzanie kontekstu zdarzeń?

## Hipoteza robocza H1

Spersonalizowane wskazówki zwiększają odsetek poprawnie wykonanych zaplanowanych intencji względem przypomnień o tej samej częstotliwości.

## Projekt i populacja

Prospektywne porównanie wewnątrzosobnicze w bezpiecznych, równoważnych zadaniach; kontrbalansowanie kolejności i treści wskazówek. Najpierw ocena wykonalności i dostępności poznawczej.

Osoby z rozpoznaną chorobą Alzheimera; etap i kryteria kliniczne do ustalenia z zespołem klinicznym

Jednostka analizy: Osoba; intencje zagnieżdżone w osobach. Kandydat na podstawie symulacji: 60 analizowalnych osób; 80 rekrutowanych przy 15% utraty i zaokrągleniu do 20, oddzielnie pilotaż 20. Nie jest to zatwierdzona liczebność.

## Wskaźnik główny

Poprawna realizacja odroczonych intencji (proporcja). Odsetek zaplanowanych intencji wykonanych poprawnie w zdefiniowanym oknie, z oddzielnym kodowaniem braków obserwacji.

## Wskaźniki dodatkowe

Odtworzenie kontekstu zdarzenia, pominięcia i powtórzenia czynności.

## Analiza i ograniczenia

Porównanie sparowane na poziomie osoby z przedziałami niepewności; uwzględnić okres i równoważność zadań oraz braki danych.

Odróżnić efekt pomocy w trakcie używania od transferu po wycofaniu pomocy. W odróżnieniu od MSC-AAL-P08 docelowa populacja jest kliniczna, a dodatkowy komponent dotyczy pamięci epizodycznej.

Protokół i etyka: Niepotwierdzone; plan nie upoważnia do rekrutacji, pomiarów ani publikacji. Plan maszynowy: [study.yaml](study.yaml).

## Kalibracja i analiza wrażliwości (SAP, wersja robocza)

Logistyczny GLMM z efektami losowymi osoby i bodźca oraz stałymi efektami warunku, okresu i trudności; test warunkowego kontrastu logitowego, osobno standaryzowana marginalna różnica prawdopodobieństw. Uwzględniono dodatkowy losowy efekt zadania (intencji) obok efektu osoby; nie modelowano interwencji opiekuna.

E1.18: N=60, moc 0.8917, empiryczny błąd I rodzaju 0.0478, próg 2.8197452749. 10000 replikacji na etap, trzy niezależne etapy. Liczebność robocza 80 + odrębny pilotaż 20. Dane pochodzą z raportu autora; SHA-256 źródła zgodny. Surowe checkpointy nie zostały niezależnie odtworzone.

Scenariusze E1.19: efekty 0,2 i 0,3, SD osób 1,1, SD bodźców 0,8, liczba prób 12/40, 15% braków prób MCAR, dodatkowo 10% awarii dla AGN oraz scenariusz łączny niekorzystny. Ocena niezależnych replikacji przy zamrożonym progu E1.18, przed ponowną kalibracją. Źródło wspólne: [kod i raport kalibracji](../../scripts/neurorehab). Protokół nadal niezamrożony.

## Wyniki analizy wrażliwości E1.20

Raport autora z 19.12.2026: 9 scenariuszy, po 10000 replikacji pod H0 i H1. 5/9 spełnia oba kryteria na podstawie częstości i przedziałów Cloppera–Pearsona; brak pełnego JSON oznacza, że liczba nieudanych dopasowań i flagi kwalifikacji pozostają niepotwierdzone.

| Scenariusz | Błąd I rodzaju | Moc | Kryteria na podstawie CI |
| --- | ---: | ---: | --- |
| reference | 0.0486 | 0.8924 | PASS |
| effect_030 | 0.0485 | 0.6701 | Niespełnione |
| effect_020 | 0.0464 | 0.3606 | Niespełnione |
| person_sd_110 | 0.0470 | 0.8492 | PASS |
| item_sd_080 | 0.0478 | 0.8667 | PASS |
| trials_12 | 0.0471 | 0.6920 | Niespełnione |
| trials_40 | 0.0464 | 0.9957 | PASS |
| loss_015 | 0.0490 | 0.8371 | PASS |
| joint_adverse | 0.0510 | 0.3426 | Niespełnione |

Nie zmieniono roboczego N. Dalsza analiza obejmie 20 i 40 prób, efekty 0,3 i 0,2 oraz ponowną kalibrację na siatce N co 20. Należy odrębnie sprawdzić obciążenie i zmęczenie uczestników. Raport: [wyniki E1.20](../../scripts/neurorehab/sensitivity_e119_console.json).

## T01 — ukierunkowany przegląd i wykonalność (2026-12-24)

Przegląd celowy, nie systematyczny: wyszukiwanie Alzheimer dementia prospective memory electronic reminders context aware prompting study smartphone prospective memory DOI; weryfikacja metadanych i abstraktów PubMed oraz wydawcy. Nie przeprowadzono pełnej oceny ryzyka bias.

- Oriani i in. (2003), https://doi.org/10.1080/1360786021000045863 (PMID 12554311): pięć osób z prawdopodobną łagodną lub umiarkowaną AD, siedem zadań; elektroniczna pomoc poprawiła realizację względem listy i braku pomocy. Mała próba.
- El Haj i in. (2021), https://doi.org/10.1093/arclin/acaa060 (PMID 32766676): łagodna AD, kalendarz cyfrowy vs papierowy, dwa tygodnie treningu i trzy tygodnie zadań; mniej pominięć w grupie cyfrowej.
- Scullin i in. (2022), https://doi.org/10.1111/jgs.17551 (PMID 34786698): RCT, 52 osoby z MCI lub łagodnym otępieniem, cztery tygodnie, dyktafon vs aplikacja przypomnień; wykonalność i poprawa samoopisowa, bez grupy bez interwencji. Nie jest to estymata efektu personalizacji w AD.
- El Haj i in. (2024, wydanie; online 2025), https://doi.org/10.2174/0115672050369534250127104933 (PMID 39931855): AD, wskazówki czasowo-przestrzenne vs czasowe, trzy intencje tygodniowo przez trzy tygodnie; mniej pominięć przy obu wskazówkach. Liczebność i wielkość efektu nieustalone z abstraktu. Bezpośredni precedens dla projektu.

Wkład: rozszerzenie/replikacja, nie pierwsza demonstracja kontekstu. Izolować personalizację treści przy identycznym harmonogramie i modalności, osobno mierzyć odtwarzanie epizodyczne i kompensację vs transfer. MSC-AAL-P08 (study.md na bazie 74e3a5bec97a7c505c0cdd1a78bfacf5767f1a2b) bada moment wyzwolenia identycznego komunikatu po przerwaniu i wznowienie zadania; AD-P01 bada kliniczną populację i treść wskazówki, nie moment wyzwolenia. Nie łączyć wyników jako niezależnych, jeśli współdzielono uczestników.

GO dla przygotowania dokumentacyjnego T02; wykonalność kliniczna warunkowa: dostęp do zespołu klinicznego i rekrutacji niepotwierdzony, konieczna ocena zdolności do zgody, dostępności interfejsu, zmęczenia, pomocy opiekuna i bezpiecznego przerwania. Zadania bez konsekwencji medycznych. N=60 niezamrożone; brak podstaw do przyjęcia efektu 0,4 z tych abstraktów. HOLD i brak zgód pozostają bez zmian. Nie wykonano pomiarów ani nowych symulacji.

## T02 — projekt operacyjny, E1.2 (2026-12-24)

Projekt niezamrożony. Populacja docelowa: klinicznie potwierdzona łagodna AD; kwalifikacja przez klinicystę, zdolność rozumienia instrukcji i dostępność interfejsu po dostosowaniu. Odroczyć sesję przy ostrym pogorszeniu stanu. Kryteria kliniczne wymagają akceptacji. Nie wykluczać po randomizacji z powodu niskiej skuteczności.

A: przypomnienie zawierające uzgodnioną z uczestnikiem wskazówkę kontekstową; B: neutralne przypomnienie o tej samej intencji. Identyczny harmonogram, modalność, czytelność, czas ekspozycji i liczba prezentacji; nie zmieniać czasu wyzwolenia. Wyrównać długość i ilość informacji o wymaganym działaniu; kontekst nie może ujawniać dodatkowej instrukcji wykonania. Przykład bezpieczny: odłożenie karty do pojemnika po zadaniu dystrakcyjnym. Dwa równoważne zestawy intencji, losowanie AB/BA i przypisania zestawów w pełnych blokach czterech kombinacji, bez powtarzania intencji u osoby. Ziarno i lista przydziału utrwalone przed akwizycją. Parametry czasu i odpoczynku ustalić przed zamrożeniem; żadnych zadań medycznych. Ograniczyć przeniesienie przez nowe zadania i krótkie okresy; analiza pierwszego okresu zaplanowana jako wrażliwość niezależnie od wyniku, bez selekcji na podstawie testu carryover (CONSORT crossover, https://doi.org/10.1136/bmj.l4378).

Dla każdej zaplanowanej okazji okno [a,b) ustalone przed przypomnieniem; Y=1 przy potwierdzonym poprawnym działaniu w oknie, Y=0 tylko przy pełnej obserwacji ważnej okazji bez sukcesu. Awaria lub przerwanie bez potwierdzonego sukcesu: brak Y, nie zero. Rejestrować pomoc, pominięcia, powtórzenia, ekspozycję i czas wykonania. Pomoc opiekuna nie jest współzmienną główną; wynik główny obejmuje poprawne wykonanie w ramach przypisanej strategii, samodzielne wykonanie osobno. Odtwarzanie kontekstu zdarzenia oceniać osobno według z góry ustalonego klucza (czas, miejsce, czynność); transfer bez przypomnienia eksploracyjnie na nowych zadaniach, bez interpretacji jako trwałej poprawy klinicznej.

SAP: logit P(Y=1)=intercept+warunek+okres+trudność+losowy intercept osoby+losowy intercept intencji współdzielonej między osobami. Standaryzacja do wspólnego rozkładu zaplanowanych okazji, integracja efektów losowych; raport marginalnej różnicy ryzyk i 95% CI z uwzględnieniem klastrów. Dwustronny test kontrastu warunkowego, alpha=0,05, próg do ponownej kalibracji dla finalnego generatora. MAR warunkowo względem warunku, okresu i zmiennych sprzed przydziału; raport braków i granice skrajnych przypisań Y, bez usuwania prób z powodu niedostarczenia przypomnienia. Analizy dodatkowe eksploracyjne. N=60 analizowalnych, 80 rekrutowanych i 20 pilotażowych pozostają kandydatami; efekt 0,4 niepotwierdzony klinicznie. Nie uruchamiać ponownie istniejących symulacji; najpierw odzyskać pełne metadane i ocenić realistyczny efekt oraz liczbę prób.

Bramki: zgoda właściwej komisji, decyzja właściciela, kwalifikacja kliniczna, świadoma zgoda zgodna z prawem i zdolnością uczestnika, poszanowanie sprzeciwu, minimalizacja danych i pseudonimizacja. Przerwać przy żądaniu uczestnika, dystresie lub ocenie klinicysty; nie wymuszać kontynuacji. Brak rekrutacji, pomiarów i zmiany HOLD. T02 nieodebrane: konieczne konkretne parametry zadań, weryfikacja metadanych symulacji, decyzja właściciela i synchronizacja manuskryptu oraz study.yaml.

### T02 E1.3 — parametry robocze do oceny wykonalności

Kandydat techniczny: 20 prób łącznie, 10 na warunek, dwa okresy w osobnych sesjach; maksymalnie 5 prób w bloku. Próba: instrukcja intencji i sprawdzenie rozumienia przed t=0; od t=0 zadanie dystrakcyjne przez 60 s; okazja dostępna w [60,90) s; jedna wskazówka w 65 s przez 10 s w obu warunkach, również po wcześniejszym sukcesie. Czynność bezpieczna, np. wybór właściwego przedmiotu i odłożenie do oznaczonego pojemnika. Okno niezależne od dostarczenia wskazówki. Przedwczesne i spóźnione wykonania kodować osobno. Odpoczynek co najmniej 5 min między blokami, dodatkowo na żądanie; zakończenie sesji przy dystresie lub zmęczeniu uniemożliwiającym świadomy udział. Parametry są propozycją do testów technicznych i oceny klinicznej, nie normami klinicznymi. Nie wznawiać przerwanej próby jako tej samej obserwacji. Pomiar epizodyczny po bloku, bez podpowiedzi, trzy odrębne elementy kontekstu punktowane 0/1 według klucza; transfer na nowych intencjach poza 20 próbami głównymi, eksploracyjnie.

Odczyt sensitivity_e119_console.json (blob 5b0cb758f9c7ed9f873948a9bbd6d0ac03aa24fd) potwierdza dziewięć scenariuszy AD-P01, B=10000 na fazę, 5/9 spełnia kryteria przedziałowe; fit_failures i qualified są null. Raport odtworzony z konsoli nie jest surowym checkpointem. Nie powtarzano symulacji. N pozostaje niezamrożone. Przed wyborem N odzyskać pełny wynik optymalizacji, jeśli istnieje, i ocenić zgodność generatora z projektem blokowym oraz realistyczny minimalny efekt. HOLD bez zmian.

### T02 E1.5 — audyt istniejącej kalibracji

Odczyt calibration_e118.json (blob e77200f70e28ccd38a22ca7513a6d3aac3cf5ddb): seed 20261218, beta=0,4, B=10000 na fazę, failures=[0,0,0] dla N=20/40/60; moc odpowiednio 0,4400/0,7538/0,8917; alpha 0,0512/0,0545/0,0478; tylko N=60 qualified=true. Kod glmm_e118.py (blob 9359793e88ca3d029c94b85cd54adbfdfa696d46) generuje 20 prób łącznie, 10 na okres, arm=(person+period)%2, stałe przypisanie intencji do okresu. Nie odwzorowuje niezależnego kontrbalansowania zestawów, efektu przeniesienia, pomocy opiekuna ani przerwania całych bloków. Zgodność SHA-256 kodu z raportem nie została w tym etapie niezależnie obliczona. Wynik jest warunkowy względem generatora, nie dowodem mocy finalnego protokołu.

Odczyt optimize_e121.json (blob f42a6c3dfc8d62354998c3afa0ff2a0463f58212): seed 20261220, screen_B=200, validate_B=10000; projects zawiera wyłącznie MSC-APH-P02, portfolio puste. Brak wyników AD-P01 w tym artefakcie; hash code różni się między config i checkpoint_config. Nie przypisywać AD-P01 wyników innego projektu ani nie wznawiać obliczeń bez ustalenia zgodnego checkpointu. N=60 pozostaje kandydatem referencyjnym przy beta=0,4; dla beta=0,3/0,2 moc w istniejącej analizie wrażliwości jest niedostateczna. Przed zamrożeniem wymagane uzasadnienie minimalnego efektu, zgodność generatora i decyzja właściciela. Nie wykonano nowych symulacji ani pomiarów. HOLD bez zmian.

### T02 E1.7 — minimalny efekt i decyzja planistyczna

Scenariusze beta=0,2/0,3/0,4 odpowiadają warunkowym OR 1,221/1,350/1,492. Przy logit bazowym -0,3 i pozostałych predyktorach równych zero odpowiadają ilustracyjnym różnicom prawdopodobieństw 4,95/7,44/9,94 punktu procentowego; nie są to marginalne estymandy populacyjne. W E1.20 moc przy N=60 wynosi odpowiednio 0,3606/0,6701/0,8924. Propozycja planistyczna: beta=0,3 jako scenariusz konserwatywny względem referencji 0,4; beta=0,2 jako dodatkowa wrażliwość. Nie utożsamiać tych wartości z klinicznie zwalidowanym minimalnym efektem. Przy 10 okazjach na warunek poprawa o 10 pp odpowiada średnio jednej dodatkowej poprawnej realizacji na 10 okazji; znaczenie kliniczne wymaga oceny uczestników i zespołu klinicznego, a nie samej konwersji logitu. Właściciel powinien rozstrzygnąć docelową różnicę marginalną, akceptowalne obciążenie i zasoby rekrutacji. N=60 nie spełnia kryterium mocy dla scenariusza 0,3 w dotychczasowym generatorze. Nie zamrażać N ani nie uruchamiać ponownie symulacji bez zgodnego checkpointu i finalnej specyfikacji. HOLD pozostaje.

### T02 E1.8 — specyfikacja docelowej kalibracji (projekt)

Przed uruchomieniem odzyskać zgodny checkpoint E1.21 i ustalić jego zakres AD-P01, konfigurację i SHA-256; nie powtarzać ukończonych replikacji. Jeżeli nie obejmuje docelowego generatora, zachować jako historyczny artefakt, a nową kalibrację traktować jako odrębne zadanie po akceptacji specyfikacji. Kandydat: N=60,80,100,120,140,160,180,200 analizowalnych osób, 20 prób łącznie; siatkę rozszerzyć tylko po ocenie zasobów. Rekrutacja zaokrąglona w górę do 20 po podzieleniu N przez 0,85; odrębny pilotaż 20 nie wchodzi do N. Nie jest to przydział budżetu portfela. Beta=0,3 scenariusz planistyczny, 0,2 i 0,4 wrażliwość; nie zatwierdzono klinicznego progu. Generator ma odwzorować cztery kombinacje kolejności warunku i zestawu, współdzielone intencje, okres, trudność, losowe intercepty osoby i intencji; scenariusze dodatkowe: carryover, 15% MCAR prób oraz przerwania bloków zależne od okresu i cech sprzed przydziału. Parametry dodatkowych scenariuszy wymagają ustalenia przed obliczeniami. Nie korygować głównego modelu o pomoc po przydziale. Osobno ocenić marginalny efekt przez standaryzację.

Dla każdego projektu niezależne fazy kalibracji H0, walidacji H0 i H1, po 10000 replikacji w kwalifikacji końcowej, odrębne deterministyczne strumienie RNG; próg empiryczny 95. percentyl statystyki bezwzględnej. Kryterium: zero nieudanych dopasowań, dokładny 95% CI alpha w [0,04;0,06], dolna granica 95% CI mocy >=0,80 dla zatwierdzonego scenariusza planistycznego. Raportować niepowodzenia i wszystkie scenariusze; nie wybierać projektu na podstawie samego screeningu. Wybrać najmniejsze N spełniające kryteria na zatwierdzonej siatce i mieszczące się w ograniczeniach klinicznych oraz portfelowych. Zachować wersje bibliotek, hash kodu, konfigurację, ziarna, checkpoint i wynik. Nie wykonano obliczeń. T02 wymaga decyzji właściciela i oceny klinicznej; HOLD bez zmian.

### T02 E1.9 — lokalizacja checkpointu

Potwierdzono odczyt binarny scripts/neurorehab/optimize_e121.sqlite z gałęzi artykułu: blob Git 40376441b76ea759b993ed6a1966785b34a519b2, nagłówek SQLite format 3, odpowiedź base64 7817720 znaków (z separatorami). Nie jest to wskaźnik LFS. Nie ustalono jeszcze SHA-256 bajtów ani liczby rekordów AD-P01; sam odczyt nagłówka nie potwierdza integralności. Dokumentacja scripts/neurorehab/README.md wskazuje runner glmm_e121_optimize.py i wznowienie z identycznym DB, kodem i seed. Raport JSON nie zawiera AD-P01. Następny krok: lokalny audyt tylko do odczytu (SHA-256, PRAGMA integrity_check, schemat i agregacja rekordów według config/projektu/fazy); nie uruchamiać runnera ani modyfikować checkpointu przed tym audytem. HOLD bez zmian.
