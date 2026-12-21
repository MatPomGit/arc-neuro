# MSC-AAL-P02 — Redukcja obciążenia poznawczego dzięki kontekstowej adaptacji interfejsu Smart Home

**Program:** `arc-neuro` · **obszar:** `cognition-accessibility-hci` · **rodzaj:** `IDEA` · **etap źródłowy:** `SOURCE_PLANNED_ARTICLE`.

## Projekt badania

**Przedmiot:** Redukcja obciążenia poznawczego dzięki kontekstowej adaptacji interfejsu Smart Home.

- **Wynik główny projektu:** wymiar Mental Demand NASA-TLX (0–100 co 5 pkt, wyższy wynik oznacza większe wymagania), oceniany po każdej rozpoczętej próbie, również nieukończonej, jeżeli uczestnik chce i może odpowiedzieć. Nie jest to miara całego obciążenia poznawczego.
- **Zakres i odrębność:** Wymaga odrębnego przeglądu nowości i porównania ze źródłowym protokołem.
- **Metodologia:** prospektywny protokół T02/T04 poniżej; bez wyników empirycznych i bez zamrożenia protokołu.
- **Powiązane MSC:** brak jawnego powiązania w rejestrze.

## Protokół T02/T04 (decyzje projektowe 2026-12-13; przed zamrożeniem)

Schemat wewnątrzosobniczy 2 × 2: statyczny S lub adaptacyjny A, zadanie proste lub złożone. S prezentuje wszystkie funkcje neutralnie. A wyróżnia funkcję zgodną z jawną regułą stanu i celu, bez przemieszczania kontrolek, ukrywania funkcji ani skracania ścieżki. Identyczne treści, geometria, działania, stany początkowe i cele S/A. Trafność określa reguła referencyjna niezależnie od sukcesu uczestnika. Jedna decyzja w zadaniu prostym, trzy zależne decyzje w złożonym. H1 jest jedyną hipotezą pierwszorzędową; H2 drugorzędowa, H3a/b poza podstawowym eksperymentem. Bez EEG, okulografii, VLM i fizycznego IoT.

Każdy uczestnik wykonuje w jednej sesji cztery oceniane próby (jedną na warunek), zrównoważony kwadrat Williamsa × dwie rotacje scenariuszy (8 slotów), bez powtarzania scenariusza u tej samej osoby. Przed akwizycją wygenerować losowe permutacje wszystkich ośmiu slotów w kolejnych blokach; przy ostatnich czterech osobach wylosować jeden slot na sekwencję i dwa na rotację, bez użycia wyników, i zachować ziarno oraz przydział. Trening obu interfejsów na odrębnych zadaniach, neutralna instrukcja, reset przed każdą próbą i 30 s przerwy między próbami. Pełnoletnie osoby zdolne do świadomej zgody i obsługi interfejsu z przewidzianymi dostosowaniami; próba dogodnościowa, bez roszczeń reprezentatywności klinicznej. Pilotaż niezależny od próby głównej. Doświadczenie mierzyć przed przydziałem: regularna obsługa Smart Home co najmniej raz tygodniowo w ostatnim miesiącu (tak/nie).

