# T02 — Rubryka operacyjna (projekt, niezamrożony)

Źródło nadrzędne: [main.tex](main.tex). Rubryka autorska, nie zwalidowana skala. Jednostka kodowania: czynność w kwalifikującym się zdarzeniu; agregacja: osoba–tydzień.

| Klasa | Kryterium | Przykład syntetyczny |
|---|---|---|
| Zmiana sytuacji | Modyfikacja warunków zewnętrznych | Przeniesienie rozmowy do spokojnego miejsca |
| Kierowanie uwagą | Zmiana przedmiotu uwagi | Skupienie na neutralnym bodźcu |
| Reinterpretacja | Zmiana przypisywanego znaczenia | Odczytanie uwagi jako informacji zwrotnej |
| Akceptacja | Uznanie emocji bez konieczności jej natychmiastowej zmiany | Dopuszczenie odczuwanego smutku |
| Modulacja reakcji | Modyfikacja trwającej odpowiedzi | Spowolnienie oddechu podczas pobudzenia |
| Poszukiwanie wsparcia | Zainicjowanie kontaktu z człowiekiem w celu regulacji | Telefon do bliskiej osoby |

Kodować faktycznie rozpoczęte czynności, nie zamiary. Wielokodowanie tylko dla odrębnych czynności; nie wnioskować o funkcji z samej formy zachowania. Niejasną klasę oznaczyć jako nieustaloną. Dla każdej czynności oddzielnie: samodzielna (przed podpowiedzią dotyczącą tej czynności lub bez niej w zdarzeniu), wspomagana (po podpowiedzi dotyczącej czynności), nieustalona (brak rozstrzygającej informacji). Wcześniejsza nauka od AI nie wyklucza samodzielności. Wsparcie człowieka oznaczać osobno. Ekspozycja dotyczy użycia AI w celu regulacji przed lub w trakcie zdarzenia, nie użycia niezwiązanego z regulacją.

## Przypadki referencyjne (syntetyczne)

| ID | Opis | Oczekiwane kodowanie |
|---|---|---|
| C01 | Reinterpretacja przed kontaktem z AI | reinterpretacja, samodzielna |
| C02 | Oddech rozpoczęty po sugestii AI | modulacja, wspomagana |
| C03 | Samodzielny telefon do bliskiego dla wsparcia | wsparcie, samodzielna; flaga człowieka |
| C04 | Samodzielna reinterpretacja poznana wcześniej od AI | reinterpretacja, samodzielna |
| C05 | Nieznana kolejność sugestii i reinterpretacji | reinterpretacja, samodzielność nieustalona |
| C06 | Brak wpisu i potwierdzenia | brak danych, nie zero |
| C07 | Dwie samodzielne reinterpretacje w tygodniu | jedna kategoria repertuaru |
| C08 | Samodzielna reinterpretacja, następnie oddech zasugerowany przez AI | dwie czynności; tylko reinterpretacja w repertuarze samodzielnym |
| C09 | Potwierdzony tydzień bez kwalifikujących sytuacji | ekspozycja i repertuar nieobserwowalne |

Przy nieustalonych kodach nie zastępować ich zerami; jeśli niepewność zmienia licznik ekspozycji lub repertuaru, odpowiedni agregat oznaczyć jako brakujący. Jeśli wszystkie możliwe rozstrzygnięcia dają ten sam agregat, zachować jego wartość. Tygodnie niekompletne obsługiwać zgodnie z main.tex.

Dwóch niezależnych koderów, bez dostępu do wyników innych tygodni; zgodność przed uzgodnieniem rozbieżności. Raportować kappa dla każdej klasy i samodzielności, rozkłady oraz 95% CI z resamplingiem osób. Kandydacki próg 0,70; przy braku zmienności kappa nieestymowalna, nie PASS. Pilotaż N=20 po wymaganych zgodach. Przypadki powyżej są oczekiwaniami projektowymi, nie wynikiem testu koderów. Brak zamrożenia i danych empirycznych.

## Kontrakt techniczny agregacji (kandydat)

[Implementacja](analysis/p24_aggregation.py) przyjmuje już zakodowane zdarzenia. Ekspozycja ma wartość 0, 1 lub nieustaloną. Dla każdej rzeczywiście rozpoczętej czynności zbiór możliwych rozstrzygnięć jest niepusty: każde rozstrzygnięcie wskazuje jedną z sześciu samodzielnych klas lub brak samodzielnej klasy. Nieznana samodzielność oznacza przynajmniej dwie alternatywy, nie automatyczne zero. Niejednoznaczność kategorii może pozostawić liczbę klas niezmienioną. Agregacja liczy unie klas (maksymalnie 64 różne unie), nie mnoży liczności przez liczbę czynności. Niepoprawne kody są odrzucane, a nie interpretowane jako braki. Brak ekspozycji nie przesądza o braku wyniku repertuaru i odwrotnie.

Kandydacka bramka kompletności z main.tex: co najmniej sześć wieczornych potwierdzeń w tygodniu; analiza wrażliwości wymaga siedmiu. Potwierdzenie dnia bez kwalifikujących zdarzeń zalicza się do liczby potwierdzeń, lecz nie dodaje zdarzenia. Nawet potwierdzone zero zdarzeń w pełnym tygodniu pozostawia oba agregaty nieobserwowalne. Liczba potwierdzeń jest wejściem technicznym, nie próbą wykrywania rzetelności wpisów. Bramka niezamrożona; brak badania koderów i danych empirycznych.
