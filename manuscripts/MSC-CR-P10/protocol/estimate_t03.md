# T03. Estymator ordinalny: demonstracja syntetyczna

2026-12-13. Właściciel naukowy: Mateusz Pomianek. Status: prototyp estymatora punktowego dla pilotażu, bez uczestników, bez wyników empirycznych i bez zamrożenia procedury. Nie zmieniono estymandu głównego ani liczebności. Nie powtarzano audytu jakobianu i analizy mocy.

## Metoda

Dwustopniowy ordinalny estymator minimum distance (ULS, nie WLSMV). Dla każdej grupy etap × sekwencja wybiera wyłącznie 24 współobserwowane pozycje, 12 na termin. Dla każdej pozycji oblicza dwie empiryczne dystrybuanty P(Y=0), P(Y≤1). Dla każdej pary pozycji estymuje korelację tetrachoriczną na podstawie wspólnego zdarzenia Y_i=0, Y_j=0 oraz odpowiednich marginesów. Zależność od korelacji w dwuwymiarowym rozkładzie normalnym jest monotoniczna; całkowanie deterministyczne 24-punktową kwadraturą Gaussa-Legendre'a, bisekcja 32 kroków na przedziale [-0,98;0,98]. Jest to estymator wykorzystujący jeden podział ordinalny do korelacji, a oba progi do marginesów; nie wykorzystuje całej informacji tabeli 3×3 jak pełna korelacja polichoryczna, może być mniej efektywny. Nie zakłada się ciągłości obserwowanego Y.

Drugi krok: ograniczone nieliniowe najmniejsze kwadraty pomiędzy obserwowanymi i modelowymi marginesami oraz korelacjami, bez ważenia (ULS). Model zgodny z identification_t03.md: reszty probitowe o wariancji 1, dodatnie ładunki, uporządkowane progi przez dodatni odstęp exp(gap), dwie latentne zmienne z korelacją, wspólny rozkład T0 dla sekwencji w etapie, T0 etapu podstawowego jako referencja, kotwice współdzielone wyłącznie dla tej samej pozycji i formy, wolne pozostałe parametry. Każdy etap/sekwencja ma oddzielną średnią i SD T2. Granice parametrów ograniczają obliczenia demonstracyjne i nie są zatwierdzonymi ograniczeniami analizy empirycznej. Optymalizacja startuje od 0,85 wartości nominalnej, nie od rozwiązania; nie jest to próba globalnej zbieżności z niezależnych startów. Niepowodzenie lub rozwiązanie na granicy zgłasza błąd. Koszt = połowa sumy kwadratów odchyleń; różnica kosztów nie jest testem chi-kwadrat ani dowodem DIF.

## Minimalny test odzyskiwania i wrażliwości

Checkpoint T03-EST-0001. Dwa sparowane scenariusze syntetyczne, wspólny seed 31004, cztery grupy, 2500 osób/grupę (10 000 osób w każdym scenariuszu). Jest to duża próbka demonstracyjna, nie zmiana liczebności planowanego pilotażu. Scenariusz bez DIF i scenariusz z przesunięciem obu progów jednej kotwicy A01 o +0,8 w etapie ponadpodstawowym, sekwencji BA, T2. W drugim scenariuszu dopasowano model z ograniczeniem i model zwalniający wszystkie trzy parametry tej kotwicy w danej komórce. Pozostałe kotwice utrzymano. Zastosowano tę samą realizację zmiennych losowych, aby izolować wpływ przesunięcia.

| Wielkość | Bez DIF | DIF, kotwica związana | DIF, kotwica zwolniona |
| --- | ---: | ---: | ---: |
| Średnia latentna T2 S/BA (prawda 0,35) | 0,397362 | 0,182847 | 0,402293 |
| Koszt ULS | 0,380589 | 0,410095 | 0,379948 |

Bez DIF: 230 parametrów, 6 ewaluacji funkcji wg nfev SciPy, RMSE wektora parametrów 0,041121 (łącznie różne jednostki parametrów, diagnostyka techniczna). Asercje: RMSE <0,16 oraz błąd średniej <0,15 w czystym scenariuszu; koszt i bezwzględny błąd średniej maleją po zwolnieniu naruszonej kotwicy. Wszystkie trzy dopasowania zakończone sukcesem bez aktywnych ograniczeń brzegowych. Test dwóch niezależnych uruchomień: wynik identyczny bajtowo. Nie oceniano pokrycia CI ani rozkładu błędu na wielu replikacjach. Zmniejszenie kosztu po uwolnieniu dodatkowych parametrów jest spodziewane, a poprawa średniej w tym jednym scenariuszu nie potwierdza detekcji DIF w rzeczywistych danych.

Braki strukturalne oznaczone -1 w buforze syntetycznym i pomijane przed obliczeniem momentów. Test celowej zamiany brakującej strukturalnie komórki na 0 oraz wpisania -1 w obserwowanej pozycji: oba przypadki odrzucone. Zwykłe braki nie są na tym etapie obsługiwane, nie są zastępowane zerem ani cicho usuwane. Estymacja na wszystkich danych T0 przy niepełnym T2 i wnioskowanie przy MAR wymagają odrębnej implementacji.

## Reprodukowalność i decyzja

Kod analysis/estimate_t03.py, wyniki results/estimate_t03.txt. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0. Uruchomienie z katalogu manuskryptu: OPENBLAS_NUM_THREADS=1 python analysis/estimate_t03.py. Test lokalny i powtórzenie cmp PASS. SHA256 kodu 2505eb1ad6cf9ca035722ce510bb3e82407fd29151209f20b7ca184a2fb6ff5c; wyniku d5c7f1274b250813cd5d8ba8c710859835fdc5482cd93a1732ff775103d62059. Oczekiwane blob SHA kodu b00e91bb49600303e3de8e7c784a4c50bf5954af i wyniku d686ffe4aceb3006ceed7dd8844ee3365f430705.

GO dla prototypu estymacji punktowej, DEFER dla wykorzystania empirycznego: nadal brak implementacji zwykłych braków, korekty niepewności klastrowej, modelu głównego z warunkiem, kwalifikacji estymatora przy liczebności rzeczywistej, oceny treści kotwic i zgód. Nie wnioskować na podstawie niefortunnej metryki kosztu o niezmienniczości. Nie zastępować planu T02 testami ULS bez procedury niepewności zgodnej z estymatorem. T03 pozostaje PARTIAL; brak empirycznej niezmienniczości i zgód, status PROSPECTIVE.

Aktualizacja T03-MAR-0001: [rozszerzenie IPW i niepewność szkół](mar_t03.md) obsługuje całkowity brak T2 przy kompletnym T0 i poprawnym modelu MAR; częściowe braki i kalibracja CI pozostają niezweryfikowane. Nie zastępuje planu głównego T02.
