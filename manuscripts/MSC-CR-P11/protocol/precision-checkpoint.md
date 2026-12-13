# P11-PREC-0001: symulacja planistyczna, checkpoint częściowy

2026-12-13. Wyłącznie dane syntetyczne. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0; seed generatora 20261213 (SeedSequence [seed,K,scenario,rep]), bootstrap 1102; 5000 losowań sparowanych, 12 zbiorów na komórkę, 4 odpowiedzi na klaster. Q_ref dyskretyzowane do 13 wartości, trzy niezależne czynniki normalne z latentnym ICC 0 albo 0.35; predyktory mają latentne korelacje Pearsona z czynnikiem Q odpowiednio (0.65,0.25) lub (0.45,0.35), nie są to rzeczywiste korelacje Spearmana. Bootstrap przelicza rangi średnie z uwzględnieniem krotności klastrów; warunek >=95% poprawnych replikacji zgodnie z protokołem.

Kod precision.py: SHA256 lokalnego wykonanego pliku 77b58ddddb91b827d6a83336e99ea6de6abd770275442553a87abea090a6c9fa. Testy: PASS: weighted ties, point, explicit paired bootstrap, deterministic replay, degenerate and single-cluster cases.

Poniższy zapis to dokładna transkrypcja zaokrąglonego stdout wykonania, NIE odzyskane wartości poszczególnych replikacji. Proces zakończony timeout przed zapisaniem precision.json. Nie ma sumy kontrolnej pełnego wyniku ani danych replikacyjnych. Nie powtarzać poprawnych obliczeń tylko w celu odtworzenia utraconych szczegółów. K=160, scenariusz 3: UNAVAILABLE. Każdy wiersz: K, scenariusz (0=0.65/0.25 ICC0; 1=0.65/0.25 ICC0.35; 2=0.45/0.35 ICC0; 3=0.45/0.35 ICC0.35), liczba CI o połowie szerokości <=0.20, mediana połowy szerokości (zaokrąglenie stdout).

```text
20 0 4 0.239
20 1 1 0.236
20 2 0 0.251
20 3 0 0.316
40 0 10 0.158
40 1 9 0.184
40 2 9 0.181
40 3 7 0.196
80 0 12 0.122
80 1 12 0.129
80 2 12 0.121
80 3 12 0.147
160 0 12 0.085
160 1 12 0.099
160 2 12 0.093
```

Wstępna reguła planistyczna: >=10/12 zbiorów z CI <=0.20 w każdym scenariuszu. 80 niezależnych klastrów (320 odpowiedzi, 640 pełnych kodowań Q i 640 R) to najmniejszy przetestowany rozmiar spełniający regułę, nie dowód minimalności ani gwarancja precyzji. K=40 nie przechodzi. Nie ma potrzeby kończyć K=160 dla wyboru tej liczebności. Zweryfikować jeden nowy rozmiar pośredni K=60; zachować pojedyncze komórki z dokładnymi replikacjami i sumą kontrolną przed kolejną. Mała liczba zewnętrznych replikacji, jednorodny model latentny i brak symulowanych braków ograniczają uogólnienie. Wyniki nie stanowią testu H1.

## Istniejące oceny eksperckie