Estymand H1: średnia różnica A minus S w punktach Mental Demand, z równą wagą poziomów złożoności, scenariuszy w obrębie poziomu i uczestników. H2: różnica kontrastów A minus S między zadaniami złożonymi i prostymi. Mental Demand NASA-TLX 0–100 co 5 pkt, od małych do dużych wymagań umysłowych; ocena bezpośrednio po każdej rozpoczętej próbie, także przerwanej, przed informacją zwrotną, o ile uczestnik chce i może odpowiedzieć. Robocza polska instrukcja i kotwice są określone w [kwalifikacji T04](protocol/T04_qualification.md#robocza-instrukcja-mental-demand-aktualizacja-2026-12-21-do-zatwierdzenia-przed-pilotażem) na podstawie podręcznika NASA oraz poradnika CIOP-PIB (Zużewicz i in., 2014, s. 38). Przed pomiarami sprawdzić istniejącą polską adaptację i przeprowadzić odbiór dwujęzyczny. Bez deklaracji walidacji językowej bez dowodu, wag, globalnego TLX ani Raw TLX.

Sukces oznacza osiągnięcie uprzednio określonego stanu docelowego. Błąd krytyczny to naruszenie jawnego zakazu bezpieczeństwa scenariusza; ponowne naruszenie liczy się osobno. Czas ekspozycji mierzy się monotonicznie od udostępnienia interfejsu do zakończenia próby. Czas do celu jest obserwowany tylko przy sukcesie; limit administracyjny oznacza cenzurowanie prawostronne, awaria i rezygnacja są odrębnymi zdarzeniami. Limity pilotażowe 60 s (proste), 180 s (złożone), identyczne S/A. Nieukończenie nie oznacza braku oceny Mental Demand; nie przypisywać brakującej ocenie zera. Awaria, limit, dobrowolne przerwanie i brak odpowiedzi mają odrębne kody. Ocena użyteczności nie wchodzi do protokołu podstawowego.

### Plan analizy

LMM: efekty stałe A, złożoność, A × złożoność, okres (kategoria 1–4), sekwencja Williamsa, doświadczenie i dwa sumowo kodowane kontrasty scenariuszy wewnątrz poziomu złożoności. Cztery scenariusze stanowią ustalony zestaw, bez losowego efektu scenariusza i bez uogólniania na populację scenariuszy. Losowy wyraz wolny i niezależne losowe nachylenie A dla uczestnika. Przy kodowaniu A i złożoności 0/1 H1 = beta_A + beta_AC/2, H2 = beta_AC. Przed akwizycją zweryfikować pełny rząd i krzyżowanie scenariuszy z wariantem; nie dublować okresu i numeru próby; usunąć predyktor doświadczenia wyłącznie przy braku zmienności. Przy osobliwości lub braku zbieżności uprościć do losowego interceptu uczestnika, niezależnie od efektu. Jeśli nadal brak identyfikowalności, raportować to oraz prosty kontrast D na kompletnych uczestnikach jako analizę ograniczoną. REML i przedziały z korektą Satterthwaite'a lub jawnie opisaną alternatywą z bootstrapem uczestników z zachowaniem bloków przydziału. H1: dwustronne alfa 0,05, 95% CI; H2: nominalne 95% CI bez deklaracji odrębnego potwierdzenia. Interpretować CI względem zera i ±5 pkt; brak istotności nie dowodzi równoważności.

Analizować wszystkie dostępne oceny z przypisanych, rozpoczętych prób; zachować rejestr wszystkich przypisanych prób, także nierozpoczętych. Nie usuwać niepowodzeń. Model główny przy MAR, wrażliwość: model porządkowy z kontrastami po standaryzacji na skali wyniku, wielokrotna imputacja brakujących ocen z przesunięciem A względem S o ±5 i ±10 pkt (obcięcie do 0–100) oraz prosty kontrast D na kompletnych uczestnikach. Raportować przyczyny i częstość braków. Ukończenie i błędy: liczniki, mianowniki i niepewność z uwzględnieniem zależności wewnątrz uczestnika; czas ekspozycji i czas do celu oddzielnie. Czas wśród sukcesów jest opisem warunkowym, nie samodzielnym dowodem korzyści.

### Pilotaż i planowanie liczebności

[Kalibracja T04](protocol/T04_calibration.md) jest kanonicznym źródłem decyzji o precyzji i liczebności; [kwalifikacja T04](protocol/T04_qualification.md) zawiera kryteria pilotażu, regułę aktualizacji limitów, progi techniczne i plan danych. Decyzja 2026-12-20: stałe N=60 rekrutowanych (7 pełnych bloków i zrównoważony blok czterech, 240 planowanych prób), odrębny pilotaż N=20 (80 planowanych prób). 48 kompletnych stanowi wyłącznie historyczny scenariusz 20% utraty osób; zachować niekompletne dane. Robocza różnica praktyczna 5 pkt i historyczny cel połowy 95% CI ≤5 pkt w co najmniej 90% powtórzeń stanowią odniesienie interpretacyjne, bez gwarancji. Bez dalszej optymalizacji N, zastępowania braków lub adaptacyjnego zatrzymywania. Pilotaż ocenia wykonalność i jakość pomiaru, nie wyznacza N. Badania z uczestnikami wymagają odrębnych zgód; protokół niezamrożony.

## T03. Reprodukcja techniczna

Referencyjna maszyna stanów: [protocol/simulator.py](protocol/simulator.py). Cztery syntetyczne scenariusze obejmują po dwa warianty na poziom złożoności; w każdym wariancie S i A dostępne są te same kontrolki i przejścia stanów. Różni się jedynie pole highlight. Funkcja allocation(index) zwraca jedną z ośmiu zrównoważonych kombinacji kolejności i rotacji scenariuszy. Funkcja replay przyjmuje jawne względne czasy w milisekundach, odtwarza stan od początku, rozróżnia sukces, limit czasu, awarię i rezygnację oraz zwraca czas ekspozycji i czas do celu osobno. Zakazane działanie alarm jest rejestrowane jako błąd krytyczny.

Z katalogu głównego repozytorium uruchomić:

```sh
python -m unittest discover -s manuscripts/MSC-AAL-P02/tests -v
```

Testy są również włączone do głównego zestawu przez tests/test_msc_aal_p02.py (python -m unittest discover -s tests -v). Funkcja presentation udostępnia stan kontrolek i wyróżnienie przed pierwszym działaniem; replay zwraca initial_view i final_view. Testy sprawdzają częściowe wykonanie, niechronologiczne zdarzenia oraz równoważność stanów i kontrolek, wyróżnienie kontekstowe, deterministyczność, błędy, reset, niepoprawne dane i kontrbalansowanie. Nie wymagają pakietów zewnętrznych. Wszystkie czasy i zdarzenia są syntetyczne. Prototyp nie ma GUI, nie realizuje pomiaru NASA-TLX i nie steruje urządzeniami; zgodność geometrii graficznej oraz równoważność psychometryczna wymagają dalszej walidacji. Przydział ośmiu slotów jest wzorcem technicznym, nie ustaloną liczebnością próby. Generator allocation_schedule(n, seed) tworzy plan slotów w pełnych i zrównoważonych częściowych blokach; przed akwizycją zachować oddzielne ziarna i wygenerowane plany kohort, zapewnić ukrycie przydziału oraz odebrać implementację sesji. Generator nie jest systemem rekrutacji.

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

### Techniczna sesja syntetyczna (2026-12-14)

Dodano [session.py](protocol/session.py) wykorzystujący generator przydziału, Trial i Journal, z czterema próbami, przerwą 30 s, oceną co 5 pkt lub brakiem, utrwalonym planem oraz raportem prób nierozpoczętych i odzyskanych. [Dowody i ograniczenia](protocol/T04_qualification.md#7-techniczny-mechanizm-sesji-2026-12-14): 8/8 nowych testów lokalnych PASS, bez GUI sesyjnego, bez rzeczywistych uczestników. Nie zastępuje kwalifikacji stanowiska, zatwierdzenia danych i zgód.

### Integracja sesji z panelem technicznym (2026-12-14)

[Session i Panel](protocol/T04_qualification.md#8-integracja-sesji-z-gui-2026-12-14) współdzielą istniejący interfejs i akwizycję. Cztery próby, minimalne przerwy, ocena co 5 pkt, brak oceny i obsługa zakończenia sesji. 6/6 nowych testów integracyjnych GUI PASS lokalnie pod Xvfb na zegarze testowym. Bez danych uczestników; pozostałe warunki dopuszczenia pilotażu niezmienione.
