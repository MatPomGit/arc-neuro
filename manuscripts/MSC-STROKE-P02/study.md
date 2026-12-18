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
