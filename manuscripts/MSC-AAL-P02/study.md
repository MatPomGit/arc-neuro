# MSC-AAL-P02 — Redukcja obciążenia poznawczego dzięki kontekstowej adaptacji interfejsu Smart Home

**Program:** `arc-neuro` · **obszar:** `cognition-accessibility-hci` · **rodzaj:** `IDEA` · **etap źródłowy:** `SOURCE_PLANNED_ARTICLE`.

## Projekt badania

**Przedmiot:** Redukcja obciążenia poznawczego dzięki kontekstowej adaptacji interfejsu Smart Home.

- **Proponowany wynik główny:** wymiar Mental Demand NASA-TLX (0–100, wyższy wynik oznacza większe wymagania), oceniany po każdej rozpoczętej próbie, również nieukończonej, jeżeli uczestnik chce i może odpowiedzieć. Nie jest to miara całego obciążenia poznawczego.
- **Zakres i odrębność:** Wymaga odrębnego przeglądu nowości i porównania ze źródłowym protokołem.
- **Metodologia:** prospektywny protokół T02 poniżej; bez wyników empirycznych i bez zamrożenia protokołu.
- **Powiązane MSC:** brak jawnego powiązania w rejestrze.

## Protokół T02 (projekt do zatwierdzenia)

Schemat wewnątrzosobniczy 2 × 2: statyczny S lub adaptacyjny A, zadanie proste lub złożone. S prezentuje wszystkie funkcje neutralnie. A wyróżnia funkcję zgodną z jawną regułą stanu i celu, bez przemieszczania kontrolek, ukrywania funkcji ani skracania ścieżki. Identyczne treści, geometria, działania i stany początkowe w obu wariantach. Trafność określa reguła referencyjna, niezależnie od sukcesu uczestnika. Proste zadania wymagają jednej decyzji, złożone co najmniej trzech zależnych decyzji; równoważne warianty w obrębie poziomu wymagają kalibracji. H3a i H3b pozostają poza podstawowym eksperymentem.

Każdy uczestnik otrzymuje wszystkie cztery warunki w kontrbalansowanej kolejności (zrównoważony kwadrat Williamsa), z rotacją równoważnych wariantów scenariuszy (każdy scenariusz występuje w S i A u różnych uczestników, ale nie jest powtarzany u tej samej osoby), treningiem poza próbami ocenianymi i resetem stanu. Proponowana populacja: pełnoletnie osoby zdolne do świadomej zgody i obsługi interfejsu z przewidzianymi dostosowaniami; próba dogodnościowa, bez roszczenia reprezentatywności klinicznej.

Estymand H1: średnia różnica A minus S w punktach Mental Demand, z równą wagą obu poziomów złożoności oraz równymi wagami scenariuszy w obrębie poziomu i uczestników. H2: różnica kontrastów A minus S między zadaniami złożonymi i prostymi. Ocenę pobiera się bezpośrednio po zakończeniu lub przerwaniu próby, przed informacją zwrotną. Wersja językowa i kotwice skali wymagają weryfikacji przed akwizycją.

Sukces oznacza osiągnięcie uprzednio określonego stanu docelowego. Błąd krytyczny to wykonanie działania naruszającego jawny zakaz bezpieczeństwa scenariusza; ponowne naruszenie liczy się jako osobne zdarzenie. Czas ekspozycji mierzy się monotonicznie od udostępnienia interfejsu do zakończenia próby. Czas do celu jest obserwowany tylko przy sukcesie; limit administracyjny oznacza cenzurowanie prawostronne, a awaria i rezygnacja są odrębnymi zdarzeniami. Limit czasu ustala się po kalibracji, identycznie dla porównywanych wariantów scenariusza. Nieukończenie nie oznacza braku oceny Mental Demand; nie przypisuje się brakującej ocenie zera. Awaria, limit czasu, dobrowolne przerwanie i brak odpowiedzi mają odrębne kody; nie usuwa się niepowodzeń na podstawie wyniku.

