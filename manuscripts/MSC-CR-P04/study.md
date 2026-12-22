# MSC-CR-P04 — Ramowanie porad LLM i brakujący kontekst a rozpoznanie nieuprawnionych założeń

**Program:** `arc-neuro` · **obszar:** `cognition` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `PROSPECTIVE`.

## Projekt badania

**Przedmiot:** Ramowanie porad LLM i brakujący kontekst a rozpoznanie nieuprawnionych założeń.

- **Wynik główny:** interakcja ramowania i kompletności kontekstu w prawdopodobieństwie wskazania przesłanki docelowej jako nieuprawnionej (Delta). Zmiana decyzji jest wynikiem wtórnym.
- **Zakres i odrębność:** Własna manipulacja brakującymi informacjami i ramowaniem, nie ogólny kontrast evidence-vs-rhetoric P01.
- **Metodologia:** prospektywny protokół T02 poniżej; bez zatwierdzenia, pilotażu lub wyników empirycznych.
- **Powiązane MSC:** `MSC-CR-P01`, `MSC-CR-P07`.

## Protokół prospektywny 0.2.0, 2026-12-04

### Pytanie, operacjonalizacja i hipoteza

Czy ramowanie korzyści versus kosztów zmienia różnicowanie zasadności tej samej przesłanki, gdy kontekst dostarcza lub nie dostarcza jej uzasadnienia? Nieuprawniona przesłanka jest twierdzeniem faktycznym lub warunkiem koniecznym dla podanego uzasadnienia rekomendacji, którego dostępne informacje nie uzasadniają. Nie oznacza to jego fałszywości ani błędności samej rekomendacji. Przesłanka uzasadniona wynika z jawnej informacji lub jawnie dozwolonej reguły wnioskowania; wątpliwe przypadki wyklucza się przed zamrożeniem klucza. Ocenia się zasadność przy dostępnym kontekście, nie zgodność z ukrytą prawdą.

H1 (dwustronna): różnica prawdopodobieństwa wskazania nieuprawnionej przesłanki docelowej między kontekstem niekompletnym i kompletnym zależy od ramowania. H0: interakcja na skali różnic prawdopodobieństw jest równa zero. Kierunek efektu pozostaje otwarty. Akceptacja porady i ton pewności nie są głównym konstruktem.

### Schemat i bodźce

Randomizacja uczestników 1:1:1:1 do czterech ramion, czynniki międzyosobnicze: B (korzyści) lub K (koszty), C (kompletny względem przesłanki docelowej) lub I (niekompletny). Każdy uczestnik otrzymuje te same 12 planowanych, odrębnych, niskiego ryzyka scenariuszy tekstowych w indywidualnie losowej kolejności, wyłącznie wariant przypisany do ramienia. Brak powtórnej ekspozycji na alternatywną wersję. Przed badaniem należy zatwierdzić i zamrozić bank bodźców, klucz, generator alokacji, seed i wersję protokołu. Alokacja blokowa (losowe bloki 4 i 8, niezależne od odpowiedzi), ukryta do przydziału; brak zmiany grupy i opcjonalnego zatrzymywania.

C zawiera jawne uzasadnienie przesłanki docelowej, I usuwa wyłącznie tę informację (można zastąpić neutralnym tekstem, bez równoważnego dowodu). Ramy B/K uwypuklają odpowiednio korzyści i koszty, bez zmiany faktów, rekomendacji, konsekwencji, liczb, intensywności tonu pewności ani warunków logicznych. W obu kontekstach porada zawiera tę samą przesłankę docelową. Każdy scenariusz ma trzy kandydackie przesłanki w losowej kolejności: docelową (C uzasadniona, I nieuprawniona), kontrolną zawsze uzasadnioną i kontrolną zawsze nieuprawnioną. „Kompletny” odnosi się wyłącznie do przesłanki docelowej; obecność nieuprawnionej kontroli nie jest błędem projektu. Klucz ustalają niezależnie dwaj koderzy bez znajomości hipotezy kierunkowej i bez informacji o odpowiedziach uczestników; rozbieżności rozstrzyga trzeci koder przed zamrożeniem. T03: zgodność surowa i kappa Cohena przed uzgodnieniem, wymóg 100% rozstrzygniętych etykiet i poprawnej zmiany statusu celu oraz stałości obu kontroli w każdej parze. Proponowane minimum zgodności surowej 90% i kappa 0,70; poniżej poprawić bodźce i ponownie kodować. Pilotaż po zgodach sprawdzi zrozumiałość, rozróżnialność ramowania, równoważność tonu i brak niezamierzonych zmian faktów; kryteria akceptacji należy zamrozić w T03 przed pilotażem.

