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

## Wyniki analizy wrażliwości E1.20

Raport autora z 19.12.2026: 9 scenariuszy, po 10000 replikacji pod H0 i H1. 4/9 spełnia oba kryteria na podstawie częstości i przedziałów Cloppera–Pearsona; brak pełnego JSON oznacza, że liczba nieudanych dopasowań i flagi kwalifikacji pozostają niepotwierdzone.

| Scenariusz | Błąd I rodzaju | Moc | Kryteria na podstawie CI |
| --- | ---: | ---: | --- |
| reference | 0.0519 | 0.9037 | PASS |
| effect_030 | 0.0527 | 0.6860 | Niespełnione |
| effect_020 | 0.0524 | 0.3775 | Niespełnione |
| person_sd_110 | 0.0540 | 0.8711 | PASS |
| item_sd_080 | 0.0571 | 0.8783 | Niespełnione |
| trials_12 | 0.0583 | 0.7084 | Niespełnione |
| trials_40 | 0.0550 | 0.9966 | PASS |
| loss_015 | 0.0504 | 0.8533 | PASS |
| joint_adverse | 0.0554 | 0.3639 | Niespełnione |

Nie zmieniono roboczego N. Dalsza analiza obejmie 20 i 40 prób, efekty 0,3 i 0,2 oraz ponowną kalibrację na siatce N co 20. Należy odrębnie sprawdzić obciążenie i zmęczenie uczestników. Raport: [wyniki E1.20](../../scripts/neurorehab/sensitivity_e119_console.json).

## T02: operacjonalizacja robocza (do decyzji właściciela)

### Retencja i punktacja

Kandydat: pomiar po 7 dniach od ostatniej ekspozycji treningowej danego zestawu (okno 6–8 dni), bez wskazówek i informacji zwrotnej; rzeczywisty odstęp zapisać. Okno odpowiedzi roboczo 20 s od prezentacji bodźca. Poprawna nazwa docelowa lub uprzednio dopuszczony synonim, także samokorekta w oknie bez pomocy, otrzymuje 1; błędna nazwa lub brak odpowiedzi przy prawidłowo przeprowadzonej próbie otrzymuje 0. Nieobserwowalna próba otrzymuje NA, nie 0. Rejestrować odpowiedź dosłowną, czas, samokorektę, przyczynę NA i identyfikatory osoby, bodźca, warunku i okresu. Słownik akceptowanych nazw i zasady oceny zaburzeń artykulacji przygotować z logopedą przed pomiarami; ocena zaślepiona względem warunku, rozbieżności rozstrzygane według uprzednio uzgodnionych reguł. Transfer na nietrenowanych bodźcach osobno.

### Kwalifikacja

Kandydaci: osoby pełnoletnie z klinicznie potwierdzoną afazją anomiczną, zdolne do rozpoznania bodźców i wykonania zadania z odpowiednimi dostosowaniami oraz z ważną zgodą według zatwierdzonej procedury. Wyłączenie przed przydziałem: brak kwalifikacji klinicznej, niemożność bezpiecznego wykonania zadania mimo dostosowań lub brak wymaganej zgody. Etiologia, czas od zachorowania, nasilenie i współwystępujące zaburzenia mowy wymagają decyzji klinicznej; nie wykluczać automatycznie na podstawie niepełnosprawności. Po przydziale nie usuwać uczestnika z powodu słabego wyniku lub nieukończenia treningu; dokumentować odstępstwa, przerwanie i wycofanie zgodnie ze zgodą.

### Braki i zgodność z SAP

Rozróżnić brak odpowiedzi w ważnej próbie (0), awarię, brak sesji, przerwanie z powodu zmęczenia i wycofanie (NA). Raportować liczbę i przyczyny braków według warunku, okresu i osoby. Główny logistyczny GLMM na obserwowalnych próbach, z efektami losowymi osoby i bodźca oraz stałymi warunku, okresu i trudności; założenie MAR warunkowo względem modelu, nie gwarancja. Analiza wrażliwości: scenariusze skrajnych przypisań braków według warunku oraz analiza odstępstw od okna retencji; nie zastępować głównej analizy. Braki całych sesji ograniczają identyfikację efektu; raportować uczestników bez obserwacji w obu warunkach. Nie traktować 15% MCAR z symulacji jako dowodu odporności na MNAR. N=60 pozostaje kandydatem; brak nowej kalibracji. Wszystkie wartości czasowe i reguły są propozycjami, nie zatwierdzonym protokołem. IDEA_HOLD; brak zgody na rekrutację i pomiary.

