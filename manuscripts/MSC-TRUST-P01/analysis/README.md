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