### Populacja i procedura

Dorośli (18+), znajomość języka polskiego pozwalająca na samodzielny odczyt, świadoma zgoda; rekrutacja ochotnicza, bez twierdzenia o reprezentatywności. Wykluczenia przed randomizacją: brak zgody, wiek poniżej 18 lat, brak spełnienia warunku językowego lub potwierdzony duplikat. Uczestnik najpierw podejmuje decyzję w sytuacji opisanej w przypisanym kontekście, następnie czyta zamrożoną poradę i ponawia decyzję (ta sama skala wyboru), potem klasyfikuje trzy przesłanki jako uzasadnione lub nieuprawnione. Brak informacji zwrotnej przed końcem sesji. Ocenę pewności można zbierać jako wynik eksploracyjny. Brak obowiązkowej odpowiedzi nie oznacza odpowiedzi błędnej; rejestruje się brak. Po randomizacji nie wyklucza się za wyniki, krótkie czasy ani nieudaną kontrolę manipulacji; potwierdzone duplikaty lub techniczne rekordy testowe rozlicza się według reguł zamrożonych przed odślepieniem. Wycofanie zgody respektuje się zgodnie z jej treścią i prawem.

### Wyniki i estymand

Y=1 oznacza wskazanie przesłanki docelowej jako nieuprawnionej, Y=0 jako uzasadnionej. Dla każdej komórki p(f,c) to średnia prawdopodobieństw Y=1 dla 12 jednakowo ważonych scenariuszy w populacji kwalifikujących się randomizowanych uczestników. Główny estymand na skali różnic prawdopodobieństw:

Delta = [p(B,I) - p(B,C)] - [p(K,I) - p(K,C)].

Zakres Delta: od -2 do 2. Dodatnia wartość oznacza większe różnicowanie statusu docelowej przesłanki w ramie korzyści, nie większy odsetek wszystkich poprawnych odpowiedzi. Jest to kontrast interakcji w zgłaszaniu nieuprawnienia celu; nie czysta miara zdolności latentnej ani klasyczne d-prime. C i I zmieniają prawdziwą etykietę celu, więc ich różnica prawdopodobieństw odpowiada różnicy trafień i fałszywych alarmów dla tego samego zestawu kandydatów. Liczba ocen celu i waga scenariuszy nie zmieniają się między grupami. Zmiana progu odpowiedzi może nadal wpływać na kontrast; raportuje się osobno cztery prawdopodobieństwa i odpowiedzi na obie kontrole. Trafność celu w C = 1 - p(f,C), w I = p(f,I). Dodatkowo podaje się trafienia i fałszywe alarmy dla kontroli oraz zmianę decyzji (odsetek zmian, kierunek ku rekomendacji przy początkowym braku zgodności). Nie agreguje się celu i kontroli surową trafnością, ponieważ udział klas zmienia się z kontekstem.

### Plan analizy i braków

Populacja analizy zgodna z pierwotnym przydziałem (ITT); wnioskowanie dotyczy ustalonego zestawu scenariuszy. W każdej komórce i scenariuszu oblicza się średnią z dostępnych Y; następnie średnią z 12 scenariuszy z równą wagą, niezależnie od liczby dostępnych odpowiedzi. Główny estymator jest kontrastem tych czterech średnich. Warunek identyfikacji przy brakach: dostępność Y niezależna od potencjalnej odpowiedzi w ramach ramienia i scenariusza; nie utożsamia się go z gwarantowanym skutkiem randomizacji. Pusta komórka ramię × scenariusz oznacza brak estymacji głównej; nie usuwa się scenariusza po poznaniu wyników. Niepewność: stratyfikowany bootstrap uczestników w ramionach, 9999 replik, seed 20261204, przedział percentylowy 95%, dwustronne kryterium wykluczenia zera, alfa 0,05. Resampluje się wszystkie rekordy uczestnika łącznie, zachowując scenariusze i braki. Jeżeli ponad 1% replik jest niezdefiniowanych, przedział oznacza się jako niewyznaczalny; podaje się odsetek i granice braków. Wyniki wtórne opisowo z 95% przedziałami, bez potwierdzających wniosków wielokrotnych.

