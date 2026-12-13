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