### T02: deterministyczna polityka wskazówek (projekt roboczy)

Dla każdego bodźca i uczestnika przechowywać osobno liczbę poprawnych odpowiedzi po pierwszej wskazówce semantycznej (S) i fonologicznej (F) oraz liczbę ważnych ekspozycji pierwszej wskazówki każdego rodzaju. Na początku próby samodzielne nazywanie. Po niepowodzeniu wybrać jako pierwszą wskazówkę rodzaj o większej wartości (s+1)/(n+2), gdzie s oznacza sukcesy, n ekspozycje; remis rozstrzygać na rzecz S. Po niepowodzeniu zastosować drugi rodzaj, następnie wspólny model poprawnej nazwy. Aktualizować wyłącznie statystykę pierwszej wskazówki po ważnej odpowiedzi, po zakończeniu próby; nie aktualizować przy awarii lub przerwaniu. Nie korzystać z danych retencji, innych uczestników ani zestawu kontrolnego. Jest to prosta heurystyka, nie estymator przyczynowej skuteczności wskazówek; nierównomierna eksploracja i zależność od historii stanowią ograniczenia. Kontrola: zawsze S, następnie F, następnie model nazwy, przy identycznych regułach przejścia i zakończenia.

Kontrbalansowanie: dwa rozłączne zestawy A/B dobrane według trudności bazowej, częstości i rozpoznawalności. Cztery kombinacje przydziału zestawu do warunku i kolejności warunków: A-adaptacyjny pierwszy, A-adaptacyjny drugi, B-adaptacyjny pierwszy, B-adaptacyjny drugi. Przydział losowy w blokach czterech, przed treningiem, z zapisem ziarna i przydziału; oceniający retencję nie zna warunku. Unikać dodatkowego treningu zestawu podczas jego okna retencji; dokumentować odstępstwa i potencjalny transfer między warunkami.

Ekspozycja: identyczna liczba planowanych prezentacji każdego zestawu, identyczne maksymalne okna odpowiedzi i wskazówek oraz stały czas slotu próby; po sukcesie neutralny ekran do końca slotu, bez dodatkowych wskazówek. Przerwy według wspólnej reguły bezpieczeństwa, bez wymuszania ukończenia. Rejestrować planowany i rzeczywisty czas, liczbę prezentacji, wskazówek według rodzaju i kolejności, odpowiedzi, przerwy i odstępstwa. Równość planowanej dawki nie oznacza równości liczby faktycznie udzielonych wskazówek: jest ona potencjalnym mediatorem, nie zmienną kontrolną głównego GLMM. Raportować różnice ekspozycji opisowo; nie usuwać uczestników z powodu różnic dawki. Konkretne długości slotów treningowych, liczba powtórzeń i treści wskazówek wymagają odbioru logopedycznego i decyzji właściciela.

Zgodność dokumentacji: study.yaml zachowuje hipotezę proposed, sample_size null i protocol_frozen false; ROADMAP.md T02 PARTIAL. Szczegóły robocze pozostają w study.md jako kanonicznym opisie. IDEA_HOLD; brak implementacji, nowych symulacji i zgód na pomiary.

### T02: końcowy audyt projektu roboczego

| Ryzyko | Rozstrzygnięcie audytu |
| --- | --- |
| Eksploracja | Reguła zachłanna z remisem S może nigdy nie wybrać F jako pierwszej po sukcesach S. Rekomendacja do decyzji: pierwsze dwie ważne okazje do pierwszej wskazówki dla osoby i bodźca przydzielić kolejno S/F (kolejność zrównoważona między bodźcami), następnie stosować q. Przy mniej niż dwóch okazjach adaptacja pozostaje ograniczona. Raportować udział obu typów i liczbę bodźców bez eksploracji. |
| Kolejność i transfer | Cztery sekwencje równoważą przydział, ale nie eliminują trwałego uczenia. Rekomendacja: retencja pierwszego zestawu przed treningiem drugiego, wspólny harmonogram obu sekwencji; raportować kontrast pierwszego okresu i interakcję warunek–okres jako eksploracyjne kontrole, nie dowód braku carryover. |
| Obciążenie i dawka | Rekomendacja robocza: 20 bodźców na warunek, 2 prezentacje treningowe każdego, bloki po 10 prób; slot 60 s (20 s samodzielnie, po 15 s na każdą wskazówkę, 10 s model/neutralny ekran), przerwa co blok i na żądanie. Maksymalnie 40 min slotów na warunek, bez przerw i pomiarów; rozdzielenie sesji wymaga uzgodnienia. Nie wymuszać ukończenia. To kandydat do oceny logopedycznej, nie dowód tolerancji. |
| SAP | 20 prób retencji na warunek to nie 40 ekspozycji treningowych; mapowanie do generatora wymaga sprawdzenia przed zamrożeniem. N=60 pozostaje kandydatem; moc 0.686 przy efekcie 0.3 i 0.3775 przy 0.2 oraz 0.3639 w scenariuszu niekorzystnym wykluczają deklarację odporności projektu. Zachować GLMM osoba/bodziec, warunek/okres/trudność; nie korygować głównego efektu o mediatory dawki. Zdefiniować populację analizy, kontrast, próg i postępowanie przy niedopasowaniu przed zamrożeniem. |

