# MSC-ADHD-P09: Selektywna utrata danych a zgodność pomiaru czasu powrotu do celu: analiza syntetyczna

**Program:** `arc-neuro` · **obszar:** `psychometrics` · **rodzaj:** `IDEA` · **etap źródłowy:** `DEFER`.

## Projekt badania

**Przedmiot:** Selektywna utrata danych a zgodność pomiaru czasu powrotu do celu: analiza syntetyczna.

- **Proponowany wynik główny:** różnica median bezwzględnych rozbieżności dwóch pomiarów T_rec między kontekstami (ms), zgodnie z T02 poniżej.
- **Zakres i odrębność:** audyt T01 GO dokumentacyjne, z ograniczeniami opisanymi w ROADMAP.md.
- **Metodologia:** propozycja T02 poniżej; bez zamrożenia protokołu, potwierdzenia sprzętu i wyników.
- **Powiązane MSC:** `MSC-ADHD-P01`, `MSC-ADHD-P04`.

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-regulation-mobile`** (`APP-ARC-02`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; repozytorium istnieje; prototyp inżynierski, participant readiness false. Budowa i kwalifikacja urządzeń niepotwierdzone.

## Biblioteki

- **`lib-adapt`**: istniejąca biblioteka JVM, eksperymentalne API 0.1.0; zależność zadeklarowana w Gradle aplikacji, wykonanie i zgodność wyników niepotwierdzone.
- **`lib-events`**: istniejąca biblioteka Python, eksperymentalne API 0.1.0; możliwa walidacja offline, integracja z aplikacją niepotwierdzona.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Istnienie repozytoriów i zadeklarowane interfejsy nie są dowodem działającej integracji ani gotowości badawczej. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

## T02. Specyfikacja pomiaru i plan analizy

Wersja robocza 0.2.1, 2026-12-02. Właściciel naukowy: Mateusz Pomianek. Dokument jest propozycją metodologiczną, nie zamrożonym protokołem. Dowody i ograniczenia nowości: [ROADMAP.md](ROADMAP.md). Formalny skrót: [study.yaml](study.yaml); opis do manuskryptu: [main.tex](main.tex).

### Projekt i operacjonalizacja

Pytanie H1 pozostaje zgodne z manuskryptem: czy bezwzględna rozbieżność dwóch pomiarów czasu recovery jest większa w kontekście mobilnym z rozproszeniami niż w kontrolowanym? W obu warunkach A i B to te same dwa urządzenia lub tory pomiarowe, mierzące ten sam epizod i tę samą operacyjnie zdefiniowaną wielkość, a nie dwie oddzielne odpowiedzi uczestnika. Kontekst C=0: kontrolowana pozycja i oświetlenie, C=1: warunek mobilny z rozproszeniami; w T04 zdefiniować fizyczne warunki bez utożsamiania mobilności z samym typem sprzętu. Planowane dwa warunki u tych samych uczestników, z równoważoną kolejnością sesji i porównywalną liczbą zaplanowanych okazji, regułą zadania i obciążeniem. Nie interpretować kontrastu jako izolowanego efektu rozproszeń. Populacja, N, urządzenia, wersje i liczba prób do kwalifikacji T04; nie przesądzać ich na podstawie symulacji.

Zgodnie z [kontraktem P01](../MSC-ADHD-P01/contracts/docs/telemetry_specification.md), T_rec = t_entry - t_monitor, w ms, gdzie t_monitor oznacza początek RECOVERY_MONITORING, t_entry pierwsze wejście w sekwencję spełniającą kryterium stabilnego powrotu, retrospektywnie potwierdzone. Czas potwierdzenia zapisywać oddzielnie. Wspólna definicja cech, referencji właściwej regule zadania, progu i liczby wymaganych aktualizacji; nie mieszać wejścia z potwierdzeniem ani T_rec z T_total. Oba tory stosują tę samą zamrożoną regułę, niekoniecznie te same dane wejściowe. W T03 można wykorzystać wyłącznie syntetyczne parametry P01 (aktualizacja 1000 ms, 20 obserwacji/20000 ms, trzy aktualizacje stabilności); nie są to zatwierdzone parametry badania. W rzeczywistym pomiarze wyrównać okno obserwacji i możliwość potwierdzenia wejścia przed jego końcem; nie dopuścić look-ahead poza wspólnym horyzontem. Dla T03 roboczy wspólny horyzont H=20000 ms od monitorowania, wspólne końce aktualizacji 1000, 2000, ..., 20000 ms, trzy kolejne kwalifikujące aktualizacje (2000 ms między pierwszą i ostatnią); najpóźniejsze potwierdzalne wejście 18000 ms. Nie przedłużać horyzontu w jednym torze. Perturbacje częstotliwości próbkowania rekonstruują wynik na wspólnej siatce. Jeżeli zmienia się kadencja oceny lub czas stabilności, oznaczyć odrębny eksperyment zmiany definicji, nie błąd zegara.

Identyfikator pary: uczestnik, sesja, epizod, kontekst; przypisanie obu torów jeden do jednego przed analizą, nie przez dopasowanie najbliższego wyniku. Monotoniczne zegary mapowane do wspólnej skali z niezależnych kotwic; kalibracja i walidacja na rozłącznych kotwicach. Nie korygować przesunięć na podstawie analizowanych czasów recovery. Odczyt zegara aplikacji nie dowodzi fizycznej dokładności. T03 bada model offsetu, dryfu, jitteru i luk; T04 kwalifikuje fizyczne tory. EEG i zachowanie nie są automatycznie wymiennymi konstruktami. Niezależna referencja zdarzeń potrzebna do oceny trafności, nie do obliczenia samej zgodności A/B.

### Estymand i analiza

Dla ważnej pary dwóch obserwowanych czasów w epizodzie j uczestnika i i kontekście c: d_ijc = T_B - T_A, a_ijc = |d_ijc|. Znaki zawsze B minus A. Populacja analityczna kontrastu obejmuje uczestników z co najmniej jedną ważną parą obserwowanych czasów w obu kontekstach. W każdym kontekście każdemu takiemu uczestnikowi przypisuje się równą masę, a jego ważnym parom równą część tej masy. Mediana M_c to najmniejsze a, dla którego ważona dystrybuanta osiąga 0,5. Estymand główny: D = M_1 - M_0 (ms), warunkowy względem wspólnej populacji z obserwowanymi ważnymi parami, a nie wszystkich epizodów ani pełnej populacji klinicznej. H1: D > 0. Estymator wprost z ważonych median; nie zastępować różnicą median czasów A i B ani medianą indywidualnych kontrastów.

Przedział ufności 95% metodą percentylową bootstrapu uczestników (5000 replikacji, ziarno 20261202 jako ustawienie reprodukowalności); losować całe bloki uczestnika z obu kontekstów, wielokrotne wylosowanie liczyć jako osobne bloki. Raportować liczbę osób, par, replikacji nieestymowalnych i ograniczenia przy małej próbie; przy mniej niż dwóch osobach w populacji analitycznej nie raportować CI ani rozstrzygnięcia H1. Jeśli rozkład bootstrapowy D jest stały, raportować degenerację i nie wydawać rozstrzygnięcia H1 ani stabilności; również przy niestałym rozkładzie zerowa szerokość CI95 blokuje H1, a zerowa szerokość CI90 blokuje stabilność; T03 oceni zachowanie w małych i dyskretnych próbach, T04 ustali wymaganą liczebność oraz potwierdzi przydatność CI przed badaniem. H1 uzyskuje wsparcie, gdy dolna granica dwustronnego 95% CI D jest dodatnia; w przeciwnym razie brak rozstrzygającego wsparcia, a nie dowód braku efektu. Analizy dodatkowe opisowe, bez kolejnych testów potwierdzających. Analiza wrażliwości: nieważone pary (inny rozkład docelowy), osobno czas potwierdzenia, wspólny podzbiór o wysokiej jakości określonej przed analizą, straty par i wrażliwość na kolejność sesji.

W każdym kontekście raportować także średnią podpisaną różnicę d (obciążenie kierunkowe), medianę a, empiryczne kwantyle 2,5% i 97,5% d jako nieparametryczne granice zgodności oraz wykres różnicy względem średniej obu czasów (Bland–Altman). Te same wagi i bootstrap blokowy dla średniej i kwantyli; wszystkie kwantyle definiuje odwrotność ważonej dystrybuanty empirycznej (najmniejsza wartość z dystrybuantą co najmniej p). Kwantyle opisują rozkład par w tej populacji, nie CI średniej. Sprawdzić zależność rozbieżności od wielkości czasu. Korelacja nie jest miarą wymienności. Dodatkowo pokazać wyniki wszystkich dostępnych ważnych par w każdym kontekście, jasno odróżniając tę populację od głównego kontrastu.

### Robocza tolerancja i reguły decyzji

Dla T03 przyjąć kandydacki margines bezwzględny e=500 ms (połowa syntetycznej aktualizacji P01 1000 ms) oraz kandydacki margines zmiany mediany m=250 ms (połowa e). To budżety projektowe do testów, nie wartości kliniczne ani zwalidowane progi. Ustalenie tolerancji dla właściwego badania wymaga uzasadnienia wobec zamrożonej rozdzielczości i skutków błędu dla decyzji pomiarowej, przed akwizycją danych wynikowych; nie przyjmować automatycznie 1000 ms jako fizycznej kadencji P01. W T03 sprawdzić wrażliwość dla e=250/500/1000 ms oraz m=125/250/500 ms.

Operacyjna zgodność w kontekście: P(a <= e) co najmniej 0,95 w populacji ważnych obserwowanych par. Estymator p_hat to średnia udziałów zgodnych par u n niezależnych uczestników wspólnej populacji (każdy udział w [0,1]); zachowuje równe wagi, a granica e jest włączona. Dla n >= 2 użyć konserwatywnego 95% CI Hoeffdinga: [max(0,p_hat-r), min(1,p_hat+r)], r=sqrt(log(40)/(2*n)). Założenie: niezależne, reprezentatywnie dobrane bloki uczestników z docelowej populacji warunkowej; bez tego brak inferencji. Bootstrap udziału może być tylko opisowy. Dolna granica, nie sam p_hat, musi wynosić co najmniej 0,95 w obu kontekstach; przy wszystkich sukcesach granica nadal jest niższa od 1. Stabilność czasów w ważnych parach: niedegenerujący się 90% CI D w całości wewnątrz (-m,m), absolutna zgodność w obu kontekstach oraz spełnienie roboczych kryteriów dostępności i zgodności klasyfikacji poniżej. Nie jest to dowód wymienności całych systemów; jej rozstrzygnięcie odroczono do kwalifikacji T04. Kryteria te opisują różne aspekty od H1; brak rozstrzygnięcia H1 nie dowodzi stabilności. Przed badaniem zatwierdzić marginesy, kryteria dostępności i liczebność na podstawie kalibracji oraz precyzji; do tego czasu żadnej deklaracji niezmienniczości. To nie jest psychometryczna inwariancja modelu latentnego.

### Braki, jakość i mianowniki

Dla każdej zaplanowanej okazji rejestrować odrębnie: niewykonana, wykonana lecz niekwalifikowana, kwalifikowany epizod, status obu urządzeń (obserwowany ważny czas, prawidłowe cenzorowanie, nieważny/brak, przerwanie bezpieczeństwa). Pełny ważny wspólny horyzont bez potwierdzonego powrotu to cenzorowanie; luka mogąca ukryć wcześniejszy powrót, błędna synchronizacja, duplikat, niezgodna wersja reguły lub utrata telemetrii to brak/nieważność, nie cenzorowanie. STOP przed ustaleniem wyniku nie jest zwykłym brakiem MAR ani automatycznym niepowodzeniem; raportować odrębnie. STOP zapisywać jako niezależną flagę także po ważnym obserwowanym powrocie, którego nie unieważnia sam późniejszy STOP. Nie podstawiać horyzontu za cenzorowany czas.

W obu kontekstach podać liczbę osób i okazji, kwalifikowanych epizodów, wszystkie kombinacje statusów A/B, odsetek jednostronnego i obustronnego braku, udział par z dwoma ważnymi statusami (obserwowane lub prawidłowo cenzorowane), udział par z dwoma obserwowanymi czasami i liczbę osób wyłączonych z głównego kontrastu. Dodatkowo rozbieżność klasyfikacji powrotu/cenzorowania przy wspólnym horyzoncie wśród par z ważnymi statusami. Nie traktować niewykonanych okazji jako braków urządzenia. Kandydackie bramki opisowe, osobno w każdym kontekście: dostępność dwóch ważnych statusów co najmniej 90% kwalifikowanych epizodów i rozbieżność obserwowany/cenzorowany najwyżej 5% par z dwoma ważnymi statusami. Przy zerowym mianowniku bramka nieocenialna i nie jest spełniona. Nie mylić dostępności z odsetkiem odzyskania. Przed badaniem zatwierdzić progi, reguły niepewności i sposób oceny pełnej wymienności. Gdy brak ważnych par lub wspólnej populacji, D nieestymowalne. Nie imputować czasów ani zakładać MAR w analizie głównej. Selektywne braki ograniczają zakres wniosków; w T03 perturbacje i jawny scenariusz selekcji, w T05 analiza wrażliwości względem rozkładu brakujących par, bez deklaracji identyfikacji pełnego efektu.

T03 ma testować deterministyczne parowanie i wagi, znany efekt kontekstu i przypadek zerowy, odrębne marginesy, offset/dryf/jitter, zmianę częstotliwości aktualizacji, luki, cenzorowanie i braki jednostronne oraz brak wspólnej populacji. Dodać przypadki wszystkich zgodnych par (CI Hoeffdinga nie może być [1,1]), granicy tolerancji, małego n, zdegenerowanego bootstrapu D, bramki rozbieżności statusów i STOP po powrocie. Wyłącznie syntetyczne dane. T04: fizyczna kwalifikacja obu torów, zamrożenie progów, protokół i wymagane zgody z [#45](https://github.com/MatPomGit/arc-neuro/issues/45). T05: analiza po właściwej bramce. Nie uruchamiać rekrutacji, pomiarów ani publikacji. P04 pozostaje UNAVAILABLE; nie deklarować samodzielności publikacji bez rozstrzygnięcia nakładania zakresów.

## T03: syntetyczny replay (0.1.1)

Kod: [analysis/replay.py](analysis/replay.py), [konfiguracja](analysis/replay_config.json), [testy](tests/synthetic/test_replay.py). Uruchom z katalogu repozytorium (Python >=3.10, biblioteka standardowa):

```sh
python -m unittest discover -s manuscripts/MSC-ADHD-P09/tests/synthetic -v
python manuscripts/MSC-ADHD-P09/analysis/replay.py > /tmp/p09-replay.json
```

Replay importuje parametry przykładowego kontraktu P01 z jego pliku JSON, sprawdza ich zgodność z T02 i zwraca SHA-256 źródła. Nie implementuje ponownie sterownika gry ani walidatora S02; wejściem jest syntetyczna trajektoria już obliczonego q. Kod referencyjny S02 nie był dostępny pod ścieżką opisaną w manuskrypcie; zgodność z pełnym schematem zdarzeń nie jest potwierdzona. Dwa tory obserwują tę samą trajektorię; scenariusz opóźnienia symuluje błąd pomiaru B, nie zmianę zachowania. Rekonstrukcja stosuje ostatnią próbkę w budżecie wieku na wspólnej siatce, bez look-ahead; fizyczny czas próbki jest syntetycznym oracle, niedostępnym jako taki w rzeczywistym urządzeniu; kotwice kalibracyjne i kontrolne są rozłączne. Budżet wieku próbki 350 ms i pozostałość synchronizacji 100 ms to wyłącznie kandydackie ustawienia symulacji. Model zegara jest afiniczny, nie dowodzi fizycznej dokładności.

Raport JSON zawiera pełne mianowniki, statusy, kontrast, CI, pary do wykresu zgodności, wrażliwość e oraz m (m wyłącznie warunek CI, nie pełna bramka), flagi zerowej szerokości CI95/CI90 i jawne nierozstrzygnięcie przy degeneracji. Adapter syntetyczny odrzuca czasy poza wspólną siatką, niezgodne potwierdzenia i STOP bez flagi. Zestaw 13 scenariuszy jest techniczny, nie jest dowodem trafności, mocy ani liczebności badania. Parametry i wyniki nie są progami empirycznymi. Dowody wykonania E2 i E4: [T03_REPLAY.md](results/T03_REPLAY.md). Bez danych uczestników.

## T04: wykonalność

[Raport wykonalności i protokół kwalifikacji](results/T04_FEASIBILITY.md). Odczytano aktualne źródła trzech komponentów; potwierdzono deklarację zależności lib-adapt, nie wykonanie na urządzeniu. ST-07, niezależna referencja, fizyczne bramki i zgody pozostają niepotwierdzone. Raport dokumentacyjny nie jest zgodą na pomiar ani nie odblokowuje T05. Obliczenie n>=738 dla konserwatywnej bramki Hoeffdinga przy wszystkich sukcesach jest ograniczeniem wykonalności, nie docelowym N. H1 i plan T02 bez zmian.

### Rozszerzenie syntetyczne: pełny ślad a kompletne pary

[selection_bounds.py](analysis/selection_bounds.py) oraz [wyniki](results/selection-bounds.json): cztery skończone przykłady, analiza ważąca cały hipotetyczny zbiór potencjalnie obserwowanych epizodów i granice monotonicznych kwantyli/udziałów. Sytuacja nie obejmuje prawidłowo cenzorowanych epizodów; nie zastępuje estymandu T02. W osobnej kwalifikacji technicznej binarny sukces całego z góry zdefiniowanego niezależnego bloku może mieć jednostronną dokładną granicę 95% po 59/59 sukcesach. To ilustracja innej jednostki i estymandu, nie zamrożony protokół ani zalecenie doboru ludzi.

Dalsza enumeracja 0.3.0: wszystkie odrębne konfiguracje \(d=0..25\), \(m=0..5\) i liczba zamaskowanych rozbieżności \(x\) z zakresu dopuszczalnego. 476 przypadków, nie losowa próba z populacji; wszystkie wartości prawdy w granicach. Dla dostępności ≥90%: 148 konfiguracji, 2 ukrycia i 1 zawyżenie mediany, 4 pozorne przekroczenia punktowej zgodności. Nie przyjmować tych proporcji jako rzeczywistej częstości błędów.