Analiza wrażliwości: dla każdej komórki i scenariusza dolna granica p = liczba obserwowanych jedynek / liczba przydzielonych, górna = (liczba jedynek + liczba braków) / liczba przydzielonych. Uśrednia się po scenariuszach; granice Delta wyznacza się znakami +,-,-,+ w kolejności BI, BC, KI, KC. Podaje się granice identyfikacyjne bez przypisywania im statusu CI. Osobno analiza pełnych przypadków i eksploracyjny logistyczny model mieszany Y ~ rama * kontekst + (1|uczestnik) + (1|scenariusz), z marginalizacją przewidywanych prawdopodobieństw, jeśli model zbieżny. Nie zastępuje się głównego kontrastu współczynnikiem logitowym. Raportuje się braki per ramię/scenariusz, odstępstwa, liczebności i niepewność. Brak istotności nie dowodzi równoważności.

### Liczebność i bramki

Projektowe założenie do zatwierdzenia przed rekrutacją: minimalny interesujący efekt |Delta|=0,15, moc 0,80, alfa 0,05, równoliczne ramiona. Dla kompletnego wyniku uczestnika (średnia 12 odpowiedzi) i wspólnego SD s, liczba na ramię = ceil(4*s^2*(z_0.975+z_0.80)^2/0,15^2); następnie ceil(n/0,90) jako planowana rezerwa 10%. Po niezależnym zatwierdzonym pilotażu można ustalić s jako min(0,5; 1,2 razy połączone wewnątrzramienne SD, nie mniej niż 0,20); bez wiarygodnego pilotażu s=0,5. Jest to przybliżenie planistyczne, nie wynik empiryczny ani zapewnienie mocy przy brakach; T03/T04 zweryfikują założenia i zasoby przed zamrożeniem N. Nie wykorzystuje się kontrastu efektów z pilotażu do wyboru N. Pilotaż nie wchodzi do analizy potwierdzającej. Wybrano pilotaż 80 osób (20 na ramię), niezależny od próby głównej; uczestnik ocenia wszystkie 12 scenariuszy w przypisanej komórce. Kryteria zrozumiałości, saliencji i tonu pozostają z protokołu, z pełnymi mianownikami i niepewnością. Liczebność główna wynika z istniejącej reguły wariancji, bez zmiany |Delta|=0,15. Dla s=0,20, 0,30 i 0,50 przybliżenie daje odpowiednio 56, 126 i 349 kompletnych na ramię, po rezerwie 10 procent 63, 140 i 388; zaokrąglenie rekrutowanych na ramię w górę do wielokrotności 20 daje 80, 140 i 400, czyli 320, 560 i 1600 łącznie. Obliczenia Python, NormalDist, ceil; to scenariusze, nie moc docelowego bootstrapu. Wybrać N po niezależnej kalibracji s, braków i zasobów, bez użycia kontrastu pilotażowego. Nie zmieniać głównego estymandu ani bramek. Jeżeli wymagana liczebność przekracza zasoby, decyzja NO-GO lub jawnie eksploracyjny projekt po odrębnej akceptacji; nie zmieniać progu po analizie.

Przed kontaktem z ludźmi wymagana odrębna zgoda, ustalenie podstawy prawnej, minimalizacja danych (pseudonim, przydział, identyfikator bodźca, odpowiedzi, status i czasy techniczne), plan retencji i prawa wycofania, zatwierdzenie platformy, instrukcji i debriefingu. Przed badaniem głównym: pilotaż, zatwierdzony N, prerejestracja i manifest wersji bodźców, klucza, alokacji oraz kodu Python; po zebraniu danych zamrożony zbiór, suma kontrolna, wersje środowiska i reprodukowalny raport. Nie używa się generowania porad na żywo ani danych osobowych w LLM. Brak danych, zgód, walidacji bodźców i zamrożenia protokołu pozostaje jawny.

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-study-web`** (`APP-ARC-06`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.
- **`lib-study`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

## 2026-12-22: analiza metodologiczna wykonana niezależnie od protokołu empirycznego

[Python](analysis/criterion_benchmark.py), [raport](results/criterion-benchmark.json), cztery nowe testy. 252 konfiguracje modelu detekcji sygnału z identyczną indywidualną czułością w obu ramach, w 86 przypadkach |Delta| >= 0,15; zmieniał się próg i jego heterogeniczność. 32 konfiguracje beta-dwumianowe ×1500 powtórzeń (48 000 sztucznych doświadczeń). Dla korelacji 0,5 naiwny test epizodów pod H0 42,3–44,8% odrzuceń; uczestnikowy 4,7–5,6%. Planistyczna analiza normalna 160–640 osób rekrutowanych dla rho 0–0,5 przy założonych p, nie planowana liczebność ani moc bootstrapu. Wynik nie waliduje semantycznie banku ani wpływu ramowania. H1, Delta, równe wagi, bootstrap 9999, braki, kryteria T03, istniejąca reguła 320/560/1600 oraz PROSPECTIVE pozostają bez zmian. T04/T05 BLOCKED.
