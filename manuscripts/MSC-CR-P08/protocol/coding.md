# T01–T02: kodowanie założeń i uzasadnień

Wersja 0.1.2, 2026-12-24. Właściciel naukowy: Mateusz Pomianek. Projekt prospektywny; protokół niezamrożony, bez danych uczestników i zgody na rekrutację.

## T01. Macierz dowodów i decyzja

| Źródło (DOI) | Wkład | Granica wnioskowania |
| --- | --- | --- |
| Erduran, Simon i Osborne (2004), 10.1002/sce.20012 | Struktura argumentacji według Toulmina | Dyskurs szkolny, nie walidacja promptów |
| Osborne, Erduran i Simon (2004), 10.1002/tea.20035 | Ocena jakości argumentacji uczniów | Nie dotyczy interakcji z LLM |
| Habernal i Gurevych (2016), 10.18653/v1/D16-1129 | Wielowymiarowa ocena przekonującej argumentacji | Przekonująca forma nie jest równoznaczna z poprawnością |
| Bastani i in. (2025), 10.1073/pnas.2422633122 | Rozróżnienie wykonania wspomaganego od samodzielnych kompetencji | Matematyka i interwencja, nie dowód H1 |
| Engagements with GPT responses and learner prompts in ChatGPT-based learning of English argumentative writing logic and their impacts (2025), 10.1016/j.caeai.2025.100489 | Relacja interakcji z AI z rozwojem argumentacji pisemnej | Inna populacja, język i wynik |
| Unpacking student-AI engagement: the role of argumentation in shaping behavioural and cognitive learning processes (2026), 10.1080/0144929X.2026.2662407 | Argumentacja w promptach a zaangażowanie poznawcze | Studenci, nie bezpośrednia jakość niezależnego uzasadnienia ucznia |

Identyfikatory i zakres sprawdzono w rekordach wydawców/ACL/PubMed 2026-12-13. Przegląd ukierunkowany, nie systematyczny. GO dla opracowania protokołu: wartość stanowi pomiar ujawniania założeń oraz jego związku z jakością bezpośredniego uzasadnienia własnej odpowiedzi. P07 bada ton rekomendacji, P09 odpowiedzialność/relacje, P10 transfer odroczony; nie są wynikami P08. H1 prospektywna, niepotwierdzona. Decyzja nie autoryzuje badania.

## T02. Jednostka i rubryka

Jednostka: uczeń × zadanie; pierwszy naturalny prompt przed odpowiedzią AI oraz bezpośrednie uzasadnienie własnego rozwiązania po interakcji, zapisane bez dostępu do AI w fazie uzasadniania. Kontekst zadania dostępny koderom; nie imputować intencji ani ukrytych przekonań. Kolejne prompty nie wchodzą do miary głównej. Brak promptu lub uzasadnienia jest brakiem obserwacji, a nie zerem.

Przed akwizycją niezależny panel ma ustalić dla każdego zadania klucz koniecznych przesłanek, dopuszczalne parafrazy i alternatywne ścieżki rozwiązania (nie wymuszać jednej poprawnej strategii). Do głównego mianownika włączać wyłącznie przesłanki konieczne wspólne dla wszystkich dopuszczonych ścieżek rozwiązania; przesłanki swoiste dla strategii analizować eksploracyjnie. Nie wybierać mianownika na podstawie późniejszego uzasadnienia ani jakości odpowiedzi. Klucz zamrozić przed kodowaniem. Zadania bez jednoznacznego, uzgodnionego mianownika nie wchodzą do analizy głównej; liczbę wyłączeń raportować. Przesłanka podana w treści zadania sama w sobie nie jest ujawnieniem jej przez ucznia. Nie wymagać literalnego powtórzenia, wystarczy jednoznaczne odwołanie semantyczne. Dla każdej przesłanki:

| Kod | Znaczenie |
| --- | --- |
| 1 | Wyrażona jednoznacznie w prompcie, również przez parafrazę |
| 0 | Brak jednoznacznego ujawnienia mimo stosowalności klucza |
| NA | Niekodowalne: brak materiału lub niejednoznaczność stosowalności klucza; przyczyna obowiązkowa |

Odróżniać twierdzenie błędne od pominięcia; błędna przesłanka nie otrzymuje 1 za poprawne ujawnienie przesłanki kluczowej, oznaczyć dodatkową flagą błędu. K oznacza liczbę stosowalnych pozycji klucza, A liczbę kodów 1. U=K-A (liczba nieujawnionych), p=A/K (odsetek ujawnionych), tylko gdy K>0 i wszystkie K pozycje mają kod 0/1; w innym przypadku miara główna NA. Jawnie raportować K i U. Nie traktować U jako dowodu rzeczywistej nieświadomości ucznia. Kodowanie jakości uzasadnienia jest odrębne od kodowania promptu.

