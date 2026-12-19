# Prospektywny plan badania: MSC-STROKE-P02

scientific_owner: Mateusz Pomianek (MatPomGit)

Status: IDEA_HOLD; protokół niezamrożony, brak wyników.

## Pytanie badawcze

Czy wskazówki dostosowane do rozkładu spojrzenia poprawiają eksplorację przestrzeni względem wskazówek stałych u osób z zaniedbywaniem stronnym po udarze?

## Hipoteza robocza H1

Adaptacyjne wskazówki zwiększają odsetek poprawnie odnalezionych celów w zaniedbywanej półprzestrzeni w niezależnej próbie bez wskazówek.

## Projekt i populacja

Porównanie z wyrównaną liczbą zadań i wskazówek, kontrolą kolejności oraz niezależną próbą bez podpowiedzi. Wstępnie walidować kalibrację, jakość śledzenia i mapowanie pola widzenia.

Osoby po udarze z potwierdzonym klinicznie zaniedbywaniem stronnym

Jednostka analizy: Osoba; próby wyszukiwania zagnieżdżone. Kandydat na podstawie symulacji: 120 analizowalnych osób; 160 rekrutowanych przy 15% utraty i zaokrągleniu do 20, oddzielnie pilotaż 20. Nie jest to zatwierdzona liczebność.

## Wskaźnik główny

Poprawne wykrywanie celów w zaniedbywanej półprzestrzeni bez wskazówek (proporcja). Liczba poprawnie wykrytych celów podzielona przez liczbę zaplanowanych celów w niezależnej próbie; osobno utrata śledzenia i niewykonanie próby.

## Wskaźniki dodatkowe

Asymetria eksploracji, czas wykrywania i jakość sygnału gaze.

## Analiza i ograniczenia

Analiza sparowanych zmian na poziomie osoby; kontrola asymetrii wyjściowej, jakości sygnału i braków. Decyzję o liczebności podjąć po pilotażu.

Rozdzielić zaniedbywanie stronne i ubytek pola widzenia; kwalifikacja kliniczna jest konieczna. Badanie uwagi przestrzennej, odrębne od treningu poznawczo-ruchowego VR w MSC-STROKE-P01.

Protokół i etyka: Niepotwierdzone; plan nie upoważnia do rekrutacji, pomiarów ani publikacji. Plan maszynowy: [study.yaml](study.yaml).

## Kalibracja i analiza wrażliwości (SAP, wersja robocza)

Logistyczny GLMM z efektami losowymi osoby i bodźca oraz stałymi efektami warunku, okresu i trudności; test warunkowego kontrastu logitowego, osobno standaryzowana marginalna różnica prawdopodobieństw. Spośród 20 prób połowa dotyczy zaniedbywanej półprzestrzeni (pięć na warunek). Kodowanie referencyjne oznacza, że współczynnik warunku jest kontrastem po stronie zaniedbywanej; przewidziano interakcję warunku ze stroną. Generator nie odtwarza osobnego etapu transferu.

E1.18: N=120, moc 0.8813, empiryczny błąd I rodzaju 0.0527, próg 3.9422398634. 10000 replikacji na etap, trzy niezależne etapy. Liczebność robocza 160 + odrębny pilotaż 20. Dane pochodzą z raportu autora; SHA-256 źródła zgodny. Surowe checkpointy nie zostały niezależnie odtworzone.

Scenariusze E1.19: efekty 0,2 i 0,3, SD osób 1,1, SD bodźców 0,8, liczba prób 12/40, 15% braków prób MCAR, dodatkowo 10% awarii dla AGN oraz scenariusz łączny niekorzystny. Ocena niezależnych replikacji przy zamrożonym progu E1.18, przed ponowną kalibracją. Źródło wspólne: [kod i raport kalibracji](../../scripts/neurorehab). Protokół nadal niezamrożony.

## Wyniki analizy wrażliwości E1.20

Raport autora z 19.12.2026: 9 scenariuszy, po 10000 replikacji pod H0 i H1. 3/9 spełnia oba kryteria na podstawie częstości i przedziałów Cloppera–Pearsona; brak pełnego JSON oznacza, że liczba nieudanych dopasowań i flagi kwalifikacji pozostają niepotwierdzone.

| Scenariusz | Błąd I rodzaju | Moc | Kryteria na podstawie CI |
| --- | ---: | ---: | --- |
| reference | 0.0545 | 0.8770 | PASS |
| effect_030 | 0.0594 | 0.6509 | Niespełnione |
| effect_020 | 0.0543 | 0.3447 | Niespełnione |
| person_sd_110 | 0.0556 | 0.8435 | Niespełnione |
| item_sd_080 | 0.0540 | 0.8517 | PASS |
| trials_12 | 0.0497 | 0.6770 | Niespełnione |
| trials_40 | 0.0568 | 0.9926 | Niespełnione |
| loss_015 | 0.0552 | 0.8209 | PASS |
| joint_adverse | 0.0489 | 0.3250 | Niespełnione |

Nie zmieniono roboczego N. Dalsza analiza obejmie 20 i 40 prób, efekty 0,3 i 0,2 oraz ponowną kalibrację na siatce N co 20. Należy odrębnie sprawdzić obciążenie i zmęczenie uczestników. Raport: [wyniki E1.20](../../scripts/neurorehab/sensitivity_e119_console.json).
