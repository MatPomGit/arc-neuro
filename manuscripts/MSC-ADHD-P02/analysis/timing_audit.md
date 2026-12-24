# T2: audyt czasu i dostępności kamery

Projekt referencyjny, nie dowód kwalifikacji sprzętu. Obowiązuje faza A bez sterowania kamerą. Oprogramowanie produkcyjne i aparatura pozostają NOT_VERIFIED.

## Procedura

1. Użyć wspólnego monotonicznego zegara sesji i zapisać osobno czas najpóźniejszej próbki, końca okna, dostępności cechy, zakończenia predykcji oraz prezentacji pytania. Nie używać czasu odpowiedzi jako odcięcia. Identyfikator epoki zegara musi być wspólny dla cechy, predykcji i prezentacji; zmienia się przy resecie. Brak lub niezgodność identyfikatora wyklucza dane. Pochodzenie identyfikatora musi potwierdzić aplikacja.
2. Na tym samym urządzeniu i tej samej wersji aplikacji wykonać powtarzalny syntetyczny scenariusz zadania z wyłączonym i włączonym ekstraktorem. Zrównoważyć kolejność warunków; ustalić rozgrzewkę, liczbę powtórzeń i progi akceptacji przed pomiarem. Rejestrować medianę, p95 i p99 czasu klatek i odchylenia harmonogramu, opóźnienie dostępności cech, odsetek utraconych zdarzeń, pokrycie kamery oraz ostrzeżenia termiczne. Zastosować kontrakt benchmarku P01.
3. Rozróżniać odmowę, wyłączenie, kamerę tylną, niedostępność sensora, utratę śledzenia, niewystarczającą referencję, zmianę profilu i nieznany stan. Nie utożsamiać dostępności kamery z trafnością cechy. Rejestrować również nakładające się przyczyny w raporcie źródłowym; funkcja referencyjna sprawdza pojedynczy rozstrzygnięty stan.
4. Po zmianie profilu ponownie kwalifikować urządzenie i sprawdzić referencję. Brak kwalifikacji kamery nie wyklucza z rdzenia P01. Nie zapisywać surowych klatek ani identyfikatorów biometrycznych.
5. Jeżeli potrzebny jest fizyczny czas prezentacji, zweryfikować go zewnętrznym pomiarem; znaczniki programowe nie są jego substytutem. Dostępność cechy nie może następować po zakończeniu predykcji, a zakończenie predykcji musi ściśle poprzedzać prezentację. Funkcja referencyjna sprawdza przekazane metadane i identyfikator epoki, nie potwierdza ich faktycznego pochodzenia ani wykonania modelu. Dla pary modeli zastosować kontrolę osobno do wszystkich wykorzystanych cech i obu czasów zakończenia predykcji.

## Dowody

Kod: [prediction_cutoff.py](prediction_cutoff.py). Testy: [test_prediction_cutoff.py](../tests/test_prediction_cutoff.py). Uruchomienie lokalne z katalogu repozytorium: `python -m unittest discover -s manuscripts/MSC-ADHD-P02/tests -v`.

Progi urządzeń, rzeczywiste czasy, dostępność kamery oraz kwalifikacja sprzętu: NOT_VERIFIED. Nie przeprowadzono akwizycji. Odbiór E4/E5 dotyczy osobno implementacji referencyjnej i pomiaru sprzętowego.

## Odbiór referencji i plan odbioru urządzeń (2026-12-03)

