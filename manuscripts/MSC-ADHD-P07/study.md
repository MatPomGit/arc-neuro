# MSC-ADHD-P07 — Indywidualny dobór strategii regulacji i skuteczność w kontekście

**Program:** `arc-neuro` · **obszar:** `ndd` · **rodzaj:** `IDEA` · **etap źródłowy:** `DEFER`.

## Projekt badania

Prospektywny projekt mikrorandomizowany (MRT), właściciel naukowy Mateusz Pomianek. H1 pozostaje hipotezą roboczą z main.tex: większy efekt podpowiedzi zmiany działania w kontekście naprawialnym. Szczegóły estymandu i analizy: [manuskrypt](main.tex); [formalny plan](study.yaml). Populacja, liczebność i kryterium powrotu wymagają kwalifikacji przed badaniem. Odrębność: [T01](ROADMAP.md).

| Pole | Definicja proponowana, niezwalidowana |
| --- | --- |
| I | Dostępność epizodu przed alokacją: kwalifikowany błąd, obie strategie możliwe, brak trwającego okna i przerwania bezpieczeństwa. |
| C=1 | Przed alokacją istnieje możliwość zgodna z regułami zadania naprawy skutku błędu. |
| C=0 | Skutek błędu nieodwracalny; dalsze działanie do wspólnego celu nadal możliwe. |
| A=1 | Podpowiedź wskazująca zmianę następnego działania, nie wymuszenie naprawy. |
| A=0 | Podpowiedź krótkiej pauzy; bez instrukcji zmiany działania. |
| p | Proponowana niezależna randomizacja Bernoulliego 0,5 w każdym dostępnym epizodzie; zapis faktycznego p. |
| t0 | Chwila alokacji, wspólny początek dla obu ramion; taki sam czas prezentacji podpowiedzi i blokady odpowiedzi. |
| Y | 1: kwalifikowany powrót w 30 s; 0: ważne kompletne okno bez powrotu; brak pomiaru tylko przy dobrze zdefiniowanym wyniku; TRUNCATED, gdy wykonanie uniemożliwione (T04). |

Kandydat kryterium powrotu: trzy kolejne poprawne działania zgodne z regułą docelową w identycznym zadaniu oceny. Oba ramiona mają taką samą liczbę i dostępność okazji odpowiedzi; naprawa skutku nie jest warunkiem sukcesu. Proponowany wspólny czas podpowiedzi i blokady: 5 s; pozostałe 25 s na ocenę w obu ramionach. Okazje oceny mają wspólny harmonogram po 5 s i do 30 s włącznie; błąd lub brak odpowiedzi resetuje sekwencję, luka techniczna bez uprzednio udokumentowanego sukcesu oznacza niepełną obserwację. Szczegóły harmonogramu i progi wymagają kalibracji. Podpowiedzi należy wyrównać co do czasu, obciążenia i informacji o regule; kontrast dotyczy pakietów podpowiedzi, nie izolowanego mechanizmu emocjonalnego. Nie randomizować ponownie przed końcem 30 s i zakończeniem ewentualnej przerwy bezpieczeństwa. Nie usuwać epizodów według wykonania strategii lub wielkości późniejszego zakłócenia.

Główny estymand: theta = Delta_1 - Delta_0, różnica efektów przydziału na skali prawdopodobieństwa między C=1 i C=0, w populacji dostępnych epizodów przy historii generowanej przez referencyjny MRT. H1 przewiduje theta > 0 i Delta_1 > 0; główny kontrast theta, Delta_1 wspierający. Pełną H1 wspierają oba dolne końce dwustronnych 95% CI powyżej zera (reguła koniunkcji). Efekt kontekstu nie jest efektem jego manipulacji. Horyzont i harmonogram okazji ustala się przed badaniem; cel to iloraz oczekiwanej sumy efektów i oczekiwanej liczby dostępnych epizodów w stracie. Brak wsparcia oznacza nieestymowalność.

Rejestrować pseudonim, sesję, kolejność i czas epizodu, historię przed alokacją, dostępność z powodem, C, A, p, faktyczne dostarczenie i wykonanie, wynik, status pomiaru, powód przerwania. Rozdzielić brak wyniku, brak powrotu, bezpieczeństwo oraz odstępstwo od przydziału. Szczegółowa analiza w main.tex; nie traktować predykcji, wyboru własnego ani przyjęcia podpowiedzi jako efektu randomizacji.

