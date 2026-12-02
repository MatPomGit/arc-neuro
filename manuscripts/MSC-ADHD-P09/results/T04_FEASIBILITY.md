# T04: raport wykonalności i protokół kwalifikacji

Wersja 0.1.1, 2026-12-02. Stanowisko ST-07: NOT_VERIFIED. Właściciel naukowy: Mateusz Pomianek. Rewizja bazowa pracy: 11dd50b109435b7840997875293613551ce332a7. Zakres: wyłącznie dokumentacja i audyt źródeł. T03 GO syntetyczne, bez dowodu walidacji fizycznej. IDEA / DEFER bez zmian.

## 1. Audyt komponentów

Odczyt aktualnego main i plików na przypiętych rewizjach (02.12.2026). Nie uruchamiano kompilacji, nie pobierano artefaktów i nie zmieniano repozytoriów zależnych.

| Komponent i dowód | Stan i ograniczenie |
| --- | --- |
| [app-regulation-mobile](https://github.com/MatPomGit/app-regulation-mobile/tree/4023becd6dac1ea7c0a5413c25f171266f1c22fb), PROJECT_STATE.yaml, android/README.md, android/ARCHITECTURE.md, android/PERSISTENCE.md | Android/Kotlin, core i cztery opcjonalne warianty, techniczny reducer i dziennik SQLite. Timed Signal Gate zapisuje próby inżynierskie; bez zamrożonej referencji Rule B nie wyznacza prawidłowego recovery. Warianty nie dowodzą integracji sensorów. Budowa i walidacja urządzeń NOT_RUN według rejestru. Participant readiness false; dziennik niezaszyfrowany, bez danych uczestników i uploadu. |
| [Deklaracja zależności](https://github.com/MatPomGit/app-regulation-mobile/blob/4023becd6dac1ea7c0a5413c25f171266f1c22fb/android/app/build.gradle.kts), [repozytoria Gradle](https://github.com/MatPomGit/app-regulation-mobile/blob/4023becd6dac1ea7c0a5413c25f171266f1c22fb/android/settings.gradle.kts) | Zadeklarowano org.matpomgit:lib-adapt:0.1.0, rozwiązywanie z lokalnego repozytorium Maven. Jest to integracja na poziomie deklaracji, nie dowód zbudowania artefaktu ani zgodności wyniku z P09. Nie znaleziono deklaracji lib-events w tym module; nie wyklucza to innych ścieżek integracji. |
| [lib-adapt](https://github.com/MatPomGit/lib-adapt/tree/f35f59264a1ebadb63d6b699d3fe86c5e4476225), PROJECT_STATE.yaml, contracts/api.json | Eksperymentalna biblioteka JVM 17, monitor stabilności, API 0.1.0. Testy NOT_RUN według rejestru, brak wydania, otwarta weryfikacja praw/licencji. Sprawdzić zgodność wyniku Android/Kotlin z kontraktem Python na tych samych wejściach. |
| [lib-events](https://github.com/MatPomGit/lib-events/tree/786335535e7362626505e3dfe3a498d9ffd629ad), PROJECT_STATE.yaml, contracts/api.json | Python >=3.11, walidacja podzbioru schematu, dostarczania i tożsamości zdarzeń. Brak transportu sieciowego i wydania. Nie jest biblioteką Android ani dowodem pełnej zgodności S02. Opcjonalna walidacja offline, bez kopiowania źródeł; testy/zgodność konsumenta NOT_RUN według rejestru. |
| [T03 replay](T03_REPLAY.md), [P01 BYOD](../../MSC-ADHD-P01/contracts/docs/byod_cross_device_benchmark_protocol.md) | 11/11 testów, 13 scenariuszy, powtarzalność. Wspólny horyzont i syntetyczny oracle, nie algorytm urządzenia. P01 jest właścicielem benchmarku wykonawczego; P09 dodaje porównanie dwóch niezależnych torów tego samego epizodu. |

Nie stwierdzono zdalnie fizycznej dostępności stanowiska, konkretnego sprzętu, niezależnej referencji, zwalidowanego pomiaru recovery ani dwóch niezależnych torów. Rejestry komponentów nie zastępują aktualnych logów testów, a brak dowodu nie oznacza awarii. Nie przeprowadzano audytu wszystkich źródeł zależnych.

## 2. Minimalny projekt stanowiska (propozycja)

A: kandydacki Android core, rejestracja zdarzeń w monotonicznej skali czasu. B: niezależny tor rejestracji tych samych fizycznych bodźców/odpowiedzi i wyznaczania tego samego T_rec, np. zewnętrzny rejestrator zdarzeń. R: niezależna referencja kalibracyjna, np. znacznik optyczny/elektryczny o znanej niepewności, obserwowany przez A i B; R nie może być po prostu wynikiem A ani B. Typ, model i faktyczne wyposażenie są UNSET. Wybór zależy od możliwości obserwacji tej samej odpowiedzi bez wymuszania dwóch reakcji. Dwa urządzenia uruchamiające oddzielne zadania lub kopiujące ten sam wyliczony wynik nie są wystarczające.

Najpierw na stanowisku bez uczestników (po uzyskaniu odpowiedniej zgody i dostępu): wspólne syntetyczne wejścia zdarzeń o znanej osi czasu, identyczna reguła zadania i zamrożona definicja q, niezależna rejestracja i rekonstrukcja każdego toru. Kalibracja i walidacja osobno. Warunki kontrolowany/mobilny symulować bez narażania ludzi; oświetlenie, ustawienie, przemieszczenie i obciążenie rejestrować w protokole. Późniejsze warunki z udziałem uczestników: T02, równoważona kolejność, identyczne dwa tory w obu warunkach, ta sama obserwowana odpowiedź; zatwierdzenie odrębne.

## 3. Protokół kwalifikacji przed badaniem

Kolejność obligatoryjna. Każdy krok ma oddzielny zapis dla A i B; wspólne porównanie po przejściu indywidualnych bramek. Poniższe wartości są roboczymi ustawieniami inżynierskimi do zatwierdzenia, nie wynikami pomiarów ani kryteriami klinicznymi.

| Bramka | Wymagany dowód | Stan |
| --- | --- | --- |
| G1: identyfikacja i dostęp | Modele/wersje OS, build SHA, konfiguracja/hash, API, identyfikatory inżynierskie bez numerów seryjnych; dostęp do niezależnego R, decyzja o zakresie stanowiskowym | NOT_VERIFIED |
| G2: wykonanie | Testy JVM, Gradle core, testy lib-events jeżeli używane; przypięte lokalne artefakty i zgodność z T02 na znanych wejściach, ten sam wynik statusu/czasu; brak aktywacji participant-ready | NOT_RUN |
| G3: kalibracja każdego toru | Co najmniej 20 kotwic kalibracyjnych i 20 rozłącznych kontrolnych na tor, rozłożonych przed/po i w trakcie reprezentatywnego bloku, w każdym warunku. Zegar monotoniczny; model afiniczny w jednym clock domain; sprawdzić nieliniowość i restart, nie dopasowywać do wyników recovery. Raport offset, dryf ppm, reszty medianę/P95/maksimum, niepewność R, brakujące kotwice i kolejność. | NOT_RUN |
| G4: jakość i replay | Odtworzenie co najmniej 20 zaplanowanych syntetycznych epizodów na tor i warunek (10 obserwowanych, 5 cenzorowanych, 3 z kontrolowaną luką, 2 STOP; zachować dokładne przypadki). Warianty restartu, utraty pakietu i błędnego przypisania osobno. Kontrolowane usterki muszą dać oczekiwany status, nie zwiększać licznika zwykłych braków w próbach nominalnych. Brak duplikatów, błędnych statusów i podstawień. | NOT_RUN |
| G5: porównanie A/B i R | Te same zdarzenia i niezależne znaczniki, znane wyniki referencyjne; odrębnie błąd A–R, B–R i A–B; wspólne pary i pełne mianowniki. Nie używać oracle T03 w algorytmie rzeczywistym. | BLOCKED |
| G6: gotowość badawcza | Zamrożona definicja q/Rule B, horyzont, marginesy, N, warunki, eksport, ochrona danych, bezpieczeństwo i formalne zgody #45. | BLOCKED |

Kandydacki budżet synchronizacji: maksimum bezwzględnych reszt kontrolnych <=100 ms na tor łącznie z deklarowaną niepewnością referencji (konserwatywnie suma); bez odrębnego R wynik NOT_VERIFIED. Budżet wieku próbki 350 ms z T03 jest oddzielnym parametrem rekonstrukcji, nie gwarancją błędu czasu. Dwie reszty po 100 ms mogą dać do 200 ms różnicy względnej; nie dowodzi to dotrzymania e=500 ms, gdy dochodzi kwantyzacja, latencja bodźca/reakcji i błąd wyznaczenia q. Nie sumować arbitralnie niejednorodnych błędów. Wspólna kadencja syntetyczna 1000 ms, trzy aktualizacje, horyzont 20000 ms, ostatnie potwierdzalne wejście 18000 ms. Margines 500 ms jest mniejszy od kroku tej siatki, więc w syntetycznych czasach skok o jeden krok przekracza go. Przed zamrożeniem sprawdzić rozdzielczość fizycznej metody, czułość na zmianę fazy i próg naukowo sensowny; nie rozluźniać progu po obejrzeniu danych właściwych.

### Reguły odbioru G2–G5 (robocze, przed wykonaniem do zatwierdzenia)

Jeden wspólny manifest dla A, B i niezależnej referencji R w każdym warunku. Minimalny zestaw: 15 nominalnych epizodów (10 z obserwowanym recovery, 5 prawidłowo cenzorowanych) i 5 wymuszonych awarii (3 luki uniemożliwiające identyfikację recovery, 2 przerwania STOP przed potwierdzeniem). Każdy przypadek ma ustalony przed wykonaniem identyfikator, wejście, oczekiwany status, czas wejścia i potwierdzenia albo brak obu czasów, oraz flagę STOP. Dodatkowe przypadki restartu, utraty pakietu i błędnego przypisania rozliczać osobno. Manifest zamrozić przed wykonaniem; brak wyniku pozostaje w mianowniku, bez zastępowania nieudanej próby nową. Zmiana kadencji/stabilności to zmiana definicji, nie tylko błąd zegara.

- G2: dla każdego wybranego toru wszystkie wymagane testy na przypiętej rewizji muszą przejść, a replay wspólnego manifestu w warunkach idealnych musi dać dokładnie oczekiwane statusy, czasy i flagi (bez tolerancji dla deterministycznego wyniku). Brak potrzebnego interfejsu albo dowodu wykonania blokuje PASS.
- G3: dla każdego toru i warunku minimum 20 kompletnych kotwic kalibracyjnych i 20 odrębnych kontrolnych, udokumentowana niepewność R i maksymalna bezwzględna reszta kontrolna powiększona o niepewność R <=100 ms. Brak ciągłości zegara bez poprawnego rozdzielenia domen, brak wymaganych kotwic lub przekroczenie budżetu oznacza brak PASS. Nie dopasowywać do kotwic kontrolnych.
- G4: osobno A i B, wszystkie 5/5 wymuszonych przypadków muszą otrzymać oczekiwany status i flagę STOP; brak fikcyjnych czasów. Wszystkie dodatkowe wymuszone przypadki również muszą spełnić oczekiwane zachowanie. W 15 nominalnych epizodach każdy tor musi dostarczyć co najmniej 14/15 ważnych statusów (obserwowany lub cenzorowany); żaden dostępny status nie może przeczyć niezależnemu oczekiwaniu. Brak duplikatów, błędnych przypisań i podstawień. Nie mieszać mianowników nominalnych z wymuszonymi.
- G5: dopiero po osobnym PASS G2–G4 dla A i B w obu warunkach. R musi umożliwić niezależne od A/B wyznaczenie statusu, T_rec i czasu potwierdzenia z tych samych fizycznych zdarzeń według zamrożonej definicji; nie tylko synchronizację zegarów. W każdym warunku co najmniej 14/15 nominalnych epizodów ma oba ważne statusy, niezgodność statusów najwyżej 5% takich par (przy 14–15 parach oznacza zero), co najmniej 9/10 nominalnych oczekiwanych obserwowanych epizodów ma kompletne obserwowane wyniki A, B i R. Raportować błędy A–R, B–R i A–B oddzielnie: medianę bezwzględną, P95 i maksimum, statusy i pełne mianowniki. Kandydacki odbiór techniczny: dla każdego z tych trzech porównań co najmniej 95% kompletnych obserwowanych par ma bezwzględną rozbieżność T_rec <=500 ms (dla 9–10 par wszystkie); w porównaniach z R doliczyć udokumentowaną niepewność jego wyniku czasowego do błędu bezwzględnego. Raportować też rozbieżność czasu potwierdzenia. Brak niezależnego wyniku R lub zbyt mały mianownik nie daje PASS; nie deklarować trafności na podstawie A/B. Nie przenosić tej opisowej bramki stanowiskowej na populację uczestników ani nie mylić z inferencją Hoeffdinga.

Progi 100, 350 i 500 ms oraz minima liczby przypadków są kandydackimi ustawieniami inżynierskimi: pierwsze dwa pochodzą z T03, trzeci z T02. Nie są zatwierdzonymi progami aparatury ani kryteriami klinicznymi. Właściciel zatwierdza je albo uzasadnia zmianę przed fizycznym wykonaniem. Niespełnienie kryterium po wykonaniu to FAIL; brak wykonania, dostępu lub niezatwierdzonego protokołu to odpowiednio NOT_RUN, BLOCKED lub NOT_VERIFIED, nie PASS.

Minimalny rejestr kwalifikacji: build/konfiguracja/hash, tor i warunek, identyfikator epizodu, typ wejścia, oczekiwany status i czasy, rzeczywiste czasy urządzenia i R, mapowanie zegara, reszta kontrolna, status, STOP, powód odrzucenia. Zapisać log i SHA źródła. Nie zapisywać danych osobowych. Osobno PASS/FAIL/NOT_RUN/BLOCKED dla każdej bramki.

## 4. Wykonalność kryterium statystycznego

T02 pozostaje bez zmian. Najwyższa możliwa dolna granica 95% CI Hoeffdinga przy wszystkich sukcesach to 1 - sqrt(log(40)/(2n)), obcięta do [0,1]. n oznacza liczbę niezależnych osób z ważnymi parami w obu kontekstach, nie epizodów. Poniższe wartości są obliczeniami analitycznymi, nie symulacją mocy ani danymi.

| n | Najwyższa dolna granica |
| ---: | ---: |
| 8 | 51,98% |
| 20 | 69,63% |
| 40 | 78,53% |
| 60 | 82,47% |
| 100 | 86,42% |
| 200 | 90,40% |
| 400 | 93,21% |
| 738 | 95,00% |

Wymagane co najmniej 738 takich osób nawet przy p_hat=1; przy p_hat<1 liczebność większa, a przy p_hat<=0,95 żadna skończona liczebność nie spełnia bramki. Powtarzanie epizodów nie zastąpi niezależnych uczestników. Wniosek: konserwatywne kryterium nie jest realistyczną bramką małego pilotażu. Nie przyjmować N=738 jako decyzji rekrutacyjnej.

Minimalny dalszy plan: (1) wykonać kwalifikację inżynierską i ustalić tolerancję na podstawie rozdzielczości i celu; (2) po zgodach odrębnie zaplanować pilotaż wykonalności, raportując D, niepewność i opisowe udziały bez twierdzenia o wymienności; (3) przed akwizycją właściwą zatwierdzić liczebność na podstawie precyzji D, rozkładu par, selekcji i zasobów. Jeżeli wnioskowanie o 95% absolutnej zgodności okaże się niewykonalne, właściciel wybiera ograniczenie wniosku do oszacowania zgodności lub odrębnie zatwierdza uzasadniony plan inferencji przed badaniem. Nie zmieniano H1, estymandu ani istniejących bramek. N, populacja i marginesy empiryczne UNSET.

## 5. Decyzja T04

Raport wykonalności: przygotowany do odbioru dokumentacyjnego. GO wyłącznie dla przygotowania kwalifikacji. NO-GO dla fizycznego pomiaru do potwierdzenia dostępu i zakresu; NO-GO dla rekrutacji, pomiarów z ludźmi, eksportu i publikacji. [#45](https://github.com/MatPomGit/arc-neuro/issues/45) odczytano: OPEN, brak formalnego dowodu zgód. Wymaga ról, zgody/assent gdy dotyczy, retencji, bezpieczeństwa, ochrony danych i decyzji instytucjonalnych. Nie wolno zastąpić tego przygotowaniem dokumentacji.

T04 może otrzymać odbiór wyłącznie wariantu raportu wykonalności, bez odbioru fizycznej kwalifikacji. T05 pozostaje BLOCKED. Właściciel naukowy podejmuje decyzję o wznowieniu po zgromadzeniu wszystkich następujących dowodów:

1. G1: potwierdzone stanowisko, wybrane dwa niezależne tory A/B i niezależna referencja R, dostęp oraz zgoda na zakres stanowiskowy.
2. G2–G5: wykonane i odebrane testy oprogramowania, kalibracja obu torów, nominalne i wymuszone próby oraz porównanie referencyjne na przypiętych rewizjach.
3. G6: zatwierdzona definicja recovery, warunki, marginesy, N, plan analizy, bezpieczeństwo i formalne zgody zgodne z #45, przed kontaktem z uczestnikami i akwizycją.
4. Uprawniony i zweryfikowany zbiór danych ze sparowanych warunków, pełne mianowniki, statusy jakości i udokumentowana proweniencja.

Wyniki T03 nie są danymi empirycznymi T05. Brak któregokolwiek dowodu nie pozwala zastąpić go kolejną iteracją dokumentacyjną. Po E5 raportu, przy niezmienionych blokadach, zachować istniejący PR i zakończyć bieżący cykl artykułu z T05 BLOCKED; bez merge, publikacji ani ponownego audytu. Odrębność P04 pozostaje ograniczeniem przed publikacją. Nie wykonywano pomiarów, kompilacji, audit-live ani testów zależnych w T04.

Korekty F01–F02: [recenzja E3](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6146675372).