Analiza H1: liniowy model mieszany z interakcją wariantu i złożoności, kolejnością, numerem próby, doświadczeniem oraz losowymi efektami uczestnika i scenariusza; nachylenie wariantu dla uczestnika, jeśli identyfikowalne. Przed akwizycją sprawdzić pełny rząd macierzy efektów stałych (nie dublować okresu i numeru próby), krzyżowanie scenariuszy z wariantem oraz ustalić regułę uproszczenia modelu. Jeśli wariant jest skonfundowany ze scenariuszem, poprawić przydział przed badaniem. H1: dwustronny poziom 0,05, 95% CI; H2 drugorzędowa, z nominalnym 95% CI bez deklaracji odrębnego potwierdzenia; H1 jest jedyną hipotezą pierwszorzędową. Analiza wrażliwości: model porządkowy i odchylenia od MAR (przesunięcia brakujących ocen w granicach skali). Raportować ukończenie, błędy i czas łącznie; czas w ukończonych próbach jest opisem warunkowym, nie samodzielnym dowodem korzyści. Limity czasu i inne powody przerwania rozróżniać.

Przed T04: uzasadnić minimalną różnicę praktyczną i liczebność na podstawie symulacji precyzji lub mocy z parametrami kalibracyjnymi, zatwierdzić język skali, liczbę prób, limity czasu, zasady uproszczenia modelu i zakres analizy braków. T03 może realizować techniczny scenariusz bez uczestników. Badania z uczestnikami wymagają odrębnych zgód.

## T03. Reprodukcja techniczna

Referencyjna maszyna stanów: [protocol/simulator.py](protocol/simulator.py). Cztery syntetyczne scenariusze obejmują po dwa warianty na poziom złożoności; w każdym wariancie S i A dostępne są te same kontrolki i przejścia stanów. Różni się jedynie pole highlight. Funkcja allocation(index) zwraca jedną z ośmiu zrównoważonych kombinacji kolejności i rotacji scenariuszy. Funkcja replay przyjmuje jawne względne czasy w milisekundach, odtwarza stan od początku, rozróżnia sukces, limit czasu, awarię i rezygnację oraz zwraca czas ekspozycji i czas do celu osobno. Zakazane działanie alarm jest rejestrowane jako błąd krytyczny.

Z katalogu głównego repozytorium uruchomić:

```sh
python -m unittest discover -s manuscripts/MSC-AAL-P02/tests -v
```

Testy są również włączone do głównego zestawu przez tests/test_msc_aal_p02.py (python -m unittest discover -s tests -v). Funkcja presentation udostępnia stan kontrolek i wyróżnienie przed pierwszym działaniem; replay zwraca initial_view i final_view. Testy sprawdzają częściowe wykonanie, niechronologiczne zdarzenia oraz równoważność stanów i kontrolek, wyróżnienie kontekstowe, deterministyczność, błędy, reset, niepoprawne dane i kontrbalansowanie. Nie wymagają pakietów zewnętrznych. Wszystkie czasy i zdarzenia są syntetyczne. Prototyp nie ma GUI, nie realizuje pomiaru NASA-TLX i nie steruje urządzeniami; zgodność geometrii graficznej oraz równoważność psychometryczna wymagają dalszej walidacji. Przydział ośmiu slotów jest wzorcem technicznym, nie ustaloną liczebnością próby.

## Stanowisko badawcze

**`ST-06`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-carehome`** (`APP-ARC-09`): rola `PRIMARY`, decyzja `MVP`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-sim`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

## T04: demonstrator techniczny (09.12.2026)

[Interfejs Python/Tkinter](protocol/interface.py) wykorzystuje `replay` bez modyfikacji symulatora. Okno 640 × 440 i kontrolki mają wspólną geometrię S/A; A wyróżnia aktualną funkcję. Przejście task → rating → done oddziela wykonanie zadania od próbnej oceny 0–100 lub braku odpowiedzi. Reset po zapisie.

