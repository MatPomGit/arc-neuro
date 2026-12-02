# T05: recenzja i rozszerzona analiza syntetyczna (2026-12-02)

Wyniki E2 w T05.md mają charakter historyczny. E4: 25/25 testów lokalnych PASS, 700 podstawowych replikacji (4×100 + 15×20), 200 ponownych dopasowań rzędu 15 na tych samych ziarnach i 80 dopasowań na 20 sparowanych zbiorach dla czterech ustawień. 980/980 deklaracji sukcesu optymalizatora, nie 980 niezależnych replikacji. Maksymalny projektowany gradient w podstawowym przebiegu 0,114, średnie w CSV; zbieżność flagi nie gwarantuje identyfikowalności ani dokładności. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, ziarno 20261203 (arbitralne). Manifest i skrócone wyniki w t05_review_manifest.json, t05_review_e4.csv, t05_quadrature_summary.csv. Dane syntetyczne. Pełny tryb mocy NOT_RUN.

## Reprodukcja

Z katalogu manuskryptu, z OPENBLAS_NUM_THREADS=1, polecenia:

- `python -B -m unittest discover -s tests -v`
- `python -B analysis/heterogeneity_review.py --workers 4 --key-reps 100 --reps 20 --scenario zero --scenario small --scenario reference --scenario large --output results/t05_review_key.json`
- `python -B analysis/heterogeneity_review.py --workers 4 --key-reps 100 --reps 20 --scenario reset --scenario carry --scenario drop10 --scenario drop25 --scenario mcar --scenario mar --scenario mnar --scenario n40 --scenario n120 --scenario n200 --scenario n400 --scenario selection_zero --scenario selection_high --scenario drop_informative --scenario mar_profile --output results/t05_review_sensitivity.json`
- `python -B analysis/heterogeneity_review.py --workers 4 --key-reps 100 --reps 20 --order 15 --scenario large --scenario reference --output results/t05_review_high_order.json`
- `python -B analysis/quadrature_check.py --reps 5 --workers 4 --output results/t05_quadrature.csv`

CLI zapisuje pełne per-replikacyjne JSON, długie CSV i SVG dla scenariuszy kluczowych, wraz z licznikami, manifestem i Wilsonem dla proporcji sukcesu optymalizatora. W repozytorium pozostawiono zwarty wyciąg (zaokrąglenie do 7 miejsc; wszystkie metryki pierwotnego kontrastu, OPE, pokrycia i SD w 21 wierszach mają n równe liczbie replikacji; pozostałe wybrane średnie). Pełne pliki nie są w repozytorium; hashe w manifeście dotyczą rzeczywistego lokalnego wykonania; powtórzenie bitowe zależy od środowiska numerycznego. Testy obejmują gradient względem różnic skończonych, reguły rejestru, decyzje po zmianie późnych Y, przedziały i eksport.

## Wynik główny eksploracyjny

Kontrast parowany: aktualizacja indywidualna na pierwszej sesji minus ten sam model populacyjny bez aktualizacji, na tych samych późnych historiach testowych; osoby testowe nie uczestniczą w uczeniu populacyjnym. Cold-start oceniono odrębnie na pierwszej sesji. Wartość referencyjna z utajonych ryzyk tylko do oceny; OPE z losowania i wag obserwacji. Przedziały t średniej Monte Carlo nie są CI efektu empirycznego.

| SD losowego nachylenia DGP | Rząd | n replikacji | Przyrost referencyjny (p.p.) | 95% przedział MC (p.p.) | OPE (p.p.) | 95% przedział MC OPE (p.p.) |
| --- | ---: | ---: | ---: | --- | ---: | --- |
| 0 | 7 | 100 | -0,026 | [-0,062; 0,010] | 0,037 | [-0,117; 0,191] |
| 0,2 | 7 | 100 | 0,015 | [-0,039; 0,068] | -0,059 | [-0,300; 0,182] |
| 0,5 | 15 | 100 | 0,253 | [0,149; 0,358] | 0,233 | [-0,156; 0,621] |
| 1,0 | 15 | 100 | 3,467 | [3,133; 3,800] | 4,033 | [3,291; 4,775] |

Dla umiarkowanego SD przewaga nad A=1 1,462 p.p., nad kontekstową 0,320 p.p.; dla dużego 4,139 i 3,323 p.p. Nie utożsamiać tych komparatorów z dodatkową wartością aktualizacji. Wynik przy umiarkowanym SD jest niewielki, OPE obejmuje zero. Przy dużym SD w tych założeniach przewaga wyraźniejsza. Nie oceniano wartości sekwencyjnego wdrożenia T05, brak podstaw do wniosków klinicznych.

## Niepewność indywidualna, selekcja i stabilność

