# MSC-AAL-P08 — Pamięć prospektywna po przerwaniu zadania: przypomnienia kontekstowe wobec czasowych

**Program:** `arc-neuro` · **obszar:** `prospective-memory-interruptions-aal` · **rodzaj:** `IDEA` · **etap źródłowy:** `NEW_CROSS_PROGRAM_IDEA_HOLD`.

## Projekt badania

**Przedmiot:** Pamięć prospektywna po przerwaniu zadania: przypomnienia kontekstowe wobec czasowych.

- **Proponowany wynik główny:** Poprawne wykonanie odroczonej intencji w oknie niezależnym od przypomnienia. Estymand: marginalna różnica ryzyk (kontekstowe minus czasowe), jednostka: zaplanowana okazja w obrębie uczestnika i scenariusza.
- **Zakres i odrębność:** T01 GO dla dokumentacyjnego T02; warunkowy wkład i ograniczenia udokumentowano w ROADMAP.md. Własność przyszłego protokołu pozostaje niepotwierdzona.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-AAL-P02`, `MSC-ADHD-P01`, `MSC-AAL-P06`.


## T02. Roboczy protokół operacyjny (E4, 2026-12-03)

Projekt do walidacji, nie zamrożony protokół ani zgoda na badanie. Właściciel naukowy: Mateusz Pomianek. Zachowuje H1 dwustronną oraz estymand ze study.yaml.

### Definicje i zegar

- Intencja: jedna odroczona czynność z określonym obiektem i poprawnym działaniem, niezależna od samego wznowienia zadania głównego.
- Przerwanie: wymuszone zawieszenie zadania głównego i wykonanie jednakowego zadania zakłócającego. Zdarzenie zakończenia przerwania stanowi wspólne t=0, mierzone zegarem monotonicznym.
- Okazja: zaplanowane przez scenariusz udostępnienie czynności docelowej niezależnie od przypomnienia; okno [a,b) względem t=0. Granice 0 ≤ a < b, R > 0, wspólne dla sparowanych scenariuszy; koniec obserwacji nie wcześniej niż max(b,R). Zdarzenie wznowienia w R włącznie; intencja w b nie jest sukcesem.
- Wznowienie: pierwsza poprawna operacja kontynuująca poprzedni cel, a nie kliknięcie komunikatu ani wykonanie intencji. Latencja od t=0; osobny horyzont R, administracyjne prawostronne cenzorowanie przy braku wznowienia do R, awarie i wycofanie osobno.
- Wskaźnik Y=1: co najmniej jedno poprawne wykonanie w [a,b); Y=0: kompletna obserwacja ważnej okazji bez takiego wykonania. Przedwczesne, spóźnione, błędne i powtórzone działania rejestrować oddzielnie. Powtórzenie ani późniejsza utrata logu nie zmieniają potwierdzonego Y=1, jeśli integralność zapisu sukcesu zachowano. Niepełna obserwacja bez potwierdzonego sukcesu oznacza brak Y.

### Interwencja i ekspozycja

Układ wewnątrzosobniczy: każda osoba otrzymuje oba warunki w kontrbalansowanej kolejności, z różnymi równoważnymi scenariuszami i zrównoważonym przypisaniem scenariusza do warunku między osobami. Randomizacja na poziomie uczestnika do zrównoważonych sekwencji warunków i przypisań scenariuszy, z blokami pełnych kombinacji okresu i scenariusza; liczba prób i rozmiar bloków do ustalenia w T03. Nie powtarzać scenariusza u tej samej osoby. Jedna zaplanowana prezentacja na okazję, bez ponawiania. Identyczny tekst, rozmiar, położenie, czas ekspozycji i modalność. Nie warunkować dostarczenia na wcześniejszym sukcesie intencji. Wariant C wyzwala pierwszy kwalifikujący kontekst w z góry ustalonym przedziale po t=0; wariant T używa opóźnienia przypisanego przed próbą, niezależnego od aktualnego zachowania. Rozkład opóźnień T dopasować do niezależnego zestawu scenariuszy referencyjnych C, bez używania wyników tej samej osoby. Kontekst nie jest tożsamy z otwarciem okna. Brak kwalifikującego kontekstu oznacza niedostarczenie w C, bez zastępczego komunikatu; zachować próbę w przypisanym warunku. Równość planowanej dawki nie gwarantuje równości rzeczywistej ekspozycji. Raportować liczbę wyświetleń, czas prezentacji, opóźnienie i niedostarczenia według warunku; nie selekcjonować prób według dostarczenia. T03: wymagać najwyżej jednego wyświetlenia, identycznej zaplanowanej dawki i długości prezentacji, zgodności opóźnień T z przypisanym harmonogramem i C z kwalifikującym zdarzeniem. Przed testami ustalić tolerancję techniczną i kryterium dopasowania rozkładów; sprawdzić, czy różne przebiegi kontekstu przy tym samym czasie T zmieniają wyłącznie moment C. Jeśli dopasowanie znosi różnicę strategii, zmienić scenariusze przed akwizycją, nie korygować efektu post hoc.

### Estymand i obserwowalność

Efekt przypisania reguły C względem T na prawdopodobieństwo Y=1, marginalizowany względem wspólnego rozkładu uczestników i scenariuszy. Zdarzenia niedostarczenia wynikające z reguły są częścią interwencji. Awaria prezentacji, awaria scenariusza (brak okazji) i utrata logu mają osobne kody; brak obserwowalnego Y nie jest automatycznie zerem. Raportować wszystkie randomizowane okazje, przyczyny braków według warunku oraz analizę wrażliwości z granicami skrajnych przypisań brakujących Y. Wynik dla wszystkich zaplanowanych randomizowanych okazji dotyczy hipotetycznej sprawnej rejestracji i dostępnej okazji w przypadku awarii scenariusza; awaria przypomnienia przy obserwowalnym Y pozostaje częścią przypisanej strategii. Analiza główna zakłada MAR warunkowo względem warunku, okresu, scenariusza i zmiennych sprzed randomizacji, przy dodatnim prawdopodobieństwie obserwacji. Dopasować model logistyczny na obserwowanych wynikach z efektami uczestnika i scenariusza oraz okresem, następnie standaryzować do wszystkich zaplanowanych okazji z integracją efektów losowych; niepewność uwzględnia losowanie na poziomie osoby i strukturę scenariuszy. Jeśli MAR lub pozytywność są niewiarygodne, ograniczyć interpretację; granice skrajne: dla każdej strategii dolna granica to liczba sukcesów podzielona przez wszystkie zaplanowane okazje, górna dodaje brakujące Y do licznika. Granice różnicy: dolna C minus górna T i górna C minus dolna T (dla zrównoważonego planu; inaczej stosować zaplanowane wagi standaryzacji). Nie korygować o czas rzeczywistego przypomnienia jako zmienną po randomizacji. Wtórnie oszacować P(wznowienie do R) oraz RMST = E[min(T_wznowienia,R)] w obu warunkach i ich różnice; stosować analizę przeżycia z uwzględnieniem klastrów uczestników i scenariuszy. Przedwczesna utrata obserwacji jest osobnym zdarzeniem: cenzorowanie w ostatnim wiarygodnym czasie wymaga warunkowej niezależności, inaczej analiza wrażliwości i ograniczenie wniosków. Nie ograniczać analizy do osób wznawiających.

### Przebieg i odbiór

Instrukcja, sprawdzenie rozumienia, trening, losowanie sekwencji, ustanowienie intencji, zadanie główne, przerwanie, powrót i obserwacja obu niezależnych wyników do odpowiednich horyzontów. Nie kończyć rejestracji wznowienia po sukcesie intencji ani odwrotnie. Log: warunek przypisany, scenariusz i wersja, kolejność, t=0, a, b, R, kontekst, zaplanowane i rzeczywiste wyzwolenie i wyświetlenie, działania i wznowienie, stan obserwowalności oraz powody awarii. T03 ma ustalić i przetestować konkretne wartości a, b, R, czas przerwania, długość ekspozycji oraz rozkład opóźnień na scenariuszach bez udziału ludzi; przed odbiorem T02 należy sprawdzić, czy parametry te nie pozostawiają niejednoznacznych reguł klasyfikacji. Pilotaż T04 dopiero po wymaganych zgodach. Brak wyników empirycznych i zmiany HOLD.

### Recenzja T02 E3 (03.12.2026)

Odczyt źródeł na 5befa382ed366a1e3a65fe24f1b478019bd2bdbd. PARTIAL; odbiór po E4/E5. Ustalenia do naprawy:
- F01: main.tex dopuszcza wyłączenie po niedostarczeniu; zachować przypisany warunek, niezależnie od ekspozycji.
- F02: main.tex dopuszcza zakończenie po wykonaniu intencji; obserwować oba wyniki niezależnie.
- F03: określić założenie MAR warunkowo względem przypisania i uprzednich zmiennych, procedurę imputacji/standaryzacji oraz granice skrajnych przypisań; nie utożsamiać braku okazji z pominięciem.
- F04: jawna randomizacja sekwencji na osobę, zrównoważenie scenariusza i okresu, uwzględnienie okresu w modelu.
- F05: prawdopodobieństwo poprawnego wznowienia do R i ograniczony średni czas do wznowienia (RMST), osobno awarie; nie analizować wyłącznie osób wznawiających.
- F06: jedna planowana prezentacja, osobne faktyczne dostarczenia i opóźnienia; T03 ma sprawdzić tolerancje i kontrast strategii bez danych ludzkich.
- F07: ustalić granice parametrów i rozróżnić poprawność intencji od powtórzeń; sukces zarejestrowany przed późniejszą utratą logu pozostaje sukcesem, o ile jego poprawność jest potwierdzona. Zsynchronizować study.yaml, main.tex i changelog.

E4: F01–F07 poprawiono w protokole i zsynchronizowano plan oraz manuskrypt; odbiór E5 pozostaje otwarty. Brak zmian H1, statusu naukowego, uprawnień i kryteriów odbioru. Testy repozytorium i audit-live nieuruchomione. 

## T03. Specyfikacja scenariuszy offline (E1, 2026-12-03)

Wyłącznie deterministyczne testy techniczne, bez uczestników i wyników empirycznych. Parametry robocze, niezatwierdzone do pilotażu. Implementacja Python 3, biblioteka standardowa, bez zależności od aplikacji, sieci ani aparatury.

### Parametry i reguły

Czas w całkowitych milisekundach zegara wirtualnego. Przerwanie 30 s, wspólny początek t=0 po zakończeniu przerwania. Okno intencji [10 s,60 s), horyzont wznowienia R=90 s (włącznie), ekspozycja 5 s. Zdarzenie kontekstowe kwalifikuje się w [0 s,55 s], włącznie; C wybiera pierwsze takie zdarzenie, T ma ustalony przed próbą czas z zestawu 15,25,35,45 s. Brak kontekstu: zero komunikatów C, bez zastępstwa. Oba warianty mają najwyżej jedną prezentację identycznego komunikatu, również jeśli intencja została już wykonana. Okazja do wykonania intencji jest niezależna od kontekstu i komunikatu. Koniec planowanej obserwacji 90 s, chyba że wystąpi awaria lub wycofanie.

Dwa odrębne scenariusze robocze A i B: segregowanie przedmiotów oraz układanie wyposażenia; w każdym odrębny obiekt i czynność intencji oraz operacja wznowienia zadania. To przykłady techniczne, nie potwierdzenie psychometrycznej równoważności. Losować osoby do czterech kombinacji sekwencji CA/TB, TA/CB, CB/TA, TB/CA w pełnym bloku (liczba 4); każda osoba ma dwa okresy, oba warunki i każdy scenariusz raz. Używać jawnego ziarna pseudolosowego. To minimalny blok techniczny, nie plan liczebności badania.

Referencyjne przebiegi C: cztery niezależnie skonstruowane ślady z pierwszym kwalifikującym zdarzeniem odpowiednio w 15,25,35,45 s. Rozkład T jest dokładnie tym samym multizbiorem w teście referencyjnym; przydział czasu T niezależny od aktualnego śladu. Dla par różnych przebiegów C i identycznego T sprawdzić różne czasy C oraz identyczny czas T. Nie zakładać równości rozkładów i liczby faktycznych prezentacji u ludzi. Tolerancja w zegarze wirtualnym: 0 ms; tolerancja realnego interfejsu niezweryfikowana.

### Kontrakt implementacyjny

Plik protocol/scenarios.py: czyste funkcje harmonogramu, generowania bloków przypisań i klasyfikacji logów; identyfikatory scenariusza, warunku, okresu, czasu planowanego i rzeczywistego, typ zdarzenia, poprawność działania, stan okazji i obserwowalności. Utrata logu i awaria scenariusza oznaczane osobno; awaria prezentacji nie usuwa obserwowalnego Y. Potwierdzony sukces w oknie zachować mimo późniejszej utraty logu, jeśli zapis wiarygodny. Brak sukcesu przy niepełnej obserwacji to brak Y, nie zero. Wznowienie w R włącznie jest zdarzeniem; kompletna obserwacja bez wznowienia daje cenzorowanie administracyjne w R; przedwczesna utrata obserwacji ma odrębny kod i czas ostatniej wiarygodnej obserwacji. Oba wyniki klasyfikować niezależnie. Walidować typy, granice i porządek zdarzeń; jednoznacznie ustalić kolejność przy równych znacznikach czasu. Testy syntetyczne, bez interpretacji skuteczności.

### Kryteria odbioru technicznego

UT01 pierwszy kwalifikujący kontekst C; UT02 niezmienny czas T mimo zmiany kontekstu; UT03 najwyżej jeden komunikat, identyczna długość i treść; UT04 brak kontekstu bez zastępstwa; UT05 granice okna intencji i wznowienia; UT06 pominięcie odróżnione od awarii pomiaru, scenariusza i prezentacji; UT07 potwierdzony sukces mimo późniejszej utraty logu; UT08 administracyjne i przedwczesne zakończenie obserwacji; UT09 pełny blok i brak powtórzenia scenariusza; UT10 identyczny multizbiór opóźnień referencyjnych; UT11 reprodukowalność z ustalonym ziarnem; UT12 niezależność klasyfikacji obu wyników, również sukces przed przypomnieniem. Dodatkowo odrzucanie niepoprawnych logów i parametrów. Testy unittest; uruchomienie lokalne przed E5 oraz CI według AGENTS.md. T04 pozostaje zablokowane do wymaganych zgód.

### Recenzja techniczna T03 E3 (03.12.2026)

PARTIAL. Przegląd statyczny scenarios.py i 14 testów na 2cae25d0a67c184f79eda75272256fb099839209. CI 46997539391 w toku w chwili odczytu; brak wykonanych lokalnie testów.

- F01 (wysoki): reminder C wybiera kontekst także po zakończeniu wiarygodnej obserwacji, a przy jego braku zwraca no_context mimo wcześniejszej utraty obserwacji. Ograniczyć wyszukiwanie do obserwowalnych zdarzeń; odróżnić potwierdzony brak kontekstu w pełnym oknie kwalifikacji od nieobserwowalnego kontekstu po awarii. T ma zachować wcześniej przypisany harmonogram.
- F02 (wysoki): classify([]) implikuje pełną obserwację bez niezależnego dowodu jej zakończenia i dostępności okazji. Wymagać jawnego końca wiarygodnego śladu oraz potwierdzenia udostępnienia okazji. Nieobserwowalny wynik nie może być pominięciem. Zachować wiarygodnie potwierdzony sukces mimo późniejszej utraty obserwacji.
- F03 (średni): przy równoczesnych rodzajach STOP wynik stop_reason zależy od kolejności wejściowej. Ustalić deterministyczny priorytet albo zachować wszystkie przyczyny w kanonicznym porządku; awaria pomiaru ma pierwszeństwo przed akcją o tym samym czasie.
- F04 (średni): czas wykrycia log_loss nie musi oznaczać czasu ostatniego wiarygodnego zdarzenia. Wymagać jawnej granicy wiarygodnej obserwacji; odróżnić administracyjne cenzorowanie od przedwczesnej utraty i zdarzenia wznowienia w R.
- F05 (średni): opisy SCENARIOS nie służą jeszcze do weryfikacji poprawności działań. Wprowadzić minimalne identyfikatory obiektu i operacji docelowej oraz odrębnej operacji wznowienia dla A/B; deterministycznie walidować je w evaluate, zamiast polegać wyłącznie na correct. Nie rozbudowywać do GUI.
- F06 (niski): rozszerzyć testy o niepełne logi, granice kwalifikacji C, równoczesne awarie, zdarzenia po STOP, integralność typu kind, zły obiekt/operację, awarię dokładnie na granicy okna i niezależność obu wyników. Odróżnić techniczny fixture od rzeczywistej walidacji ekspozycji.

E4 ma poprawić F01–F06 i udokumentować komendę testów. W E5 wymagany jest rzeczywisty wynik wykonania testów na przypiętej wersji. Brak zmiany H1, estymandu, HOLD i zgód. Audit-live nieuruchomiony; recenzja dotyczy wyłącznie lokalnych źródeł artykułu.

### T03 E4: kontrakt obserwowalności i testy

Jawny Observation(last_reliable, opportunity_confirmed): ostatnia wiarygodna milisekunda włącznie, None przy braku obserwacji. Awaria o tym samym czasie wyprzedza akcję; wiarygodna granica musi poprzedzać STOP. Priorytet równoczesnych STOP: log_loss, scenario_failure, withdrawal. Potwierdzony brak kontekstu wymaga obserwacji do 55000 ms włącznie. Brak sukcesu oznacza Y=0 wyłącznie przy potwierdzonej okazji i obserwacji do 59999 ms włącznie. Identyfikatory obiektu i operacji sprawdzane względem TARGETS dla A/B. Zegar wirtualny nie potwierdza fizycznej prezentacji. Testy: `python -m unittest discover -s tests -p test_msc_aal_p08.py -v`. F01–F06: kod i regresje przygotowane, odbiór po rzeczywistym wykonaniu. HOLD bez zmian.

### T03 E5: odbiór częściowy (03.12.2026)

Przegląd statyczny na bf66c1e37f5e4a35ee105385fc21e17a16d0a0a1: F01/F03/F05/F06 poprawione w kodzie; wykonanie testów niepotwierdzone. F02/F04 wymagają doprecyzowania:
- F07: poprawna akcja w oknie przy opportunity_confirmed=False jest niespójnym śladem; jawnie odrzucić sprzeczność lub oznaczyć brak obserwowalności zamiast przypisywać Y=1. Zachować udokumentowany sukces po późniejszej utracie obserwacji.
- F08: gdy last_reliable=None, resume_time nie może wynosić sztucznego 0; użyć None i osobnego statusu braku obserwacji. Rozróżnić od wiarygodnego zdarzenia w t=0.

Lokalne pobranie przypiętego kodu nieudane: DNS raw.githubusercontent.com. CI 46997956807 było queued w pierwszym odczycie. E4 wymagane z przyczyn merytorycznych, nie z powodu oczekiwania na CI. T03 pozostaje NOT_VERIFIED, T04 BLOCKED, HOLD bez zmian.

### T03 E4: korekta F07–F08 (03.12.2026)

Sprzeczny ślad (potwierdzona poprawna akcja intencji w oknie przy niepotwierdzonej okazji) jest odrzucany przez ValueError, nie klasyfikowany jako sukces ani pominięcie. Potwierdzony sukces z potwierdzoną okazją zachowuje wartość po późniejszej utracie obserwacji. Przy last_reliable=None czas wznowienia jest None i status unobserved, niezależnie od przyczyny STOP; przyczyna pozostaje w stop_reason. Wiarygodne t=0 jest odrębnym przypadkiem (zdarzenie lub niepełna obserwacja). Dodano testy regresji F07/F08. Testy: `python -m unittest discover -s tests -p test_msc_aal_p08.py -v`. Odbiór po wykonaniu testów; HOLD bez zmian.

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-2d-desktop`** (`APP-ARC-01D`): rola `PRIMARY`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.
- **`app-carehome`** (`APP-ARC-09`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-2d-desktop`, `app-carehome`. Brak potwierdzonej integracji.
- **`lib-eye`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-2d-desktop`. Brak potwierdzonej integracji.
- **`lib-sim`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-study`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-2d-desktop`. Brak potwierdzonej integracji.
- **`lib-vis`**: status `RENAMED_ARCHITECTURE_ONLY`, proponowana zależność przez `app-2d-desktop`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Źródłowe materiały rozwija publiczny projekt [`arc-neuro`](https://github.com/MatPomGit/arc-neuro); oryginalny identyfikator `NEURO-IDEA-01`.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
