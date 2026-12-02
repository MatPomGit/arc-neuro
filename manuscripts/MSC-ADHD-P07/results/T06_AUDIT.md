# T06: audyt redakcyjny, wersja 0.5.0 (2026-12-02)

Zakres: MSC-ADHD-P07, redakcja szkicu i kontrola zgodności z dowodami, nie zatwierdzenie publikacji. Źródło lokalnie kompilowane: Git blob 5e26b02b5d987aa2d3b1343bf61220e66ff8cd1c, SHA256 b91fb465ef52872ca17befbf88c922391e24bac839c6d38e11463b9fe41e8643. Właściciel naukowy i autor: Mateusz Pomianek. Decyzja właściciela: NOT_VERIFIED.

## Macierz twierdzeń

| Twierdzenie | Dowód i granice |
| --- | --- |
| ADHD i dysregulacja emocji | Beheshti i in. (2020), metaanaliza; nie waliduje proponowanego wyniku ani podpowiedzi |
| H1, MRT, różnica ryzyka, bootstrap, brak wyniku | study.md, study.yaml, T02 i T04; projekt prospektywny, nie weryfikacja H1 |
| Testy estymacji T03 | results/REVIEW_SMOKE.md, 80 replikacji; referencja theta 0,11961, bias 0,00327, RMSE 0,03237, H1 6/10; MNAR 0,11923, 0,03961, 0,05547, 8/10. Nie są szacunkami mocy |
| T05: wartość aktualizacji | results/t05_review_e4.csv, rzędy 7/7/15/15, 100 replikacji w każdym z czterech scenariuszy; 700 podstawowych + 280 dodatkowych dopasowań, nie 980 niezależnych replikacji |
| T05: EB i stabilność | ten sam CSV, 64,85/65,28/77,15/88,70% pokrycia, przedziały warunkowe; brak pełnej kalibracji, brak wniosków klinicznych |
| Wrażliwość kwadratury | results/t05_quadrature_summary.csv; maksymalnie 8,88 p.p. różnicy predykcji, 9,84% niezgodności decyzji dla 7 vs 15 w dużej heterogeniczności |
| Wykonalność badania | study.md, G1–G7, #45; formalne zgody niepotwierdzone, pełna moc NOT_RUN, populacja i N niezatwierdzone |

## Bibliografia

Zweryfikowano identyfikatory DOI i zgodność zakresu cytowań w rekordach wydawców oraz PubMed. Zachowano tytuł Qian w wersji wydawcy (liczba mnoga effects; PubMed/PMC stosuje effect). Dodano dwa źródła, bez deklaracji przeglądu systematycznego lub pierwszeństwa. Ręczna bibliografia APA 7, osiem pozycji; references.bib utrzymany w zgodności z treścią.

| Źródło | Rekord |
| --- | --- |
| Beheshti 2020 | https://doi.org/10.1186/s12888-020-2442-7 |
| Bonanno i Burton 2013 | https://doi.org/10.1177/1745691613504116 |
| Boruvka 2018 | https://doi.org/10.1080/01621459.2017.1305274 |
| Cohn 2023 | https://doi.org/10.1002/sim.9748 |
| Klasnja 2015 | https://doi.org/10.1037/hea0000305 |
| Morris 2019 | https://doi.org/10.1002/sim.8086 |
| Qian 2021 | https://doi.org/10.1093/biomet/asaa070 |
| Zhang 2025 | https://doi.org/10.3758/s13428-025-02885-y |

## Kompilacja i kontrola

Lokalne wykonanie w izolowanym katalogu, dwukrotne `pdflatex -no-shell-escape -halt-on-error -file-line-error -interaction=nonstopmode main.tex`: PASS, 8 stron A4. Ostateczny PDF SHA256 cfd3076e2c2d2d645971bbd6627490aa087745cb67451d6121d730b39d1b601f. Brak overfull/underfull i nierozwiązanych odwołań w końcowym logu; jedynie ostrzeżenie epstopdf o wyłączonym shell escape (celowe). Wizualnie sprawdzono render wszystkich ośmiu stron oraz szczegółowo stronę wyników i bibliografii; poprawiono przekroczenia marginesu i samotny wyraz na początku strony. Dwie tabele i wektorowy wykres TikZ z oznaczeniem jednostek i źródłem. PDF pozostaje lokalnym artefaktem kontroli, nie publikacją Pages ani zatwierdzoną wersją.

Kryterium T06 jeszcze nieodebrane: kompilacja lokalna PASS dla identycznego źródła, recenzja E3 oczekiwana, CI dokładnego HEAD i merge osobno, decyzja właściciela NOT_VERIFIED. Nie zmieniono H1, danych ani kodu analiz, nie zatwierdzono publikacji, nie rozpoczęto badania.

