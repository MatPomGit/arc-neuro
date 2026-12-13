# T03. Wykonalność rekrutacji i plan niezależnego pilotażu

Wersja projektowa 0.1.0, 2026-12-13. Właściciel naukowy: Mateusz Pomianek. Wyłącznie deterministyczne obliczenia planistyczne, nie dane empiryczne. Nie zmieniono estymandu T01 ani modelu T02. Bez kontaktu ze szkołami, pomiarów, uzyskania zgód i zatwierdzonego N.

## Badanie główne: rozszerzenie T02 o szkoły

Punkt odniesienia: istniejący results/power_t02.csv, scenariusz reference, delta=0,25 SD, 45 niezależnych klas na etap przy pełnym naborze 24 uczniów na klasę i 15% odpływu. Utrzymano v=(1-0,10)*(1-0,50^2)=0,675, wariancję losowego efektu interwencji klasy s2=0,04, alfa=0,05, moc 80%. Nie przeliczano dziewięciu scenariuszy T02. Delta=0,25 wybrano jako projektowy najmniejszy interesujący efekt planistyczny, nie empirycznie ustalony próg.

Niech S oznacza liczbę zapraszanych szkół na etap, c liczbę klas na szkołę, q odsetek uczniów z pełną wymaganą zgodą/akceptacją, l odpływ po randomizacji, h utratę całych szkół. Liczba zapraszanych uczniów: 2*S*c*24; liczba zachowanych szkół na etap A=floor(S*(1-h)), przybliżona liczba zachowanych uczniów na ramię w klasie n=floor(floor(24*q)/2 zaokrąglone w dół)*(1-l) z końcowym zaokrągleniem w dół (dokładnie floor((floor(24*q)//2)*(1-l))). Nierówny przydział w klasach nieparzystych przybliżono mniejszym ramieniem.

Model efektu klasy: niezależny szum wewnątrzklasowy o wariancji 2*v/n oraz losowe odchylenie efektu interwencji o wariancji s2. Korelacja rho dotyczy losowych efektów interwencji klas z tej samej szkoły, nie ICC surowego wyniku ani całego oszacowania kontrastu. Wariancja średniego efektu etapu V=[2*v/n+s2*(1+(c-1)*rho)]/(A*c). Wariancja różnicy etapów 2*V; niezależne szkoły i etapy, t niecentralny z df=2*A-2 jako przybliżenie konserwatywne względem df klasowych. W obrębie szkoły wspólne intercepty nie wpływają na zrównoważone kontrasty ramion. Założono niezależność reszt kontrastów klas poza wspólnym efektem interwencji. Nie zakłada się żadnej obserwowanej wartości rho.

| Scenariusz | c | q | l | rho | h |
| --- | ---: | ---: | ---: | ---: | ---: |
| Korzystny | 2 | 0,90 | 0,10 | 0,00 | 0,00 |
| Referencyjny | 3 | 0,75 | 0,15 | 0,20 | 0,05 |
| Niekorzystny | 4 | 0,60 | 0,25 | 0,50 | 0,10 |

| Scenariusz | Szkoły łącznie | Klasy zapraszane | Uczniowie zapraszani | Moc |
| --- | ---: | ---: | ---: | ---: |
| Korzystny | 50 | 100 | 2400 | 0,802318 |
| Referencyjny | 48 | 144 | 3456 | 0,803036 |
| Niekorzystny | 56 | 224 | 5376 | 0,812631 |

Referencyjnie 24 szkoły na etap, 18 zgadzających się na klasę, nominalnie 2592 randomizowanych przed utratą szkół, 22 zachowane szkoły na etap, po 7 zachowanych osób na ramię w klasie w przybliżeniu (1848 łącznie). Wyniki są progami modelowymi, nie prognozami prawdopodobieństwa realizacji naboru. Zaokrąglenia nie gwarantują uzyskania liczebności; brak niezależnej utraty klas w modelu, nierówne szkoły, zależność odmów, nierównomierny odpływ, kontaminacja i heterogeniczność ponad założenia wymagają ponownego planowania przed zatwierdzeniem. Więcej klas/szkołę może obniżyć liczbę szkół kosztem większej liczby zaproszeń; nie porównywać scenariuszy jako izolowanego efektu jednego parametru.

## Niezależny pilotaż psychometryczny

Odrębne szkoły i uczniowie od próby głównej; żadnego współdzielenia odpowiedzi ani ocen. Oba etapy, losowa sekwencja AB/BA w klasie, obie formy bez AI, drugi pomiar w odstępie 14±2 dni, bez interwencji T1 i bez informacji o poprawności. Model różnicy A–B uwzględnia okres, kolejność i zależności szkolne/klasowe; testy TOST osobno na etap, margines ±0,20 wspólnego SD, 90% CI całkowicie wewnątrz marginesu, oba etapy muszą przejść. Wspólny referencyjny SD z T0; obliczenia przyjmują znaną jednostkę SD, równe wariancje, zrównoważone sekwencje i rzeczywistą różnicę form równą zero. Oczekiwanie zera jest korzystnym założeniem, nie wynikiem pilotażu. Potwierdzenie równoważności przy niezerowej różnicy wymaga większej próby.

Dla korelacji wyników par r_p, wariancja różnicy wynosi 2*(1-r_p). Liczba pełnych par w klasie m=floor(floor(24*q)*(1-l)). Przy c klasach/szkołę przyjmujemy konserwatywnie jeden wspólny ICC różnic par gamma dla wszystkich uczniów tej samej szkoły, brak korelacji między szkołami. DE=1+(c*m-1)*gamma, N=S*c*m na etap, SE=sqrt(2*(1-r_p)*DE/N). Przybliżenie normalne prawdopodobieństwa przejścia TOST na etap przy zerowej różnicy p=max(0,2*Phi(0,20/SE-z_0,95)-1). Dla niezależnych etapów moc łączna p^2; cel >=0,80. Normalne przybliżenie ignoruje estymację wariancji/SD i skończone df, nie jest gwarancją mocy. Przed zamrożeniem użyć realistycznych parametrów z niezależnych danych planistycznych i skorygować na df, okres/sekwencję, nierówne rozmiary oraz utratę szkół. Nie zmieniać marginesu TOST dla uzyskania GO.

Dodatkowe ostrożnościowe minima projektowe (nie wyniki analizy mocy CFA): 12 szkół na etap, 320 pełnych par na etap i co najmniej 160 w każdej sekwencji przy faktycznie osiągniętym balansie. Wymogi modelu ordinalnego zależą od rozkładów kategorii, ładunków i identyfikacji, których jeszcze nie znamy. Przed pilotażem ocenić identyfikowalność zaplanowanego modelu z planowanymi brakami strukturalnymi; w pilotażu sprawdzić zbieżność, kategorie i precyzję. Nie przedstawiać 320 jako gwarancji mocy niezmienniczości ani łącznej mocy wszystkich bramek. Jeżeli formy nie mają identyfikowalnego wspólnego modelu, nie porównywać średnich między etapami.

Wspólne założenia pilotażu: 2 klasy/szkołę, 24 zaproszonych/klasę, q=0,75, l=0,15, bez utraty całych szkół. Daje to 15 pełnych par/klasę w przybliżeniu.

| Scenariusz | r_p | gamma | Szkoły łącznie | Pełne pary łącznie | Zaproszeni | Łączna moc TOST |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Korzystny | 0,70 | 0,01 | 24 | 720 | 1152 | 0,984818 |
| Referencyjny | 0,50 | 0,03 | 34 | 1020 | 1632 | 0,814849 |
| Niekorzystny | 0,30 | 0,05 | 62 | 1860 | 2976 | 0,811311 |

Projekt referencyjny: 17 szkół na etap, 510 pełnych par na etap, około 255 na sekwencję przy zachowaniu balansu. To niezależny pilotaż bez T1; bezpieczeństwo i wierność konkretnego środowiska AI wymagają odrębnej autoryzowanej kwalifikacji. Jeśli nie da się osiągnąć wymaganej precyzji, DEFER dla porównania, a nie deklaracja równoważności z nieistotnego testu.

## Mierzalne bramki

| Bramka | GO do właściwego kolejnego kroku | DEFER |
| --- | --- | --- |
| Wykonalność próby głównej | Potwierdzony przez uprawnionego koordynatora zasób szkół i klas na oba etapy, uzasadnione q/l/h/rho i ponowne oszacowanie mocy >=0,80 dla uzgodnionego efektu; budżet zero-spend i zasoby potwierdzone | Brak danych o zasobach, moc <0,80 lub niezatwierdzony efekt |
| Pilotaż | Niezależna autoryzacja, potwierdzony plan zasobów, oszacowana moc łączna TOST >=0,80, minima par i sekwencji, identyfikowalny plan ordinalny | Brak któregokolwiek warunku |
| Pomiar | Oba 90% CI A–B wewnątrz ±0,20 SD; omega >=0,70 i podłoga/sufit <=15% zgodnie z T02; ważona kappa >=0,70; wiarygodna niezmienniczość ładunków/progów i brak materialnego DIF, ocena niepewności i treści przez ekspertów | Nieprzekonująca porównywalność, nieidentyfikowalność, brak zbieżności lub danych |
| Etyka i środowisko | Właściwe zgody i akceptacje, zatwierdzone środowisko, bezpieczne wszystkie 8 wejść T1 i procedury awaryjne według T1_fidelity.md, kontrolowane wersje form, zamrożony protokół | Brak dowodu którejkolwiek bramki |
| Badanie główne | Wszystkie powyższe właściwe warunki spełnione oraz odrębna autoryzacja właściciela | Obecnie DEFER |

Progi psychometryczne mają charakter projektowy i wymagają interpretacji z niepewnością, nie automatycznego akceptowania modelu na podstawie pojedynczego wskaźnika. Wykonalność organizacyjna, etyczna i empiryczna: NOT_VERIFIED. Nie kontaktowano się ze szkołami. Nie rozpoczęto pilotażu, nie uzyskano zgód. T03 pozostaje PARTIAL; T04 wymaga ukończonego T03 i rzeczywistych danych.

## Dowód obliczeń

Checkpoint T03-FEAS-0001, 3 scenariusze główne i 3 pilotażowe, bez RNG (seed nie dotyczy), Python 3.13.5, SciPy 1.17.0. Kod analysis/feasibility_t03.py, wyniki results/feasibility_t03.txt. Uruchomienie z katalogu manuskryptu: python analysis/feasibility_t03.py. Lokalne asercje PASS: zgodność pojedynczego punktu referencyjnego T02 (test regresji), kierunek wpływu korelacji, zgód, odpływu i utraty szkół, minimalność liczby szkół we wszystkich scenariuszach, kierunek ICC pilotażu i minima liczebności. Dwa przebiegi identyczne bajtowo (cmp PASS). SHA256 kodu 1a3ce0b3dfbae1b12de067e1a4448929a0b809d67a2aab951c725562da9118cc, wyniku ee83121147fc0165513b8c14702371388a73fcdf0f6a51b21b3a50f29bfb8339. Oczekiwane blob SHA kodu d7e400531b731d8696f8a5858329ea89f37179e0 i wyniku 832f004c065bf03a6bb393ceb4d4f47970ecf995. Brak testów całego repozytorium i walidacji empirycznej.

Aktualizacja T03-ID-0001: [lokalny audyt identyfikacji](identification_t03.md) wskazuje pełny rząd dla jawnych ograniczeń modelu pilotażu. Warunek identyfikowalności pozostaje warunkowy do czasu kwalifikacji kotwic i docelowego estymatora; bez zmiany liczebności i bramek.

## Decyzja 13.12.2026: liczebności warunkowe
Referencyjne 2592 randomizowanych głównych (48 × 3 × 18) oraz 1224 pilotażowych (34 × 2 × 18 przed odpływem) zaokrąglono w górę do wielokrotności 20: 2600 i 1240 (łącznie 3840). Odpowiednio 1300 i 620 na etap, bez wymogu identycznego rozmiaru każdej klasy. Potrzebna jest dodatkowa pojemność względem modelowej wartości oczekiwanej i zachowanie co najmniej referencyjnej liczby niezależnych szkół oraz struktury klas; 1020 pełnych par pilotażu jest oczekiwaniem referencyjnym, nie liczbą randomizowanych. Weryfikacja mocy po poznaniu q/l/h/rho oraz zasobów, bez podglądania efektów. Zachować osobną próbę psychometryczną i margines TOST; tańsza walidacja na danych głównych groziłaby doborem skali do efektu, a próba dorosłych P02 nie identyfikuje interakcji etapów szkolnych. Preferować zgodne, legalne istniejące dane tylko jeśli faktycznie realizują te same kryteria, obecnie nie potwierdzono takich danych. DEFER realizacji do potwierdzenia zasobów i zgód. Bez nowych obliczeń mocy.
