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
