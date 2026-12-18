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