[CI 47110148554](https://github.com/MatPomGit/arc-neuro/actions/runs/47110148554), commit `0f233e6c86fc40b7ca2685b80d4e49c821415030`, zadanie contract (head) 144266442445: 9/9 testów syntetycznych PASS; kompilacja manuskryptu PASS. Testy obejmują reset epoki, brak czasu, niepoprawne typy i kolejność, granicę prezentacji, inną sesję oraz stany kamery. Odbiór referencji PASS; źródłowa proweniencja czasów i rzeczywista aparatura NOT_VERIFIED.

Uzupełnienie [benchmarku P01](../../MSC-ADHD-P01/contracts/docs/byod_cross_device_benchmark_protocol.md) i jego [części 2](../../MSC-ADHD-P01/contracts/docs/byod_cross_device_benchmark_protocol-part-2.md):

- Jednostka porównania inżynierskiego: para przebiegów na tym samym profilu urządzenia i buildzie, z identycznym deterministycznym scenariuszem wejściowym, z ekstraktorem wyłączonym i włączonym. Kolejność AB/BA zrównoważona. Raportować różnicę w parach dla p95 czasu klatki i p95 bezwzględnego odchylenia harmonogramu (ms), a osobno pokrycie i opóźnienie dostępności cech; nie traktować klatek jako niezależnych urządzeń.
- Dla każdej planowanej okazji rejestrować czasy i powód odrzucenia; nieznana epoka, błąd kolejności, predykcja po granicy oraz brak wymaganych danych wykluczają daną predykcję. Twarde błędy P01 (m.in. utrata/duplikacja zdarzeń, awaria zapisu, błąd replay lub ścieżki stop) dyskwalifikują przebieg. Gdy problem występuje wyłącznie przy włączonym ekstraktorze, profil można dopuścić do rdzenia P01 tylko po niezależnym zaliczeniu jego kwalifikacji bez kamery; P02 pozostaje niedopuszczone na tym profilu.
- Liczbę powtórzeń, długość sesji, numeryczne limity pogorszenia czasu i pokrycia ustalić według P01 na danych inżynierskich przed analizą wyników dzieci; obecnie UNSET. Nie interpretować samych testów syntetycznych jako empirycznej kwalifikacji. Odbiór T2 wymaga raportu z rzeczywistych przebiegów i potwierdzenia pochodzenia znaczników w aplikacji; brak takich dowodów oznacza PARTIAL.

## Kontrola pary predykcji (2026-12-13)

Funkcja `paired_eligible` w istniejącym module stosuje ten sam walidator czasu do wszystkich wspólnych cech dla obu czasów zakończenia predykcji oraz do dodatkowych cech twarzy dla modelu rozszerzonego. Pusta lista wspólnych lub dodatkowych cech, niekwalifikowany stan kamery albo choć jedno naruszenie odcięcia wyklucza parę z głównej analizy. Nie wyklucza to dziecka z P01. Aplikacja musi potwierdzić identyczność rzeczywiście użytych wspólnych wejść i pochodzenie zegara; funkcja nie sprawdza wartości cech ani fizycznej prezentacji. Cztery dodatkowe testy syntetyczne obejmują obie predykcje, wszystkie wejścia, brakujące metadane, obce epoki i sesje oraz stany kamery. Wynik nowych testów wymaga E4/CI. Kwalifikacja urządzeń nadal NOT_VERIFIED.

## Referencyjne porównanie par przebiegów (2026-12-14)

[Moduł](timing_benchmark.py) i [testy syntetyczne](../tests/test_timing_benchmark.py) realizują obliczenie różnicy p95 czasu klatki i p95 bezwzględnego odchylenia harmonogramu (kamera włączona minus wyłączona) oraz pokrycia w przebiegu z kamerą. Identyfikator profilu musi oznaczać to samo urządzenie inżynierskie i profil; identyfikatory build i scenariusza obejmują zamrożoną konfigurację i sekwencję wejściową. Odrzucane są niezgodne pary, powtórzony identyfikator przebiegu, niezaliczone lub nieznane twarde kontrole P01 i niepoprawne metryki/liczniki. Mianownik pokrycia to bazowo kwalifikowane okazje w przebiegu z kamerą; zero oznacza brak estymaty, a nie sukces. Różne liczby okazji w obu przebiegach nie są sztucznie zrównywane; wszelkie utraty i odrzucone pary raportuje się w źródłowym rejestrze, poza funkcją. Moduł nie wyznacza progów, nie potwierdza prawdziwości identyfikatorów ani twardych kontroli i nie kwalifikuje urządzeń. Brak danych sprzętowych. Siedem nowych przypadków testowych, wykonanie E4/CI NOT_RUN na etapie zapisu. T2 PARTIAL.

## T2 E4 – dowód CI (2026-12-24)

[CI 51464458453](https://github.com/MatPomGit/arc-neuro/actions/runs/51464458453/job/159037768484), exact checkout `74e3a5bec97a7c505c0cdd1a78bfacf5767f1a2b`: logi potwierdzają 20/20 testów syntetycznych PASS (9 odcięcia, 4 par predykcji, 7 benchmarku), kompilacja PDF PASS. Bloby na tej rewizji: prediction_cutoff.py `30e9e3c6559d2f9d7b4598ccd3694ae1eb5fde63`, test_prediction_cutoff.py `6a5064a0058758ab790f33ee99fe5e046444fdc2`, timing_benchmark.py `2d6f730897b7118586407a34b37927fbe0ad0d5f`, test_timing_benchmark.py `7fdb7d1a221d5891062a597a47df0ca38e5cb799`. Dowód historyczny dla wskazanej rewizji, nie CI nowego HEAD. T2 PARTIAL; kwalifikacja sprzętu i proweniencja czasów NOT_VERIFIED, progi UNSET. Bez akwizycji.