## E4: korekta 0.5.1 (2026-12-02)

Recenzja E3: MINOR REVISION, 89/100, PR #112, review 6144144377. F01: pięć przedziałów odpowiedzi i pierwszeństwo STOP; jawny iloraz OPE z mianownikiem dostępnych epizodów, prawdopodobieństwem alokacji, komórkowym modelem obserwacji i warunkami wsparcia. F02: pięć scenariuszy wrażliwości (po 20 replikacji, rząd 7), przedziały średniej Monte Carlo, pokrycie EB, MCSE, mianowniki, ESS i częstość wyboru A=1. F03: inicjalizacja i aktualizacja stanu, retencja, nominalna rezygnacja i braki, równania DGP, kara i optymalizator. F04: liniowa skala pozioma SD. F05: terminologia i zapis autor–data APA 7 (et al. i & w nawiasach). Zachowano osiem DOI oraz H1. Bez zmian danych, kodu i statusu naukowego, bez ponownej pełnej symulacji.

Kompilacja dokładnego źródła: Git blob d91739a5cc6c8afe22dd26e1b3593d25f5fd2594; SHA256 c997d9628ca35f7dbc6901be6f24cbe4febfe1d2b940eb1013db3821658b2e80. Dwa lokalne przebiegi pdflatex -no-shell-escape -halt-on-error -file-line-error -interaction=nonstopmode main.tex PASS; 9 stron A4, brak overfull/underfull i undefined. PDF SHA256 32370828adcee943b334cadc49cc00fbe9cc12d26b403e38d679192ddda1fe32. Kontrola renderów, rozmieszczenia tabel i wykresu, poprawiono podział bibliografii. Zgodność zakresu nowych danych z CSV T05: pięć wybranych scenariuszy, wszystkie przedziały OPE obejmują zero. Ograniczenia z E2 pozostają. CI dokładnego HEAD i merge oraz odbiór E5 odrębne; właściciel NOT_VERIFIED. Nie publikowano PDF ani nie scalano PR.

## E5: odbiór redakcyjny (2026-12-02)

Rewizja źródłowa `f189b849ff91e8c13e5a57ba7d2610d546198479`, blob LaTeX `d91739a5cc6c8afe22dd26e1b3593d25f5fd2594`, SHA256 `c997d9628ca35f7dbc6901be6f24cbe4febfe1d2b940eb1013db3821658b2e80`: zgodność lokalna i zdalna. Ponowna kompilacja w odrębnym katalogu, dwa przebiegi pdflatex z -no-shell-escape -halt-on-error -file-line-error -interaction=nonstopmode: PASS, 9 stron A4, brak overfull/underfull i undefined; ostrzeżenie epstopdf o wyłączonym shell escape jest oczekiwane. PDF z powtórzenia SHA256 `dddab7dcd75ac1a2e9357bf752cf834d7cc204eec4d6db825e9899ae6b5d307f` (nie wymaga się bitowej identyczności PDF z E4). Sześć blobów kodu/testów zgodnych lokalnie i zdalnie; 25/25 testów Python ponownie PASS (0,271 s). Sprawdzono 35/35 wartości nowej tabeli względem lokalnego zweryfikowanego wyciągu T05 po zaokrągleniu half-up; zdalny wyciąg 21 wierszy zachował sumę kontrolną FNV32 1992311968 z odbioru T05. Wszystkie pięć przedziałów OPE obejmuje zero. H1 identyczna z study.yaml, zbiory ośmiu DOI zgodne, protokół niezamrożony. F01–F05 odebrane redakcyjnie; nie powtarzano całej symulacji. CI 46801085820 na rewizji E4: kontrakt, struktura, budżety, offline testy i schema PASS dla HEAD i merge, testy manuskryptów IN_PROGRESS, kompilacja CI PENDING. Nie jest to pozytywny wynik pełnego CI.

Decyzja E5: techniczny i merytoryczny odbiór szkicu PASS. T06 BLOCKED, ponieważ wymagane kryterium decyzji właściciela naukowego nie zostało potwierdzone. Komenda E5 nie zastępuje tej decyzji. Wznowienie: jawna decyzja właściciela o odbiorze szkicu 0.5.1, następnie kontrola aktualnego HEAD i CI oraz odrębna autoryzacja ewentualnego scalenia. Wersja pozostaje 0.5.1, IDEA/DEFER bez zmian; brak zgód na badanie (#45 otwarte), publikację i wdrożenie. Nie wykonano merge.
