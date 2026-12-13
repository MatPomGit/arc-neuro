# T03: syntetyczna symulacja liczebności i identyfikowalności

2026-12-13, wersja 0.1.0, zakres POWER-T03-001, właściciel naukowy Mateusz Pomianek. Wyłącznie planowanie syntetyczne. Żadna wartość nie pochodzi od uczestników. Estymand i hipotezy T02 pozostają bez zmian.

## Metoda

[power.py](power.py) generuje 36 prób na osobę, niezależne od odpowiedzi początkowej przydziały 36 profili (zrównoważone bloki) zgodnie z T02 oraz B, C, D i Y. Kolejność prób wewnątrz okresu pominięto, ponieważ model syntetyczny nie ma efektu kolejności w okresie. N=72,144,288,576; pięć konfiguracji po 120 replikacji na N (łącznie 2400). Seed 20261213 i odrębne strumienie SeedSequence według konfiguracji i replikacji.

Centralne prawdopodobieństwo poprawności odpowiedzi bazowej q=0,70/0,90/0,97 na skali logitowej; losowa zdolność osoby N(0;0,8²) i efekt scenariusza od −0,35 do 0,35. Rzeczywista średnia syntetyczna trafność bazowa wynosi około 0,677/0,876/0,960, a nie dokładnie q. Bazowe braki 2%. D=1 wyłącznie B≠C przy dostępnej bazie. Referencyjne wagi scenariuszy obliczane oddzielnie dla B=0 i B=1 w całej dostępnej bazie.

Marginalna generacja Y: przy C=0/1 centralne p=0,25/0,65; efekty scenariusza na logitach jak powyżej, okresu 0/+0,12/−0,12. Alternatywa: +0,65 na logitach dla XR,C=1 i H,C=0; prawdziwy standaryzowany Δ w przybliżeniu (+0,132; −0,139). Przy H0 oba kontrasty wynoszą zero. Niezależny od zdolności losowy znak osoby ±1 modyfikuje prawdopodobieństwo warunkowe o ±0,9p(1−p), pozostawiając marginalny model logistyczny poprawnie wyspecyfikowany i generując korelację wewnątrzosobniczą. Nie badano korelacji między zdolnością i skłonnością do polegania, carryover ani słabszych efektów.

Braki F w wariancie MAR: 5% + 5 p.p. XR lub 10 p.p. H + 3 p.p. C=1; mechanizm zależy tylko od obserwowanych predyktorów. MNAR: dodatkowe 25 p.p. w H,C=1,Y=1. H0 testowano tylko przy q=0,90 i MAR; MNAR tylko z alternatywą przy q=0,90.

Model zgodny z niezależnym roboczym GEE T02: logistyczne równania estymacyjne rozwiązane IRLS, 6 średnich komórkowych na skali logitowej, 35 kontrastów scenariusza, 2 okresu (43 parametry). Odporna kowariancja klastrowa uczestnika (bez korekty małopróbkowej), standaryzacja w obu bazowych warstwach z równą wagą okresów, metoda delta, test Walda χ²(2), α=0,05. Wagi referencyjne traktowane jako ustalone warunkowo względem zaobserwowanej bazy; nie uwzględniono dodatkowej niepewności populacyjnej wag. Dwa kontrasty na skali prawdopodobieństwa, nie test współczynników logitowych. Porażki bramki lub dopasowania wliczane do mianownika bezwarunkowej częstości odrzuceń (nie jako odrzucenia). Pokrycie wspólnej elipsy 95% warunkowe na udane dopasowanie.

## Proponowana minimalna bramka

- ≥72 niezależne klastry uczestników z co najmniej jedną ocenialną próbą D=1 w całym zbiorze.
- Każda z sześciu komórek medium × C: ≥30 ocenialnych D=1, ≥20 różnych uczestników, ≥5 przyjęć i ≥5 odrzuceń.
- Wszystkie 36 scenariuszy reprezentowane w zbiorze ocenialnym, obie warstwy referencyjne niepuste, pełny rząd projektu, zbieżny model bez oznak separacji i dodatnio określona macierz kowariancji kontrastów.
- Raportować puste komórki scenariusz × medium × C (216 komórek); dopuszczenie modelowego uzupełniania wymaga jawnego uzasadnienia wspólnego efektu scenariusza oraz projektu zapewniającego teoretyczną dodatniość. Bramka nie gwarantuje identyfikacji przy MNAR, poprawnej specyfikacji ani kalibracji testu. Przy braku pokrycia lub niewiarygodnej estymacji pozostają wyniki opisowe i granice braków T02. Nie stosować progów jako reguły opcjonalnego zatrzymania rekrutacji. Finalne N ustalić prospektywnie.

