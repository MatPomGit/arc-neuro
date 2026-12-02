# T04: raport wykonalności i protokół kwalifikacji

Wersja 0.1.0, 2026-12-02. Stanowisko ST-07: NOT_VERIFIED. Właściciel naukowy: Mateusz Pomianek. Rewizja bazowa pracy: 11dd50b109435b7840997875293613551ce332a7. Zakres: wyłącznie dokumentacja i audyt źródeł. T03 GO syntetyczne, bez dowodu walidacji fizycznej. IDEA / DEFER bez zmian.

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

Przy G4/G5 zapisać osobno scenariusze nominalne i wymuszone awarie, w tym dokładne czasy wejścia/potwierdzenia, bez look-ahead. Różne parametry kadencji/stabilności stanowią zmianę definicji, nie tylko błąd zegara. Bramki dostępności 90% i rozbieżności statusów 5% z T02 oceniać na nominalnych kwalifikowanych epizodach; wymuszone awarie mają własną bramkę poprawnej klasyfikacji. Przed fizycznym wykonaniem ustalić manifest przypadków i nie zmieniać mianowników po wyniku.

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

T04 spełnia dokumentacyjnie wariant raportu wykonalności po odbiorze, lecz jego wynik nie odblokowuje empirycznego T05. Wyniki T03 nie są danymi do T05. T05 pozostaje BLOCKED do rzeczywistego przejścia bramek i uzyskania uprawnionych danych. Brak dowodu odrębności P04 pozostaje ograniczeniem przed publikacją. Nie tworzyć nowych repozytoriów ani równoległych Issues. Nie wykonywano pomiarów, kompilacji, audit-live ani testów zależnych w T04.