[Moduł akwizycji](protocol/acquisition.py) korzysta z `time.monotonic_ns()` i wstrzykiwanego zegara testowego; względne czasy w całkowitych ms, automatyczny limit sprawdzany co 20 ms i przed każdym działaniem. Domyślne 1000 ms to wyłącznie limit techniczny. Początek zegara po przygotowaniu okna i zapisaniu początkowego checkpointu; fizyczna latencja ekranu, wejścia i zapisu pozostaje do kwalifikacji. Limit oznacza nominalny administracyjny czas końca, nie pomiar chwili fizycznego ukrycia widoku.

Nowa lokalna baza SQLite (synchronous=FULL, plik tworzony wyłącznie pod nieistniejącą ścieżką) przechowuje checkpoint każdej rozpoczętej próby i każdego działania, zakończenia oraz oceny. Stan GUI jest zatwierdzany po transakcji; błąd zapisu blokuje dalsze działania. Schemat v2: synthetic_technical, rodzaj zegara, faza, wynik replay, limit, kompletność czasu, dolna granica ekspozycji, ocena, brak odpowiedzi i flaga odzyskania. Walidacja sprawdza cały replay, zakres oceny, chronologię, wynik, przyczynę końca i zachowanie zatwierdzonej historii. Zamknięcie okna oznacza przerwanie, o ile wcześniej nie zakończono zadania; brak oceny zapisuje się osobno. Po awarii procesu jawne odzyskanie wyłącznie po jego zakończeniu zamyka nieukończone rekordy bez duplikatów. Nieznany czas końca to null, z zachowaniem ostatniej potwierdzonej dolnej granicy; znane zakończenie przed awarią zachowuje swój status. Rekordy nie zawierają identyfikatorów uczestników. Wyłącznie lokalne dane techniczne, poza repozytorium.

Uruchomienie z katalogu repozytorium (Tkinter i ekran; nowa ścieżka lokalnej bazy):

```sh
python manuscripts/MSC-AAL-P02/protocol/interface.py --technical --scenario complex_light --variant A --limit-ms 10000 --db /tmp/aal-p02-technical.sqlite
# Odzyskanie wyłącznie po zakończeniu procesu:
python manuscripts/MSC-AAL-P02/protocol/interface.py --technical --recover --db /tmp/aal-p02-technical.sqlite
xvfb-run -a python -m unittest discover -s manuscripts/MSC-AAL-P02/tests -v
```

Odbiór lokalny: 22/22 PASS (7 testów symulatora, 6 interfejsu, 9 akwizycji; 3 testy GUI) w izolowanym środowisku Python 3.13.5, SQLite 3.46.1, Tk 8.6, Xvfb. [Testy akwizycji](tests/test_acquisition.py) obejmują rzeczywiste przerwanie procesu, awarię transakcji, odtworzenie i brak duplikatów, zegar testowy, deadline oraz spójność rekordów. Zgodność sześciu blobów z lokalnie uruchomionymi plikami na rewizji [921112b](https://github.com/MatPomGit/arc-neuro/commit/921112b0e71d91b87f1be5ff8e8e653487e4fce1): simulator 013f49c2af5684bdaee4259d94e0c23a00aff7f5; acquisition eaeba0010613e4e0b72d69ba7e0b60fb83f9512f; interface abd544694600de40a0c4fb83a8f3d1ece2ef00f3; test_simulator 1f75c19082280cdee03b3d1ef6e549d0dc455c63; test_acquisition 6a5da872afdeec4af39f7b3043ea9bc3ff6c8590; test_interface fe171a04323009aee1d86379bc28c6355407c826. Bez ekranu testy GUI są jawnie pomijane. Pełne CI osobno; audit-live UNAVAILABLE.

Przed pilotażem: kwalifikacja stanowiska i latencji, zatwierdzenie planu danych (dostęp, retencja, pseudonimizacja), kalibracja scenariuszy, skali, limitów i parametrów modelu oraz wymagane zgody. Nie wykonano pomiarów uczestników ani testów odporności na fizyczną utratę zasilania. T04 pozostaje BLOCKED dla badań z uczestnikami.