Nie powtarzano kwalifikacji czterech wcześniejszych kandydatów. Repozytorium na HEAD 3718e7de17bae4352e381e5efd24d645ba16a503 nie zawiera tabeli rzeczywistych ocen w protocol/. Dodatkowy celowany odczyt publicznych opisów: [Mirzakhmedova i in. 2024](https://link.springer.com/chapter/10.1007/978-3-031-63536-6_8), 320 argumentów z Dagstuhl, 16 tematów i 3 ekspertów, 15 wymiarów, ale brak potwierdzonego niezależnego klucza źródłowego i argumentów LLM według P11. [A dataset of rated conceptual arguments](https://arxiv.org/abs/2607.27499), 951 krytyk, 1458 ocen sześciu ekspertów, inne wymiary, brak potwierdzenia dwóch pełnych ocen Q/R na odpowiedź i klucza P11. [Interpretive arguments](https://doi.org/10.3233/AAC-230014), argumenty ludzi i LLM, ale bez potwierdzenia zgodności rubryki Q/R, niezależnego klucza i praw do materiału. Żaden nie jest potwierdzonym gold H1. Nie pozyskano plików, ocen ani zgód. Prywatne dane UNAVAILABLE; nie twierdzić, że nie istnieją.

T02 częściowy odbiór; nie zamrażać protokołu, nie przechodzić do właściwego T03 bez materiału i autoryzacji.

## P11-PREC-K60: rozliczenie precyzji, 2026-12-13

Wykonano wyłącznie K=60 w czterech wcześniejszych scenariuszach; 5000 replikacji bootstrapu, 12 replikacji zewnętrznych, 4 odpowiedzi/klaster, te same seedy i wersje środowiska. Zmieniono tylko runner: obowiązkowe argumenty --clusters i --scenario, zapis atomowy bez nadpisywania, osobny plik na komórkę, kontrola istniejącego checkpointu. Kod SHA256 d0b4c931aeae715bd3142f9c58386a110078de17e427804f0a39367ebd8e343f (blob f57a7a7aa28588e81c0f379091483e4469922f08). Każdą komórkę zapisano i odczytano zdalnie przed rozpoczęciem następnej. Pliki zawierają 12 podsumowań zewnętrznych na scenariusz (rho, delta, udział ważnych losowań, CI i połowę szerokości), nie 5000 surowych wartości bootstrapu na replikację. Testy bootstrapu PASS w każdym przebiegu, kompilacja Python PASS. Weryfikacja zdalnych blobów zgodna z lokalnymi hashami; nie wykonywano powtórnie K=20/40/80/160.

| Scenariusz | Przedziały spełniające próg | Mediana połowy CI | Maksimum połowy CI | Ważne losowania |
| --- | ---: | ---: | ---: | ---: |
| 0 | 12/12 | 0.141880 | 0.152414 | 100% |
| 1 | 12/12 | 0.159367 | 0.194989 | 100% |
| 2 | 12/12 | 0.156506 | 0.181610 | 100% |
| 3 | 12/12 | 0.165408 | 0.197389 | 100% |

Checkpointy i SHA256 lokalnych plików (zweryfikowane przez identyczność blobów Git):
- [K60-S0](precision_cells/k60-s0.json): `1c7b3b2f32977d487dab16759fc19faed1fcb8110ea39a6450c27384415000a4`
- [K60-S1](precision_cells/k60-s1.json): `065687632972adf55b6e96e01884162af6818ea04309d901f6dfccc2caba93b3`
- [K60-S2](precision_cells/k60-s2.json): `874d07cf5b747f441abcc82a5134b87a985410ac62566b47952920fe22cfebe0`
- [K60-S3](precision_cells/k60-s3.json): `3b126f5d67cf8b71eddd86ef77b1a8a2e1b384785a73bc8ed5b7f0cbb2344c8d`

**Decyzja planistyczna: K=60 niezależnych klastrów testowych, minimum 4 odpowiedzi na klaster (240 kompletnych odpowiedzi, 480 kodowań Q i 480 R).** Jest to najmniejszy z przetestowanych rozmiarów spełniających przyjętą regułę we wszystkich scenariuszach; K=40 nie spełniał reguły, K=80 spełniał. Nie jest to dowód minimalności pośród niebadanych rozmiarów, mocy H1 ani gwarancja osiągnięcia CI w danych rzeczywistych. 12 replikacji zewnętrznych na scenariusz, jednorodny model latentny i brak symulowanych braków ograniczają wniosek. Utrzymać planowany próg 20 jako dolny próg eksploracyjny, nie jako docelową liczebność potwierdzającą. Plan nie obejmuje dodatkowych danych train/dev i kalibracji.

**Rozliczenie T02:** protokół, rubryka, klucz w formie schematu, manifest kandydatów, syntetyczny fixture, walidator i plan precyzji dostępne. Zbiór rzeczywisty z niezależnym kluczem, dwoma pełnymi ocenami Q/R, prawami, rozłącznymi tematami oraz zgodami nadal niepotwierdzony. Nie ponawiano kwalifikacji zbiorów, nie pozyskano ocen i nie zamrożono protokołu. T02 nie ma pełnego odbioru; T03–T05 zależą od brakującego materiału i autoryzacji. Nie ma dalszej pracy w zakresie tego przebiegu bez zmiany warunków.