| Wymiar jakości uzasadnienia | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Trafność przesłanek | Brak lub błąd zasadniczy | Częściowo poprawne | Adekwatne do wniosku |
| Spójność inferencyjna | Wniosek bez związku z przesłankami | Związek częściowy | Poprawny jawny tok rozumowania |
| Wykorzystanie dowodów | Brak podstaw | Podstawy niepełne | Właściwe i wystarczające podstawy |
| Ograniczenia | Pominięcie istotnych ograniczeń | Częściowe rozpoznanie | Adekwatne warunki i ograniczenia |

W banku [task_bank.json](task_bank.json) C01 i C02 mają po dwie atomowe przesłanki: każdą kodować niezależnie (jedna ujawniona daje A=1 przy K=2). Nie dzielić punktu 1 na ułamki. Poprawna alternatywna strategia lub wystarczający dowód wykonalności wybranej opcji nie wymaga wyliczania wszystkich odrzuconych opcji. W I02 dopuszczalne jest zarówno preferowanie komunikatu biblioteki, jak i wstrzymanie decyzji do weryfikacji oficjalnego źródła; status czwartku musi pozostać niepotwierdzony. W D01 wybór A oceniać niezależnie od uogólnienia na szkołę (ostatni wymiar). Trafność dotyczy merytorycznego wniosku, spójność reguły rozumowania, dowody wystarczających danych, ograniczenia granic wniosku. Nie przenosić automatycznie pojedynczego błędu na wszystkie wymiary. Brak lub pominięcie całego uzasadnienia: NA, nie Q=0. Udzielona odpowiedź bez podstaw może mieć 0 w adekwatnym wymiarze, również przy poprawnym wniosku.

Q = suma czterech ocen (0–8), bez imputacji. Zadania projektować tak, aby wszystkie cztery wymiary były stosowalne. Nie oceniać stylu, długości, ortografii ani samej zgodności odpowiedzi z AI. Rubryka i wagi równe stanowią propozycję do oceny treściowej, nie zwalidowaną skalę.

## Niezależność, zgodność i kontrola jakości

Dwóch koderów ocenia wszystkie jednostki niezależnie, w losowej kolejności. Osobne zestawy promptów i uzasadnień z rozłącznymi identyfikatorami, bez dostępu do drugiej oceny, hipotezy kierunkowej, danych demograficznych, wyników drugiej fazy i odpowiedzi AI. Koordynator łączy klucze po zakończeniu ocen. Szkolenie na odrębnym banku fikcyjnym; po szkoleniu zamrozić instrukcję przed niezależną oceną materiału. Rozbieżności rozstrzyga trzeci przeszkolony koder bez dostępu do hipotezy; zachować surowe oceny, uzasadnienia rozstrzygnięć i wersję rubryki. Raportować zgodność przed uzgodnieniem.

Dla kodów 0/1: kappa Cohena, odsetek zgodności, tablica 2×2 i marginesy; NA raportować oddzielnie. Dla czterech wymiarów Q: liniowo ważona kappa, a dla sumy Q: ICC(A,1), model dwuczynnikowy, zgodność bezwzględna, pojedynczy pomiar. 95% CI przez bootstrap klastrowy po szkole (2000 replik, seed 808), przy co najmniej 20 informatywnych niezależnych szkołach: losować szkoły z powtórzeniami, zachować wszystkie pary ocen wszystkich uczniów wraz z brakami, obliczać percentyle 2,5 i 97,5 z interpolacją liniową na estymowalnych replikacjach. Nie raportować CI przy nieestymowalnej estymacie punktowej lub ponad 5% nieestymowalnych replikacji. Raportować liczbę replikacji poprawnych i nieestymowalnych, szkół, uczniów oraz braków; 20 szkół i 95% poprawnych replik to ostrożnościowe minima, nie gwarancja pokrycia. Implementacja: school_cluster_ci w [t02_bootstrap.py](../analysis/t02_bootstrap.py). Nie imputować kappy/ICC przy degeneracji; zgłosić nieestymowalność. Proponowana bramka przed analizą główną: kappa dla kodów 0/1 i każdego wymiaru ≥0,70 oraz ICC ≥0,75; raportować CI i rozkłady, progi są operacyjne, nie uniwersalne. Niespełnienie bramki: rewizja rubryki na materiale szkoleniowym, ponowna niezależna ocena według jawnej wersji; brak potwierdzenia po rewizji oznacza analizę eksploracyjną, nie potwierdzającą. Żaden wynik zgodności nie został jeszcze zmierzony.

## Estymand i analiza prospektywna