Standaryzacja efektu na wspólnej siatce C=0/1 i historii poprzedniego A=0/1, równe wagi, profil osoby zachowany. Warunkowe 95% przedziały EB z kwadratury przy ustalonych oszacowanych parametrach populacyjnych. Empiryczne pokrycie prawdy syntetycznej 64,85%, 65,28%, 77,15%, 88,70% w czterech scenariuszach tabeli; średnie szerokości odpowiednio 0,119, 0,160, 0,305, 0,485 na skali ryzyka. Przy MAR zależnym od profilu pokrycie 51,63%. Przedziały nie są skalibrowane, nie obejmują niepewności parametrów populacyjnych, NIE stosować do decyzji indywidualnych. Niskie pokrycie to wynik negatywny, a nie powód do odrzucenia niewygodnych replikacji. Przy SD=0 dolna granica 0,05 uniemożliwia oszacowanie dokładnego zera; 58% granicznych nachyleń. Wrażliwość na granicę 0,005 i rząd oceniono na sparowanych zbiorach. W dużej heterogeniczności maksymalna różnica predykcji 7 vs 15 wyniosła 8,88 p.p., niezgodność decyzji 9,84%; 11 vs 15 odpowiednio 1,54 i 0,89 p.p. Rząd 15 nie jest dowodem dokładności absolutnej. Średnie przy SD 0,5 i 1,0 po zwiększeniu rzędu zachowały wnioski. Potrzeba dalszej kalibracji przed użyciem do decyzji.

Zgodność C=0/C=1 przy SD 0,5 wyniosła 80,35%/92,83%, przy SD 1,0 75,20%/79,70%; odsetki decyzji A=1 i mianowniki w CSV. Porównanie retrospektywne między sesjami nie jest niezależnością sesji ani dowodem stabilnej cechy. Selekcja zależna od poprzedniego Y, rezygnacja zależna od historii i niezależna, reset, MCAR, MAR(C,A), MAR_H(C,A,x), MNAR oraz różne N. Średnie planowane/odbyte/dostępne i późne obserwowane okazje w CSV; q(C,A,x) dla MAR_H, q(C,A) dla pozostałych, MNAR jest celowo niepoprawną specyfikacją. Likelihood i posterior warunkują na obserwowanych epizodach; zależność dostępności od nieobserwowanego Y może być informatywna. Nie gwarantuje to poprawności MAR dla ogólnej historii. Rezygnacja między sesjami w scenariuszu informatywnym zależy od ostatniego Y (nie od przyszłości), nominalna stopa nie jest faktyczną. Wysoka selekcja może osiągnąć prawdopodobieństwo 1 (porównanie z uniform). Przedziały i niepewność nie rozwiązują truncation. N empiryczne, mocy H1 i bezpieczeństwa nie zatwierdzono.

F01–F06: wykonane analizy wrażliwości i diagnostyka, nie pełna walidacja. Wniosek warunkowy: potencjalna korzyść aktualizacji przy dużej heterogeniczności, niskie pokrycie przedziałów indywidualnych i ograniczona identyfikowalność. Dalsza kalibracja wymagana przed rzeczywistym badaniem. T05 REVIEW_PENDING na E4, IDEA/DEFER bez zmian.

## E5: odbiór syntetyczny (2026-12-02)

Na rewizji E4 `87eeb30b82f2c83f55af4f0df2c42e7aa0d274b7` porównano siedem lokalnych i zdalnych blobów kodu/testów (zgodne); SHA256 czterech źródeł i czterech pełnych lokalnych artefaktów zgodne z manifestem. Ponownie 25/25 testów PASS (0,526 s). Odczyt zachowanych plików: 700/700 replikacji podstawowych, 200/200 ponownych dopasowań rzędu 15 oraz 80/80 dopasowań kwadratury z flagą sukcesu. Odtworzono 21×39 pól tabeli z lokalnych JSON, porównano znormalizowane wartości CSV (zgodna suma kontrolna FNV32 1992311968); cztery maksima zestawienia kwadratury zgodne z lokalnym CSV po zaokrągleniu. Niezależne ponowne wykonanie podzbioru: `OPENBLAS_NUM_THREADS=1 python -B analysis/heterogeneity_review.py --workers 2 --key-reps 3 --reps 3 --scenario reference --scenario large --order 15 --output /tmp/e5_recheck.json`; 6/6 zbieżnych, 510/510 wartości per-replikacyjnych identycznych z pierwszymi trzema replikami każdego scenariusza wcześniejszego pełnego pliku wysokiego rzędu. Nie uruchomiono ponownie wszystkich 980 dopasowań. E5 potwierdza reprodukowalność podzbioru i spójność dowodów, nie pełną kalibrację, moc H1 ani gotowość badania. Pełne pliki per-replikacyjne pozostają odtwarzalne z CLI, zdalnie przechowywane są wyciągi i manifest.

F01–F06 odebrane jako analiza eksploracyjna. GO T05 wyłącznie w zakresie kryterium roadmapy: wyniki z niepewnością, ograniczenia i analiza wrażliwości. Nieadekwatne pokrycie EB i wrażliwość kwadratury pozostają jawnymi wynikami negatywnymi; nie stosować do decyzji indywidualnych. T06 READY do redakcji i audytu, decyzja właściciela nadal wymagana. CI head/merge w chwili odbioru E4: kontrakt, budżety, testy ogólne i schema PASS, pozostałe w toku; brak zgody na scalenie, publikację i badanie. #45 otwarte; IDEA/DEFER bez zmian.