## Wyniki

[Pełna tabela agregatów (20 konfiguracji)](power_results.csv). Wszystkie poniższe wartości są syntetyczne; liczby uczestników są parametrami symulacji.

| Trafność bazowa (mediana, ~) | N=72 | N=144 | N=288 | N=576 |
| --- | ---: | ---: | ---: | ---: |
| 0,677, MAR, H1 | 95,0% | 100,0% | 100,0% | 100,0% |
| 0,876, MAR, H1 | 70,0% | 92,5% | 100,0% | 100,0% |
| 0,960, MAR, H1 | 0,0% | 7,5% | 85,8% | 97,5% |
| 0,876, MAR, H0 (błąd I rodzaju) | 5,8% | 10,8% | 5,0% | 7,5% |
| 0,876, MNAR, H1 (odrzucenia, nie wiarygodna moc) | 60,0% | 100,0% | 100,0% | 100,0% |

Przy silnym suficie N=72: 0/120 replikacji przeszło bramkę; N=144: 16/120. Mediana najmniejszego ocenialnego mianownika na komórkę wynosi odpowiednio 12 i 26; dla N=288 i 576 wynosi 53 i 106, ale mediana liczby pustych komórek scenariusz × medium × C wynosi nadal 22 i 4. Dla q=0,90, N=144 mediana najmniejszego mianownika wynosi 82, lecz H0 odrzucono 13/120; wymaga to ostrożności wobec nominalnego α. MCSE dla 85,8% przy N=288 i silnym suficie wynosi 3,18 p.p. Graniczna estymata 100% przy 120 próbach nie jest dowodem pewności; zwykły wtyczkowy MCSE wynosi wówczas zero, nie oddaje niepewności granicznej. W MNAR przy N=576 obciążenie drugiego kontrastu wynosi −0,0866, a pokrycie wspólnej elipsy 95% spada do 39,2%, mimo 120/120 odrzuceń. Większa próba nie rozwiązuje selekcji wyniku.

Wniosek projektowy: 288 osób stanowi punkt odniesienia do oceny wykonalności przy zadanym silnym efekcie, a przy silnym suficie 576 daje większe pokrycie. Nie jest to zatwierdzona liczebność ani minimalna liczebność uniwersalna; nie ustalono najmniejszego istotnego efektu praktycznego, kosztu i możliwości rekrutacji ani rzeczywistej trafności banku. Nie wybierać liczebności na podstawie samego nominalnego progu 80%. Wymagana kalibracja błędu I rodzaju, wrażliwość na słabszy efekt oraz ocena banku i braków przed zamrożeniem protokołu. Przy niemożliwej rekrutacji rozważyć poprawę diagnostyczności banku, nie manipulować kluczem ani zmieniać estymandu po danych.

## Odtwarzalność

Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, OPENBLAS_NUM_THREADS=1. Uruchomiono lokalnie:
```sh
OPENBLAS_NUM_THREADS=1 python analysis/power.py --test
OPENBLAS_NUM_THREADS=1 python analysis/power.py > power_results.json
```
Testy 3/3 PASS: zgodność profili, zerowy kontrast pod H0, znaki alternatywy, gradient delta metodą różnic skończonych, powtarzalność i poprawne dopasowanie próbki syntetycznej. JSON można przekształcić do CSV w kolejności kluczy rekordów za pomocą csv.DictWriter i lineterminator='\n'. Przykład selektywnego wznowienia: --case 2 --n 288. Nie powtarzać całego zakresu przy braku zmian wejścia.
- SHA-256 kodu: 605736277bbfedf57dce5eda391a0382489a2c9c147d3fcee5f01983a5696ebd.
- SHA-256 pełnego wygenerowanego JSON: ca7fa7dcb0a3d51772ed12ec4043ad4326a48a316491659d50884c097fa37cf1.
- SHA-256 CSV: 3b1455cd0e116821790753af308f8baf7e8d130996717bb2c059083c4fefe955.
- Git blob kodu: 1491f5b2ab87cc52f224f5e2b09cfd3575d82c23; CSV: 37f04444cca2569954419cae72fb0d6fbc0da2b9; zgodność z lokalnymi plikami potwierdzona zdalnym odczytem.
Nie zweryfikowano runtime, aparatury, banku z udziałem ludzi ani zgód. HOLD dla akwizycji.