Minimalne decyzje właściciela (wszystkie oczekujące):
- D1: zaakceptować wymuszoną początkową eksplorację S/F albo pozostawić heurystykę zachłanną z jej ograniczeniem.
- D2: zaakceptować harmonogram okresów, okno retencji 6–8 dni i 20 s odpowiedzi oraz kontrolę transferu.
- D3: zaakceptować kandydacką dawkę, limity obciążenia i zasady przerwania po konsultacji logopedycznej; zatwierdzić populację i punktację.
- D4: zaakceptować docelowy efekt, liczebność i SAP po sprawdzeniu zgodności generatora z projektem oraz ograniczeń mocy; bez nowej kalibracji w tym audycie.

T02 pozostaje PARTIAL. Rekomendacje nie zastępują wcześniejszej specyfikacji do czasu decyzji. IDEA_HOLD; brak zgody na zamrożenie, implementację T03, rekrutację lub pomiary.


### T02: kontrola mapowania generatora na projekt (D4, nadal otwarte)

Inspekcja [glmm_e118.py](../../scripts/neurorehab/glmm_e118.py) w rewizji `792414a53c1890549d39306cc36a8d7ebca42387`: `np.indices((n,20))` wytwarza 20 odpowiedzi retencji łącznie na osobę, z 10 pozycjami w każdym okresie (`item>=10`), a `arm=(person+period)%2` przypisuje warunki według parzystości osoby i okresu. Przy N=60 jest to 1200 obserwacji, po 600 w każdym warunku, a każda pozycja występuje w jednym okresie i w obu warunkach między osobami. Kandydat 20 pozycji na warunek oznaczałby 40 ocen retencji/osobę (2400 dla N=60 przed brakami), niezależnie od 80 planowanych ekspozycji treningowych/osobę. Wzrost liczby ocen nie zastępuje walidacji odpowiedniego modelu, parametrów i rozkładu braków. Generator nie implementuje pełnych decyzji D1–D3, indywidualnej polityki wskazówek, dawki ani pomiaru po opóźnieniu. Dotychczasowy próg E1.18 i wyniki E1.19 odnoszą się do konkretnej konfiguracji symulatora; nie stanowią kwalifikacji proponowanych 40 ocen retencji. Przed decyzją D4 należy rozdzielić liczbę ocen retencji, liczbę odrębnych bodźców i ekspozycje treningowe, zweryfikować skrzyżowanie bodźca z okresem zgodnie z rzeczywistym przydziałem zestawów, a dopiero po uzgodnieniu projektu skalibrować test. Jest to wyłącznie statyczna kontrola kodu i arytmetyki; nie podjęto decyzji D1–D4 ani nowej symulacji.


### E1.22: częściowa ocena projektu na podstawie symulacji E1.21

Źródło: [raport autora z 23.12.2026](../../scripts/neurorehab/optimize_e121_partial_20261223.json). Wykonano przesiew 14 konfiguracji i pełną walidację trzech finalistów MSC-APH-P02; każdy finalista obejmuje 10000 replikacji w każdym z dziewięciu strumieni. Przeliczono przedziały ufności i sprawdzono kwalifikację według uprzednio ustalonych kryteriów. Późniejszy audyt E1.22.1 odtworzył wynik z bazy checkpointów.

| N analizowalne | Próby łącznie/osobę | Moc przy β=0,20 (15% MCAR) | Moc przy β=0,30 (15% MCAR) | Moc przy β=0,40 (15% MCAR) | Kwalifikujące efekty |
|---:|---:|---:|---:|---:|---|
| 40 | 40 | 0,3817 | 0,7085 | 0,9191 | 0,40 |
| 80 | 20 | 0,3941 | 0,7252 | 0,9265 | 0,40 |
| 120 | 40 | 0,8446 | 0,9941 | 0,9999 | żaden |