H1: wyższy p współwystępuje z wyższym Q. Pierwszorzędowy estymand: współczynnik regresji Q dla wzrostu p o 0,10, skorygowany o log(1+liczba słów promptu), log(1+liczba słów uzasadnienia) i poziom edukacji (kategorie). Główny model: regresja liniowa OLS z efektami stałymi sześciu zadań i szkół, zachowująca współczynnik wzrostu p o 0,10 i wcześniej ustalone współzmienne (bez interakcji dobieranych po wyniku). Powtórzenia ucznia oraz zależność między uczniami w szkole obsłużyć przez klastrowanie całych szkół; szkoła jest jednostką resamplingu, a nie pojedynczy uczeń ani zadanie. Warunek inferencji: co najmniej 20 informatywnych niezależnych szkół, pełny rząd macierzy modelu oraz wcześniej potwierdzona symulacyjnie kalibracja przedziału 95 procent z korektą małopróbkową CR2/Satterthwaite lub równoważną zwalidowaną metodą; 20 to minimum projektowe, nie gwarancja. Przy mniej niż 20 szkołach lub niespełnieniu pozostałych kryteriów raportować oszacowanie opisowe dla obserwowanych szkół, bez potwierdzającego CI i p. Nie przechodzić na naiwny bootstrap uczniów. Dla kontroli zgodności koderów stosować bootstrap całych szkół (wszystkie dane wszystkich uczniów), 2000 replik, seed 808, ten sam próg estymowalności replik; jeżeli mniej niż 20 informatywnych szkół, podać punktowe QA, rozkłady i brak CI dla uogólnienia. Historyczny bootstrap uczniów pozostaje wyłącznie warunkowy dla niezależnych uczniów, nie jest metodą głównej wieloszkolnej analizy. Przed zamrożeniem sprawdzić pokrycie, zbieżność i moc na siatce liczby szkół i uczniów; 240 + 40 pozostaje orientacyjnym scenariuszem, który nie potwierdza wymogu liczby szkół. Raportować estymatę, CI, rozkłady p i Q, liczebności oraz braki. Wrażliwość: bez długości uzasadnienia (możliwy mediator), model z porządkowym Q oraz oddzielne wyniki wymiarów jako eksploracyjne. Nie interpretować współczynnika przyczynowo. Uzgodnione oceny do analizy; wrażliwość na oceny każdego kodera osobno. Liczebność próby, dobór zadań i populację ustalić przed akwizycją, bez post hoc doboru na podstawie H1. T04 pozostaje zależne od rzeczywistych danych.

## Ochrona danych

Wyłącznie po wymaganych zgodach i uzgodnieniu z administratorem danych: minimalizacja danych, odpowiednia zgoda opiekuna i assent ucznia według decyzji etycznej/prawnej, możliwość odmowy bez konsekwencji. Nie przesyłać identyfikatorów ani danych wrażliwych do LLM. Lokalna kontrola i redakcja nazw, adresów, szkół, kontaktów, identyfikatorów pośrednich i wolnego tekstu przed udostępnieniem koderom. Używać pseudonimów losowych; klucz mapowania szyfrowany, oddzielny i dostępny wyłącznie upoważnionemu koordynatorowi. Pseudonimizacja nie oznacza anonimizacji; sprawdzić ryzyko ponownej identyfikacji przed jakimkolwiek udostępnieniem. Przechowywanie i retencja według zatwierdzonego planu. Publiczne repozytorium: wyłącznie protokół, fikcyjne przykłady i dopuszczone zagregowane wyniki. Nie zamieszczać surowych wypowiedzi małoletnich.

## Przykład fikcyjny i status

Zadanie fikcyjne: wybór rozwiązania przy dwóch koniecznych warunkach (K=2). Prompt ujawnia jeden: A=1, U=1, p=0,5. Przykładowe uzasadnienie z ocenami 2,1,1,0 daje Q=4. Jeśli drugi warunek jest NA, p i U są NA. To ilustracja arytmetyczna, nie dane ani test rzetelności.

T01: GO metodologiczne. T02: opracowano projekt rubryki i analizy; ocena treściowa, rzeczywiste szkolenie i test zgodności pozostają niezweryfikowane. Brak zamrożenia protokołu i zgód. T03: nie rozpoczynać akwizycji.


## Decyzja audytu 2026-12-13

Wybrano prospektywnie uczniów dwóch sąsiednich poziomów edukacji (klasy VII–VIII, orientacyjnie 13–15 lat), a nie mieszaninę młodzieży i dorosłych. Sześć krótkich zadań z trzech domen (po dwa: ocena informacji, interpretacja danych, decyzja z ograniczeniami), z kluczem koniecznych przesłanek wspólnych dla strategii, losowa kolejność i ten sam dostęp do AI; niezależne uzasadnienie bez AI. Pilotaż 40 (20 na klasę) odrębny od próby głównej, z pełnym podwójnym kodowaniem. Główny estymand i rubryka pozostają bez zmian. Roboczy cel planowania: częściowa korelacja 0,20 w uproszczonym modelu niezależnych osób; przy trzech stopniach swobody współzmiennych przybliżenie Fishera daje 197 kompletnych osób, z 15 procent braków scenariusz 240 rekrutowanych (120 na klasę). Nie jest to moc modelu mieszanego. Przed zamrożeniem symulować docelowy współczynnik i pokrycie z rzeczywistym rozkładem p, Q, zagnieżdżeniem w uczniach, szkołach i zadaniach oraz brakami; szkoła jako klaster wnioskowania przy wieloszkolnym projekcie, a przy niewielu szkołach ograniczyć wniosek do badanych placówek. Najmniejsze wystarczające N w wielokrotnościach 20, bez strojenia efektu na pilotażu. Ocena treści, zgodność koderów, zgody i ochrona danych małoletnich pozostają warunkami.
