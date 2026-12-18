# Prospektywny plan badania: MSC-APH-P02

scientific_owner: Mateusz Pomianek (MatPomGit)

Status: IDEA_HOLD; protokół niezamrożony, brak wyników.

## Pytanie badawcze

Czy adaptacyjny dobór hierarchii wskazówek semantycznych i fonologicznych poprawia odroczone nazywanie względem stałej hierarchii wskazówek?

## Hipoteza robocza H1

Adaptacyjny dobór wskazówek zwiększa poprawność samodzielnego nazywania w odroczonym pomiarze względem stałej sekwencji przy wyrównanym czasie treningu.

## Projekt i populacja

Prospektywne kontrbalansowane porównanie równoważnych zestawów bodźców o wyrównanej trudności. Ustalić ocenę odpowiedzi przez logopedę i oddzielić zadania trenowane od nietrenowanych.

Osoby dorosłe z afazją anomiczną; etiologia i nasilenie do kwalifikacji klinicznej

Jednostka analizy: Osoba; obiekty i sesje zagnieżdżone. Kandydat na podstawie symulacji: 60 analizowalnych osób; 80 rekrutowanych przy 15% utraty i zaokrągleniu do 20, oddzielnie pilotaż 20. Nie jest to zatwierdzona liczebność.

## Wskaźnik główny

Poprawne samodzielne nazywanie po odroczeniu (proporcja). Odsetek prezentacji z poprawną nazwą bez wskazówki w ustalonym oknie; odpowiedzi nieobserwowalne kodowane osobno.

## Wskaźniki dodatkowe

Czas nazywania, liczba wskazówek, transfer do nowych bodźców.

## Analiza i ograniczenia

Sparowane różnice udziałów odpowiedzi poprawnych z uwzględnieniem uczestników i bodźców; plan rozróżnia efekt treningu i transfer.

Nie zakładać skuteczności klinicznej ani zastępowania logopedii. Odróżnić trudność językową od trudności rozpoznania bodźca. Inny cel niż komunikacja wspomagana w MSC-APH-P01.

Protokół i etyka: Niepotwierdzone; plan nie upoważnia do rekrutacji, pomiarów ani publikacji. Plan maszynowy: [study.yaml](study.yaml).

## Kalibracja i analiza wrażliwości (SAP, wersja robocza)

Logistyczny GLMM z efektami losowymi osoby i bodźca oraz stałymi efektami warunku, okresu i trudności; test warunkowego kontrastu logitowego, osobno standaryzowana marginalna różnica prawdopodobieństw. Generator nie odtwarza osobnego etapu treningu ani opóźnienia pomiaru.

E1.18: N=60, moc 0.9011, empiryczny błąd I rodzaju 0.0530, próg 2.7385475990. 10000 replikacji na etap, trzy niezależne etapy. Liczebność robocza 80 + odrębny pilotaż 20. Dane pochodzą z raportu autora; SHA-256 źródła zgodny. Surowe checkpointy nie zostały niezależnie odtworzone.

Scenariusze E1.19: efekty 0,2 i 0,3, SD osób 1,1, SD bodźców 0,8, liczba prób 12/40, 15% braków prób MCAR, dodatkowo 10% awarii dla AGN oraz scenariusz łączny niekorzystny. Ocena niezależnych replikacji przy zamrożonym progu E1.18, przed ponowną kalibracją. Źródło wspólne: [kod i raport kalibracji](../../scripts/neurorehab). Protokół nadal niezamrożony.