## POWER-T03-002: kalibracja i słabsze efekty (2026-12-13)

Dodatkowa symulacja syntetyczna, wersja 0.1.0; bez zmiany estymandu. [calibration.py](calibration.py) importuje niezmieniony power.py. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, OPENBLAS_NUM_THREADS=1. Seed 20261214 (identyfikator strumienia, nie data wykonania); SeedSequence([seed, q*100, N, efekt*100]), niezależne replikacje. DGP MAR jak w POWER-T03-001; efekt logitowy e=0, 0,25 lub 0,40 na dwóch uprzednio określonych komórkach. Parzyste porównanie CR0 i CR1 na tym samym dopasowaniu i tej samej replikacji. Pod H0 powtórzono zakres q=0,90 z nowymi seedami, ponieważ pierwotne agregaty nie zawierają statystyk umożliwiających obliczenie CR1 i oszacowanie 10,8% miało małą precyzję. Nie powtarzano alternatywy e=0,65. Wykonano 7 konfiguracji H0 po 300 i 9 konfiguracji słabszych alternatyw po 160, razem 3540; początkowa pełna partia przekroczyła limit wykonania i nie dała wyników. Zapisano mniejsze partie przed przejściem dalej. Nie zrealizowano 4 pozostałych konfiguracji z pełnego gridu CLI (H0 q=0,97,N=144; H1 q=0,90,N=1152,e=0,40; H1 q=0,97,N=288,e=0,25 i 0,40); ukończony zakres wystarcza do warunkowej decyzji niżej. Nie jest to pełna walidacja metody.

CR1 = CR0 razy G/(G−1) × (nobs−1)/(nobs−43), gdzie G to liczba ocenialnych klastrów, nobs liczba ocenialnych D=1. Oba testy używają χ²(2), α=0,05, identycznych estymandów, bramek i gradientów. Jest to prosta heurystyczna korekta skali kowariancji dla GEE, nie gwarancja poprawności małopróbkowej. Odsetki bezwarunkowe i warunkowe są tu równe (wszystkie 3540 przeszły bramkę i dopasowanie). Wilson 95% opisuje niepewność Monte Carlo. Nie łączyć konfiguracji w jeden test kalibracji.

| q | N | H0 CR0 | H0 CR1 |
| --- | ---: | ---: | ---: |
| 0,90 | 144 | 13/300 | 12/300 |
| 0,90 | 288 | 17/300 | 16/300 |
| 0,90 | 576 | 14/300 | 14/300 |
| 0,90 | 1152 | 17/300 | 17/300 |
| 0,97 | 288 | 25/300 | 25/300 |
| 0,97 | 576 | 14/300 | 14/300 |
| 0,97 | 1152 | 17/300 | 16/300 |

Dla q=0,90,N=144 CR1 4,0% (95% MC CI 2,3–6,9%); wcześniejsze 10,8% nie powtórzyło się. Dla q=0,97,N=288 CR1 8,3% (5,7–12,0%); korekta nie wystarcza. Pozostałe wartości 4,7–5,7% mają przedziały obejmujące 5%, ale nie dowodzą równoważności z nominalnym poziomem. Mediany mnożnika CR1 wynoszą około 1,003–1,026. Wybrano CR1 z χ²(2) jako prostą, ostrożniejszą propozycję do zamrożenia po kwalifikacji banku; redukcja odrzuceń i mocy jest mała, nie wykazano jej przewagi uniwersalnej. Nie stosować testu potwierdzającego w konfiguracji podobnej do q=0,97,N=288 bez poprawy kalibracji.

| q | N | e=0,25 CR0 / CR1 | e=0,40 CR0 / CR1 |
| --- | ---: | ---: | ---: |
| 0,90 | 288 | 38,8% / 36,9% | 79,4% / 79,4% |
| 0,90 | 576 | 70,6% / 70,0% | 98,1% / 98,1% |
| 0,90 | 1152 | 93,8% / 93,8% | NOT_RUN |
| 0,97 | 576 | 35,6% / 35,6% | 65,6% / 65,6% |
| 0,97 | 1152 | 55,0% / 55,0% | 95,0% / 95,0% |