T03 ma ocenić syntetycznie błąd, pokrycie CI, moc reguły H1, scenariusze zerowe (także tylko jeden dodatni składnik H1), selekcję, carryover, MAR/MNAR, heterogeniczność i wartość polityk; raportować MCSE oraz odsetki nieestymowalnych replikacji; nie ustala skuteczności klinicznej ani nie uruchamia badania. Powiązanie: MSC-ADHD-P01 (pomiar recovery niezweryfikowany); wspólna próba nie stanowi replikacji.

## T04: protokół warunkowy i raport wykonalności (2026-12-02)

**Stan:** propozycja dokumentacyjna, nie zatwierdzony protokół. T03 potwierdza reprodukowalność symulatora, nie liczebność, tolerancję zadania ani pomiar. Właściciel naukowy: Mateusz Pomianek. Rekrutacja, kontakt, pilotaż i akwizycja: NO-GO do zamknięcia [wspólnej bramki #45](https://github.com/MatPomGit/arc-neuro/issues/45) oraz poniższych bramek właściwych P07.

### Populacja i kwalifikacja

Kandydat: osoby pełnoletnie z ADHD potwierdzonym zgodnie z przyszłą zatwierdzoną procedurą kwalifikacji (np. udokumentowane rozpoznanie przez uprawnionego specjalistę, bez kopiowania dokumentacji medycznej do repozytorium). Wymagania: dobrowolna świadoma zgoda, rozumienie instrukcji po polsku, możliwość wykonania zadania z odpowiednimi dostosowaniami. Niezdolność do samodzielnej zgody w tym wariancie, bieżący stan uniemożliwiający bezpieczny udział lub brak możliwości wykonania zadania po dostosowaniu oznaczają niekwalifikowanie, bez automatycznych wykluczeń na podstawie współwystępujących diagnoz. Kwalifikację bezpieczeństwa przeprowadzi wyznaczona kompetentna osoba na podstawie zatwierdzonych kryteriów; nie jest to diagnostyka przez aplikację. Nie zmieniać farmakoterapii na potrzeby badania; minimalny niezbędny zakres informacji o leczeniu i innych potencjalnych moderatorach wymaga uzasadnienia i zgody. Nie włączać nieletnich w tym wariancie; ich ewentualny udział wymaga odrębnego projektu, zgód opiekunów i assent stosownie do decyzji instytucjonalnej. Grupa bez ADHD nie jest potrzebna do H1; jej dodanie wymaga osobnego uzasadnienia i zatwierdzenia.

### Sesja i rejestr zdarzeń

Proponuje się dwie sesje po 20 zaplanowanych okazji, T=40, z przerwą między sesjami oraz dowolnymi dodatkowymi przerwami na życzenie. Kandydat: osobne dni, odstęp 1–7 dni, do 45 min na sesję wraz z instruktażem, przerwami i debriefingiem; nie wymuszać realizacji wszystkich okazji. Ostateczne odstępy, obciążenie i liczba prób wymagają kalibracji. Instruktaż i niezależny blok ćwiczeń nie wchodzą do wyniku. Nie wywoływać błędów przez zawstydzanie, oszustwo, karę, presję społeczną ani celowe nasilanie objawów.

Zadanie ekranowe z jasno określoną wspólną regułą docelową: w planowanej okazji uczestnik wykonuje próbę, a oprogramowanie rozpoznaje kwalifikowany błąd na podstawie uprzednio ustalonej reguły. Kontekst C=1 umożliwia cofnięcie skutku błędu, C=0 nie; w obu przypadkach wspólna próba oceny pozostaje identyczna i osiągalna. Kolejność kontekstów ustalić przed sesją w zrównoważonych blokach (roboczo 10 okazji każdego kontekstu na sesję); nie zakładać równej liczby faktycznych epizodów. Kontekst i I rejestrować przed A. Jeżeli nie ma błędu, jedna z podpowiedzi jest niewykonalna, trwa okno pomiarowe albo przerwa, zapisać I=0 oraz przyczynę, bez losowania. Każda zaplanowana okazja ma unikalny identyfikator; niewykonane okazje oznaczyć osobno, nie imputować I ani wyniku. Rejestr musi umożliwiać ocenę wpływu rezygnacji na rozkład dostępności.

Przy I=1 lokalny generator losowy przydziela A z p=0,5, zapisuje przydział i czas atomowo, przed prezentacją. Kandydackie komunikaty do kalibracji: A=0 „Zatrzymaj się na chwilę. Przygotuj się do kolejnej próby.”; A=1 „Zmień sposób następnego działania. Przygotuj się do kolejnej próby.” Wspólna reguła zadania widoczna jednakowo; komunikaty nie zdradzają poprawnej odpowiedzi. Nie wymuszać wykonania strategii. Wspólna blokada odpowiedzi 5 s; po niej identyczny harmonogram oceny (kandydat: pięć 5-sekundowych okazji kończących się w t0+10, 15, 20, 25, 30 s). Ocenić trzy kolejne poprawne odpowiedzi zarejestrowane w terminie; błędna lub nieudzielona odpowiedź resetuje licznik. Po sukcesie zachować pełny rejestr bezpieczeństwa do końca okna; nie przedłużać okna ani nie randomizować wcześniej. Zegary monotoniczne i znaczniki dostarczenia, odpowiedzi i zatrzymania; rozbieżności techniczne oznaczać, nie odtwarzać fikcyjnych czasów. Po sesji neutralny debriefing, kontrola samopoczucia i informacja o kontakcie do zespołu. Nie przekazywać indywidualnej interpretacji klinicznej.

### Bezpieczeństwo i zdarzenia po przydziale

Uczestnik może zatrzymać zadanie bez podania przyczyny i bez negatywnych konsekwencji. Kandydacki przycisk STOP i sygnał słowny muszą zatrzymać prezentację, losowania i odpowiedzi. Na każdą prośbę o przerwę, wyraźny dyskomfort, utratę zdolności rozumienia instrukcji lub nieprawidłowość techniczną reaguje prowadzący: przerwanie bodźców, bezpieczna przerwa, ocena przez kompetentną osobę, odnotowanie minimalnych danych. Nie wznawiać bez dobrowolnej zgody i potwierdzenia bezpieczeństwa; przy poważnych objawach zakończyć sesję i postępować zgodnie z zatwierdzoną procedurą pomocy, w razie nagłego zagrożenia wezwać odpowiednie służby. Nie ustalać diagnozy ani leczenia w badaniu. Kandydacki monitoring: krótka dobrowolna samoocena dyskomfortu przed sesją, między blokami i po sesji (0–10); prośba o stop ma pierwszeństwo, nie stosować progu jako automatycznego pozwolenia na kontynuację. Progi i eskalację zatwierdzi osoba odpowiedzialna za bezpieczeństwo i właściwa instytucja.

Klasyfikacja po randomizacji: sukces udokumentowany przed zatrzymaniem pozostaje Y=1 dla głównego wyniku behawioralnego, ale zdarzenie bezpieczeństwa jest zawsze raportowane osobno; kompletne ważne okno bez sukcesu to Y=0. Awaria pomiaru bez rozpoznanego sukcesu to brak dobrze zdefiniowanego wyniku tylko wtedy, gdy zadanie i możliwość powrotu faktycznie pozostawały zachowane. Gdy zatrzymanie uniemożliwia dalsze wykonanie zadania, oznaczyć TRUNCATED, a nie zwykły brak MAR lub niepowodzenie głównego wyniku. Nie warunkować analizy na osobach, które tolerowały interwencję. Dla tej sytuacji proponuje się odrębny pomocniczy kompozyt sukcesu bez przerwania bezpieczeństwa do 30 s: 1 dla udokumentowanego powrotu bez przerwania, 0 dla przerwania bezpieczeństwa niezależnie od sukcesu lub pełnego okna bez sukcesu, brak dla nieustalonego wyniku/statusu bezpieczeństwa. Jest to inny estymand niż H1; nie zastępuje jej bez odrębnej rewizji, symulacji i zatwierdzenia przed badaniem. Jeżeli ryzyko TRUNCATED nie jest rozwiązane dla głównego estymandu, bramka badania pozostaje NO-GO. Nie stosować do TRUNCATED automatycznej imputacji MAR ani estymacji efektu w wyselekcjonowanych obserwacjach. Raportować przerwania, dyskomfort i rezygnację według C,A z mianownikami i niepewnością, bez twierdzeń o bezpieczeństwie z małej próby.

### Zgoda, role i dane

Przed kontaktem z ludźmi zatwierdzić informację i formularz zgody w zrozumiałym języku: cel, losowy przydział, czynności, czas, ryzyko dyskomfortu, brak obietnicy terapii, dobrowolność, wycofanie, kontakt, zasady wynagrodzenia jeśli dotyczy, wykorzystanie danych i ograniczenia usunięcia po nieodwracalnej anonimizacji. Nie utożsamiać zgody na udział z podstawą przetwarzania danych. Wyznaczyć kierownika badania, prowadzącego, odpowiedzialnego za bezpieczeństwo, administratora danych i uprawnionych analityków; przypisania personalne poza właścicielem naukowym pozostają niezatwierdzone. Unikać zależności oceniający–student i przymusu; ewentualne korzyści nie zależą od ukończenia wszystkich prób.

Minimalny zakres: pseudonim, niezbędne dane kwalifikacyjne, sesja, numer i czas względny okazji, C,I,A,p, wersja zadania, wykonanie, wynik i status jakości/bezpieczeństwa. Nie zbierać EEG, wideo, dźwięku ani danych urządzenia niezwiązanych z wynikiem w tym wariancie. Dane kontaktowe, zgody i klucz identyfikacyjny oddzielić od danych analitycznych, z odrębnymi uprawnieniami. Szyfrowanie transmisji i przechowywania, kopie zapasowe, rejestr dostępu i incydentów, zakaz danych jednostkowych w publicznym GitHub, kontrola ryzyka ponownej identyfikacji przed udostępnieniem agregatów. Kandydacka retencja: dane kontaktowe i klucz do końca zatwierdzonego okresu wycofania po ostatniej sesji (roboczo 30 dni), pseudonimizowane dane analityczne 5 lat od zakończenia projektu; zgody według zatwierdzonych obowiązków instytucji. Terminy, sposób usuwania kopii, obsługa praw osób i podstawa prawna wymagają decyzji administratora/IOD; nie obiecywać automatycznego usunięcia danych wbrew obowiązkom prawnym. Pseudonimizacja nie oznacza anonimizacji. Punkty odniesienia: [RODO](https://eur-lex.europa.eu/eli/reg/2016/679/oj), w szczególności art. 5, 6, 9, 32, 89; [Deklaracja Helsińska WMA 2024](https://www.wma.net/policies-post/wma-declaration-of-helsinki/) jako standard odniesienia badań medycznych, bez przesądzania kwalifikacji prawnej tego projektu.

### Raport wykonalności i rejestr bramek P07

| Bramka | Wymagany dowód | Stan |
| --- | --- | --- |
| G1 naukowa | Zatwierdzona populacja, operacjonalizacja, T, N, założenia i pełna symulacja mocy/pokrycia z niepewnością; zamrożony plan | NOT_VERIFIED |
| G2 pomiar | Testy syntetyczne zdarzeń, jednakowe okazje i informacja, poprawność zegara, randomizacji, STOP, obsługi utraty danych; następnie zatwierdzony pilotaż | NOT_VERIFIED |
| G3 etyka | Decyzja właściwej komisji/instytucji o wymaganej ścieżce i faktyczne zatwierdzenie, jeśli wymagane; #45; dokumenty uczestnika | NOT_VERIFIED |
| G4 prywatność | Zatwierdzone role, podstawy art. 6 i 9, retencja, uprawnienia, ocena potrzeby DPIA i decyzja IOD/administratora | NOT_VERIFIED |
| G5 bezpieczeństwo | Wyznaczona osoba, instrukcja STOP i eskalacji, postępowanie przy TRUNCATED, procedura incydentów i zawieszenia | NOT_VERIFIED |
| G6 infrastruktura | Kwalifikacja stanowiska ST-07 lub zatwierdzonego zamiennika, wersje oprogramowania i test odtwarzania logów | NOT_VERIFIED |
| G7 pilotaż | Odrębna zgoda po G1–G6 w zakresie pilotażu, ocena tolerancji, porównywalności okazji, dostępności obu kontekstów, braków i obciążenia; decyzja o poprawkach | NOT_RUN |

Przed pilotażem dopuszcza się wyłącznie testy offline na syntetycznych zdarzeniach. Kryteria techniczne do przyjęcia: wszystkie kontrolowane przypadki poprawnie sklasyfikowane, brak nakładających się randomizacji, zgodność logów z przydziałem, brak bodźców po STOP, jawne odróżnienie niepełnego pomiaru od TRUNCATED. Przed pełnym badaniem wymagane również dowody G7, zaakceptowane progi jakości i dostępności oraz ponowna ocena mocy po kalibracji; nie wyznaczać progu na podstawie efektów w danych właściwych. Rejestr decyzji zawiera bramkę, rolę decydenta, datę, wersję protokołu, status i identyfikator dowodu w zatwierdzonym miejscu. Obecnie brak dowodów formalnych zgód; numer decyzji, daty i osoby zatwierdzające pozostają nieustalone. Nie publikować poufnych dokumentów ani identyfikatorów uczestników. Wykonalność dokumentacyjna: GO warunkowe; wykonalność empiryczna: NO-GO. T05 może analizować syntetyczne dane po odbiorze T04, nie ludzi.

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-regulation-mobile`** (`APP-ARC-02`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-regulation-mobile`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-regulation-mobile`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