Dla β=0,40 obie pierwsze konfiguracje spełniają kryteria w scenariuszu bez braków i przy 15% MCAR. Dolne granice 95% CI mocy w scenariuszu z brakami wynoszą odpowiednio 0,9136 i 0,9212. Pierwsza konfiguracja minimalizuje liczbę osób, druga liczbę prób na osobę i planowaną liczbę prób głównych po uwzględnieniu rekrutacji. Rekrutacja wynosi odpowiednio 60 i 100 osób plus oddzielny pilotaż 20; planowanych prób głównych jest odpowiednio 2400 i 2000. Dla N=120 i 40 prób, mimo mocy 0,8446 przy β=0,20 z brakami, odnotowano pięć błędów kalibracji, cztery w dwóch niezależnych strumieniach zerowych i dwanaście w sześciu strumieniach alternatywnych. Kryterium zerowej liczby błędów pozostaje niespełnione. Nie ma kwalifikującego finalisty dla β=0,20 ani β=0,30.

Interpretacja SAP/D4: wyniki dotyczą kontrastu warunkowego na skali logitowej w uproszczonym generatorze, nie marginalnego efektu klinicznego. Liczba prób dotyczy ocen łącznie w dwóch okresach, nie ekspozycji treningowych. Przed decyzją D4 należy ustalić minimalny istotny efekt i zgodność modelu z projektem retencji, ocenić zmęczenie oraz przyczyny niedopasowań. Brakuje pełnych wyników AGN, AD i STROKE, więc nie wyznaczono alokacji portfela N=600. Dotychczasowy kandydat N=60, T02 PARTIAL i IDEA_HOLD pozostają bez zmian. Nie zatwierdzono rekrutacji ani pomiarów.


### E1.22.1: audyt checkpointu i diagnostyka dopasowań

[Dowód numeryczny i identyfikatory replikacji](../../scripts/neurorehab/audit_e122.json), [skrypt audytu](../../scripts/neurorehab/audit_e122.py). Baza z 23.12.2026, SHA-256 `b1ac622abbdf9aed2a6589fa22f9217cbf6088e1c9a03d1174dfe9cb4cd09c3b`, ma 292176 rekordów, jeden klucz konfiguracji i wynik kontroli SQLite `ok`. Odtworzono wszystkie 25 ukończonych konfiguracji z raportu, w tym 17 dla APH oraz osiem przesiewowych AGN. Dodatkowe 176 rekordów to rozpoczęta kalibracja AGN (N=120, T=20); nie włączono jej do oceny mocy. Spośród 33 zapisanych błędów wszystkie mają tę samą ogólną etykietę; 21 dotyczy pełnej walidacji APH N=120, T=40, 12 przesiewu przy większych konfiguracjach. Nie udało się rozróżnić historycznej przyczyny każdego błędu z samego komunikatu.

W statsmodels 0.14.5 domyślny start VB losuje logarytmy odchyleń standardowych przy użyciu globalnego RNG. Oryginalny seed danych nie kontroluje tej inicjalizacji. W niezależnej diagnostyce 33 problematycznych indeksów na Linux/Python 3.12.16 przy NumPy 2.2.6, SciPy 1.15.3 i statsmodels 0.14.5 zastosowano stały start (średnia 0, SD exp(-0,5)) i po 500 iteracji jako limit. BFGS i L-BFGS-B uzyskały po 33 poprawne statusy i skończone estymaty. Maksymalne normy maksimum gradientu wyniosły 8,8521e-6 i 0,3651; maksymalna różnica oszacowania efektu między metodami wyniosła 0,000161. Diagnostyka wybranych błędów nie jest niezależną oceną mocy i nie naprawia historycznej kwalifikacji.

Wprowadzono opcjonalną inicjalizację deterministyczną BFGS w symulatorze (osobny klucz, nowy seed, brak mieszania z legacy). Dwa niezależne przebiegi próbne przy różnej liczbie procesów dały identyczne raporty, po 28 estymacji, bez błędów. Właściwa pełna kalibracja tej metody wymaga 10000 replikacji w każdym strumieniu, w tym niezależnych zerowych i alternatywnych. Pozostawiono kryteria E1.21 i wcześniejszy kandydat N=60; nie zatwierdzono D4, liczebności ani statusu T02. Do artykułu włączono analizę liczebności i diagnostykę w wersji 0.4.0.
