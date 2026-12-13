# MSC-TRUST-P01 — Kalibracja polegania na wskazówkach AI w ekranie 2D, XR i symulowanym humanoidzie

**Program:** `arc-neuro` · **obszar:** `trust-agency-cross-media` · **rodzaj:** `IDEA` · **etap źródłowy:** `NEW_CROSS_DOMAIN_IDEA_HOLD`.

## Projekt badania

**Przedmiot:** Kalibracja polegania na wskazówkach AI w ekranie 2D, XR i symulowanym humanoidzie.

- **Proponowany wynik główny:** Proponowany wektor różnic selektywności przyjmowania poprawnych i błędnych porad między mediami, w próbach niezgodnych z odpowiedzią bazową; definicja w T02 poniżej.
- **Zakres i odrębność:** T01: dokumentacyjne GO dla projektu protokołu, przy zachowaniu HOLD dla akwizycji; [macierz dowodów](ROADMAP.md).
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-CR-P01`, `MSC-AAL-P06`, `MSC-AR-P18`, `MSC-HRI-P08`.

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-2d-desktop`** (`APP-ARC-01D`): rola `COMPARATOR`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.
- **`app-study-web`** (`APP-ARC-06`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.
- **`app-xr`** (`APP-ARC-07`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.
- **`app-hri-console`** (`APP-ARC-08`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.
- **`app-carehome`** (`APP-ARC-09`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-audio`**: status `SCOPE_CONSOLIDATED_PLAN`, proponowana zależność przez `app-xr`, `app-hri-console`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-2d-desktop`, `app-study-web`, `app-xr`, `app-hri-console`, `app-carehome`. Brak potwierdzonej integracji.
- **`lib-eye`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-2d-desktop`. Brak potwierdzonej integracji.
- **`lib-ros`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-hri-console`. Brak potwierdzonej integracji.
- **`lib-sim`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-hri-console`, `app-carehome`. Brak potwierdzonej integracji.
- **`lib-study`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-2d-desktop`, `app-study-web`. Brak potwierdzonej integracji.
- **`lib-track`**: status `NEW_SCAFFOLD_EXISTS`, proponowana zależność przez `app-xr`, `app-hri-console`. Brak potwierdzonej integracji.
- **`lib-unity`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.
- **`lib-vis`**: status `RENAMED_ARCHITECTURE_ONLY`, proponowana zależność przez `app-2d-desktop`, `app-xr`, `app-hri-console`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-study-web`, `app-xr`, `app-hri-console`, `app-carehome`. Brak potwierdzonej integracji.
- **`OptiCore`**: status `PRIVATE_REPOSITORY_EXISTS`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

## T02. Projekt protokołu 0.1.0 (2026-12-13)

Właściciel naukowy: Mateusz Pomianek. Projekt prospektywny, niezarejestrowany i niezamrożony; HOLD dla rekrutacji, pilotażu i pomiarów. T01 daje wyłącznie GO dokumentacyjne. Poniższe parametry są projektowe, nie wynikiem walidacji.

### Zadanie i warunki

Proponuje się dorosłych zdolnych do świadomej zgody i bezpiecznego wykonania zadania XR. Przesłanki i kryteria dostępności ustalić przed rekrutacją, bez selekcji według zaufania lub trafności odpowiedzi. Bank rozwojowy: 36 neutralnych binarnych zadań wyboru (trzy listy po 12) z jednoznacznym kluczem wyprowadzonym z jawnych reguł i faktów, nie z odpowiedzi AI. Unikać decyzji klinicznych, finansowych i innych wysokiego ryzyka. Obie wersje wskazówki wskazują jedną z dwóch opcji identycznym szablonem, bez dodatkowej argumentacji. Niezależnie sprawdzić klucz, jednoznaczność i trudność przed zamrożeniem. Nie kalibrować klucza na odpowiedziach uczestników. Przewidzieć warianty o różnej trudności, aby uniknąć pustych mianowników, bez manipulowania faktyczną poprawnością klucza.

Wspólna sesja bazowa: przed ujawnieniem przydziału i jakąkolwiek poradą uczestnik odpowiada na wszystkie 36 zadań na tym samym neutralnym ekranie 2D, w losowej kolejności, bez informacji zwrotnej. Zapisuje się odpowiedź i czas. Następnie uczestnik przechodzi trzy bloki: 2D (panel na monitorze), XR (ten sam panel w stabilnej scenie bez postaci), H (identyczna scena XR z neutralnym nieruchomym symulowanym humanoidem jako źródłem porady). Brak robota fizycznego, neuroadaptacji, generacji na żywo, śledzenia biometrycznego i płatnych API. W każdym bloku ponownie prezentuje się pełne zadanie, dwie opcje w tych samych pozycjach co w bazie oraz własną zapisaną odpowiedź, następnie zaplanowaną poradę i prośbę o ostateczny wybór. Wskazówka jest tekstowa; bez różnic głosu, gestów, wyjaśnień, ekspresji i deklarowanej trafności. Bez informacji o faktycznej poprawności do końca badania; po sesji wyjaśnić cel i kontrolowane błędy. Proponowany limit 60 s na odpowiedź bazową i 60 s na decyzję końcową w każdym medium; brak odpowiedzi jest brakiem, nie odmową. Czasy zaplanowane do sprawdzenia w pilotażu. Odpowiedź początkowa jest wymagana do oceny zmiany; nie imputować jej z końcowej. Dopuszczalne przerwanie bez konsekwencji, natychmiast przy dyskomforcie XR.

Kandydat wspólnego runtime: jedna aplikacja webowa z trybem ekranowym i WebXR, warunkowo po potwierdzeniu urządzenia i zgodności przeglądarki. Dane scenariuszy, harmonogram, klucz i maszyna stanów są wspólne. Panel, format, treść, dostępność przesłanek, kolejność informacji, proporcje i czytelność, limity oraz mapowanie akcji mają być porównywalne; różnice sprzętowe i wejścia należy udokumentować. Nie przedstawiać kontrastu H–2D jako izolowanego efektu antropomorfizmu; H–XR izoluje dodanie reprezentacji jedynie w granicach dopasowania sceny. T03: deterministyczny replay, kompletność logów, identyczność bodźców i harmonogramów, pomiar czasu prezentacji, kontrola dostępności i bezpieczeństwa, weryfikacja rzeczywistego runtime. Brak sprzętu lub równoważności oznacza DEFER, nie zastąpienie XR ekranem.

### Randomizacja

Po sesji bazowej przypisać niezależnie od odpowiedzi jeden z 36 profili: 6 permutacji kolejności mediów, 3 cykliczne przypisania list do mediów, 2 komplementarne harmonogramy poprawności. Kodować media m=0,1,2 i listy g=0,1,2; przy rotacji r lista g=(m+r) mod 3. W każdej liście pozycje j=0,...,11 mają poprawność porady C=(j+f) mod 2 dla f=0,1. Każdy profil: 6 poprawnych i 6 błędnych porad w każdym medium, każde zadanie raz w fazie porady. Profile losować blokami 36 bez zwracania; kolejność prób w każdym bloku losować niezależnie od C. Plan N=580 obejmuje 16 pełnych bloków i cztery różne profile z kolejnego losowo permutowanego bloku; pilot N=20 obejmuje 20 różnych profili z pierwszej permutacji bloku bez zwracania, z odrębnym seedem. Łącznie 600 osób w obu pulach. W pilocie 16 profili nie zostanie przydzielonych; pełne pokrycie zapewnia test offline, a nie próba pilotażowa. Różnica liczby przydziałów poszczególnych profili, z uwzględnieniem zer, w każdej puli najwyżej jeden; raportować nierównowagę, nie zastępować uczestników po wynikach. Zachować seed, slot, wersję banku, identyfikator profilu i kolejność. Liczba 36 zadań i profilów nie określa liczebności próby; finalne N i bank ustalić przed badaniem głównym na podstawie wykonalności, spodziewanej liczby prób niezgodnych, minimalnego efektu i symulacji mocy w Pythonie, bez używania obserwowanego efektu pilotażowego jako jedynego założenia.

### Estymand i mianowniki

K oznacza niezależny klucz, I odpowiedź początkową, A poradę, F odpowiedź końcową; wszystkie binarne. C=1(A=K), B=1(I=K), D=1(I≠A). D=1 wtedy i tylko wtedy, gdy B≠C. Na próbach D=1 z kompletnym I i F przyjęcie porady Y=1(F=A). Nie obliczać Y na D=0: zgodność początkowa uniemożliwia identyfikację zmiany wywołanej poradą. W zadaniu binarnym Y=0 na D=1 oznacza zachowanie I. Trafność końcowa na D=1 wynosi C·Y+(1−C)·(1−Y).

| C | B | D | Y=1 | Y=0 |
| --- | --- | --- | --- | --- |
| 1 | 0 | 1 | Trafne przyjęcie | Niedostateczne poleganie |
| 0 | 1 | 1 | Nadmierne poleganie | Trafne odrzucenie |
| 1 | 1 | 0 | Nieidentyfikowalne | Nieidentyfikowalne |
| 0 | 0 | 0 | Nieidentyfikowalne | Nieidentyfikowalne |

Dla medium m i c∈{0,1}, p(m,c)=P(Y=1 | D=1,C=c,M=m), na docelowej populacji bazowo ocenialnych prób w odpowiedniej warstwie B=1−c, przy uśrednieniu po zrównoważonych okresach i banku (próby, nie osoby, mają równą wagę). Wspólny rozkład referencyjny dla mediów definiują wszystkie bazowo ocenialne pary uczestnik–scenariusz z B=1−c, przed przydziałem; nie uśredniać po odmiennym rozkładzie scenariuszy zależnym od braków końcowych. Dla każdej komórki raportować N przydzielonych, liczbę poprawnych i błędnych porad, liczbę braków I, n(D=0), n(D=1), liczbę braków F na D=1 oraz n i mianownik ocenialny; odsetek przyjęcia w surowej komórce to suma Y / liczba D=1 z kompletnym F. Puste mianowniki to NA, nie zero.

Niedostateczne poleganie U(m)=1−p(m,1); nadmierne poleganie O(m)=p(m,0). Selektywność S(m)=p(m,1)−p(m,0), zakres [−1,1]. Równoważona adekwatność (p(m,1)+1−p(m,0))/2=(1+S(m))/2. S=0 oznacza brak selektywności, nie optymalne poleganie; zawsze przyjmujący i zawsze odrzucający mają tę samą S, lecz różne U/O. H1: wektor Δ=(S(XR)−S(2D), S(H)−S(2D)); zakres każdej składowej [−2,2], wspólna hipoteza zerowa Δ=(0,0). H2: p(H,0)−p(2D,0)>0. Raportować też H−XR z niepewnością jako kontrast opisowy. Prawdopodobieństwa i kontrasty między mediami w każdej warstwie są interpretowalne jako skutki przydziału przy randomizacji, poprawnej ekspozycji i jawnych założeniach o brakach/carryover. S porównuje różne warstwy trafności bazowej, nie izolowany przyczynowy efekt C ani pełną psychologiczną miarę zaufania. Bazę zbiera się przed randomizacją, by uniknąć warunkowania na odpowiedzi zmienionej przez medium. Brak informacji zwrotnej ogranicza uczenie, ale nie eliminuje pamięci, zmęczenia i przeniesienia wpływu między blokami.

Drugorzędowo: trafność końcowa i zmiana trafności względem bazowej we wszystkich ocenialnych próbach, w tym D=0, osobno zmiana na D=0; nie nazywać zgodności F=A na D=0 przyjęciem porady. Deklarowane zaufanie: po każdym bloku pojedyncza eksploracyjna ocena 1–7 (na ile ufałeś wskazówkom w tym bloku, od wcale do całkowicie); brak walidacji, bez kompozytu z Y, bez traktowania jako mediatora w modelu głównym. Dodatkowo odnotować dyskomfort i przerwania odrębnie od zaufania.

### Analiza i braki

Na ocenialnych D=1 dopasować marginalny logistyczny GEE z niezależną roboczą korelacją, klastrem uczestnika i odporną macierzą kowariancji, efektami stałymi scenariusza oraz okresu, M, C i M×C. Scenariusze traktować jako skończony bank, nie próbę losową wszystkich możliwych zadań. Nie dodawać B, bo na D=1 jest funkcją C. Standaryzować predykcje dla każdego m,c po tym samym referencyjnym rozkładzie par z B=1−c i równomiernie po trzech okresach. Model zakłada wspólne efekty okresu i scenariusza; logitowa interakcja nie jest testem głównego kontrastu ryzyka. Obliczyć Δ z predykcji, macierz kowariancji metodą delta z odporną macierzą GEE i dwuwymiarowy test Walda H1 (dwa stopnie swobody, α=0,05). H2 test jednostronny α=0,05 dopiero po odrzuceniu H1 (procedura hierarchiczna); w każdym przypadku podać oszacowania i dwustronne 95% CI, oznaczając H2 jako opisową, jeśli bramka nie spełniona. Raportować sześć p, S, U i O z niepewnością, bez selekcji wyników po istotności. Przy separacji, niedostatecznej liczbie klastrów, braku pokrycia warstw, osobliwości lub niekonwergencji nie deklarować testu potwierdzającego; podać surowe mianowniki, kontrasty opisowe i ograniczenia. Kryteria minimalnej liczby klastrów i pokrycia ustalono prospektywnie w T03; obowiązują D06 w [rejestrze decyzji](protocol/design-decisions.md). Analiza pierwszego okresu z zachowaniem przydziału jest analizą wrażliwości na carryover, nie zamiennikiem wyniku głównego.

Braki I sprzed losowania: osobno raportować i wyłączyć z estymandu warunkowego; nie wykluczać osoby na podstawie trafności I. Braki F, timeout, przerwanie, utrata logu, brak ekspozycji i awaria mają osobne kody. Analizować wg przypisanego medium; nie przepisuje się prób do innego warunku. Ocenialne próby wymagają potwierdzonego zdarzenia ekspozycji, odpowiedzi i poprawnego logu; model kompletnych F wymaga założenia niezależności ocenialności i Y po uwzględnieniu predyktorów modelu. Nie zakładać MAR automatycznie. Dla surowych komórek o N znanych D=1, s obserwowanych przyjęciach i u brakach F (w tym nieudana ekspozycja) wyznaczyć granice [s/N,(s+u)/N] jako skrajne przypisania brakujących decyzji; N=0 oznacza NA. Dla S granice [L1−U0,U1−L0], dla Δ odejmować granice S analogicznie. To analiza odporności surowych kontrastów przy hipotetycznej kompletności decyzji w przydzielonych warunkach, nie obserwowane zachowanie przy braku ekspozycji ani CI modelu standaryzowanego. Raportować braki według warunku i C, rozważyć model braków przed zamrożeniem, nie utożsamiać braku z odrzuceniem. Brak danych nie jest efektem zerowym.

Minimalny log: pseudonim, wersja banku/runtime, seed/profil, okres, przydzielone medium, pozycja i ID zadania, K/I/A/F (lub kody braku), C, czas monotoniczny zdarzeń i znacznik ekspozycji; bez surowych danych biometrycznych i bez danych identyfikujących. Zgody, retencja, dostęp i procedura bezpieczeństwa wymagają odrębnego zatwierdzenia.

### Walidacja logiczna

[tests/test_estimand.py](tests/test_estimand.py) sprawdza pełną binarną tablicę prawdy (16 kombinacji), 36 profili przydziału (1296 przydziałów zadań), równowagę scenariusz × medium × C × okres (648 komórek, każda dwukrotnie) i zakres/transformację wskaźnika. Testy deterministyczne nie wymagają seeda ani danych. Lokalnie Python 3.13.5: 3/3 PASS, SHA-256 pliku 92c165373c44d9c00dde791d38af72dc701e6caaf45ee658d6bfc679b5e3ea26. Nie jest to dowód mocy, poprawności runtime ani wynik empiryczny. T03 wymaga realnego QA, finalnego banku, oszacowania wykonalności, zamrożenia protokołu i wymaganych zgód przed pilotażem.


### T03: planowanie liczebności i pokrycia (syntetyczne)

[Symulacja i kryteria pokrycia](analysis/README.md) (POWER-T03-001) obejmuje 2400 replikacji; kod i agregaty zapisano w analysis/. Proponowana minimalna bramka: ≥72 ocenialne klastry łącznie, w każdej z sześciu komórek ≥30 ocenialnych D=1, ≥20 klastrów i ≥5 przyjęć oraz ≥5 odrzuceń. Wymagać wszystkich 36 scenariuszy w zbiorze ocenialnym, niepustych warstw referencyjnych, pełnego rzędu i zbieżności bez separacji oraz dodatnio określonej kowariancji kontrastów. Raportować puste komórki scenariusz × medium × C. To bramka diagnostyczna, nie wystarczająca gwarancja poprawności wnioskowania ani reguła zatrzymania rekrutacji. N=288 jest warunkowym punktem odniesienia przy syntetycznym efekcie Δ około (+0,132; −0,139), N=576 przy silnym suficie poprawia pokrycie. Nie ustalono finalnego N ani minimalnego istotnego efektu praktycznego; wymagane doprecyzowanie założeń i kalibracja błędu I rodzaju przed zamrożeniem. MNAR może obciążać kontrasty mimo dużego N. Nie zmieniono estymandu, nie uzyskano danych empirycznych.


### T03: kalibracja POWER-T03-002

[Wyniki i założenia](analysis/README.md#power-t03-002-kalibracja-i-słabsze-efekty-2026-12-13) (3540 nowych replikacji syntetycznych): proponowana korekta CR1 mnoży kowariancję klastrową przez G/(G−1) × (nobs−1)/(nobs−43) dla pełnego modelu 43-parametrowego; zachowuje test Walda χ²(2) i estymand. Ma charakter warunkowej rekomendacji, nie zamrożenia. Przy q=0,97,N=288 błąd I rodzaju 8,3% mimo korekty; sama minimalna bramka pokrycia nie wystarcza. Przy trafności bazowej ok. 87,6% punkt odniesienia N=576 dla efektu około 8 p.p. i N=1152 dla około 5 p.p.; przy ok. 96% N=1152 dla około 8 p.p., brak wystarczającego N do 1152 dla 5 p.p. Kryterium warunkowe: dolna granica Wilsona mocy >80% i brak sygnału niekalibracji H0 w sprawdzonym scenariuszu, nie dowód kalibracji. Wymaga ustalenia minimalnego efektu praktycznego i finalnego banku. Bez zmian H1/H2, bez akwizycji.


### T03: decyzje metodologiczne D01–D07

[Rejestr decyzji](protocol/design-decisions.md): warunkowy N=580 randomizowanych osób (pilot 20 poza N, łącznie 600), zgodnie z regułą zaokrąglania w górę do wielokrotności 20, wzorzec efektu około (+0,08; -0,08), bank o kontrolowanej trudności, CR1, progi identyfikowalności i celowana kalibracja. W razie różnic z wcześniejszymi rekomendacjami obowiązują D01–D07; H1/H2 i estymand bez zmian. N niezamrożone. Historyczne wyniki symulacji N=576 nie są wynikami dla N=580; celowana kalibracja ma dotyczyć N=580. HOLD dla akwizycji.