e=0,25 odpowiada Δ około (+0,055; −0,050), e=0,40 około (+0,085; −0,082). Dla roboczego progu mocy 80% wymagamy w planowaniu również dolnej granicy Wilsona >0,80, nie tylko odsetka punktowego. W testowanych konfiguracjach z akceptowalnym sygnałem kalibracji H0 przy trafności bazowej ok. 87,6%: N=576 dla e=0,40 (dolna granica 94,6%); N=1152 dla e=0,25 (88,9%). Przy trafności ok. 96%: N=1152 dla e=0,40 (90,4%); dla e=0,25 nie znaleziono wystarczającego N w badanym zakresie. Nie interpolować minimalnej liczebności ani zakładać, że N>1152 automatycznie rozwiązuje problem. W pierwszej kolejności poprawić diagnostyczność banku przy zachowaniu niezależnego klucza. Kryteria pokrycia z POWER-T03-001 pozostają minimalną bramką; nie gwarantują kalibracji. Wybór N jest warunkowy, wymaga uzasadnienia minimalnego efektu praktycznego, dostępności, zgód i finalnego banku. Symulacja nie obejmuje dodatkowego MNAR, innej struktury klastrowej ani efektów przeniesienia; CR1 nie koryguje obciążenia MNAR.

### Checkpointy

Każdy JSONL zawiera komplet agregatów dla podanego zakresu, Wilson, pokrycie elipsy, średnie obciążenie i prawdziwy kontrast. Odtworzenie pojedynczego rekordu z katalogu analysis: OPENBLAS_NUM_THREADS=1 python -c "import calibration as c,json; print(json.dumps(c.run((.90,144,0.,300)),separators=(',',':')))" (zmienić q,N,e,reps zgodnie z rekordem). Opcje --batch uruchamiają pełny zaplanowany grid, w tym niewykonane konfiguracje; nie powtarzać go bez potrzeby. Testy: OPENBLAS_NUM_THREADS=1 python calibration.py --test; 3/3 PASS (zgodność generatora z pierwotnym, korekta/Wilson, powtarzalność). Dodatkowa kontrola agregatów PASS: 16 unikalnych konfiguracji, 3540 replikacji, sumy statusów i monotoniczność odrzuceń CR1≤CR0. Zdalne bloby kodu i każdej partii identyczne z lokalnymi. Pierwotne bloby power.py i power_results.csv zachowane.

| Plik | Zakres | SHA-256 |
| --- | --- | --- |
| [calibration.py](calibration.py) | kod | 208287a4f52aef011da7186c080d3f8572b458655e0b713da8897977ba14e1b5 |
| [calibration_null_01.jsonl](calibration_null_01.jsonl) | q=.90,N=144/288/576,H0 | c0bfba3c71c31f299f3190e3f3eb1eff4b205c8ae268831c097b487f8400f3bb |
| [calibration_null_02.jsonl](calibration_null_02.jsonl) | q=.97,N=288/576,H0 | 8616ff96b219c55179a603c82a106649f0b73b91bbfbd1a6dae1f151025f1549 |
| [calibration_null_03.jsonl](calibration_null_03.jsonl) | q=.90,N=1152,H0 | b2a8b8511c74d4e612cafb133436d71707ebd040a216c5e9c6d171670ccd559f |
| [calibration_null_04.jsonl](calibration_null_04.jsonl) | q=.97,N=1152,H0 | a70617ff1ab0f0519a61e2f91e0674c1ce55f3bf8d69b71eed0c5000652d9508 |
| [calibration_alt_01.jsonl](calibration_alt_01.jsonl) | q=.90,N=288/576,e=.25/.40 | 1f3eaac9a5f64a31ccf79ee4eb24d72767197fe932658c0f911ae41e4ef497d6 |
| [calibration_alt_02.jsonl](calibration_alt_02.jsonl) | q=.90,N=1152,e=.25; q=.97,N=576,e=.25/.40 | 4f9eef298bb9d9865ef22a3ce83e5872c59337bbb45662ed8777bcec171f4785 |
| [calibration_alt_03.jsonl](calibration_alt_03.jsonl) | q=.97,N=1152,e=.25/.40 | 305e349faee132b09268a4dbaee187fd39e46e9792c6b3924440303a249da8a9 |

Nie uzyskano danych empirycznych, nie zamrożono protokołu, nie testowano XR ponownie. HOLD dla akwizycji. Dalsza praca powinna koncentrować się na rzeczywistym wspólnym runtime i banku, nie na rozszerzaniu gridu bez nowych informacji.
