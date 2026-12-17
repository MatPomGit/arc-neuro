# E0.1: audyt metodologiczny MSC-IRT

2026-12-17, PR #172. Początkowy HEAD 1cc6a283eff08e39bcbb013006fb52723384128c: CI 50064224081, oba zadania 300 testów, 8 błędów, 12 pominiętych. Poprawiono deklaracje właściciela w README i usunięto niedozwolone pole scientific_owner z czterech paper.json, bez zmian testów kontraktowych.

## Decyzje metodologiczne

- P03: porównanie przy identycznym banku i budżecie; niezależna kalibracja jakości, brak gaze marginalizować tylko przy uzasadnionym mechanizmie; analiza MNAR.
- P04: zakotwiczyć skalę i rozdzielić cechę od stanu; test odzyskiwania parametrów, nie interpretować stanu jako uwagi bez niezależnej walidacji.
- P06: niezależne osoby w kalibracji i ocenie, równoległe formy, kontrola kolejności i DIF; log loss nie dowodzi równoważności skali.
- P08: równe ograniczenia czasu i obciążenia, silne metody referencyjne, wszystkie rozpoczęte testy; nie utożsamiać czasu z obciążeniem.

## Kontrola syntetyczna

Wykonano niezależny wektorowy benchmark NumPy, nie jest to wykonanie kodu core.py ani dokładna reprodukcja historycznych wartości 0.441/0.290. N=10000, seed=20261217, theta N(0,1), 20 pozycji a=1.5, b równomiernie od -2 do 2, EAP siatka -4:0.1:4. Wspólna macierz potencjalnych odpowiedzi dla obu polityk. Losowa kolejność bez zwracania; CAT Fisher w EAP. RMSE po 5 pozycjach: random 0.649928, CAT 0.573155; po 10: random 0.517592, CAT 0.438969. Bias po 10: -0.002630 i -0.000150. Wyniki wyłącznie syntetyczne. Historyczny generator, budżet i seed nie zostały odzyskane. Nie traktować różnicy jako dowodu nowości.

## Dalsze bramki

GO dla rozwoju baseline; E0.1 pozostaje otwarte: sprawdzić aktualne CI, odzyskać historyczny kod, wykonać testy numeryczne na dokładnym HEAD, zweryfikować bibliografię i niezależnie ocenić nowość. ARC-MUSIC bez zmian. Brak zgody na rekrutację i brak wyników empirycznych.

## Reprodukcja historyczna

Odzyskano kod rozdziału 2 raportu Psychometria cyfrowa v1.7.0 (10.12.2026), akapity 959-1032 (indeks od zera). Uruchomiono bez zmian funkcje bank, cat dla R20 i I20. Bank 200, długość 20, a~U(.7,1.8), b~U(-2.5,2.5), theta~N(0,1), siatka -5..5 (81), float32, ziarna 20261210-20261212, N=10000 na replikację. RMSE R20: .445055634, .444101095, .434903622; I20: .290924698, .286859244, .291465104. Średnie .44135344 i .28974968 odtwarzają raport po zaokrągleniu. Pokrycie R20 .9489/.9421/.9514; I20 .9474/.9485/.9465. Wykonano sześć warunków, nie pełne 48. Kod historyczny różni się od core.py siatką, dyskretyzacją Fishera i generowaniem wspólnych odpowiedzi. Wynik nie waliduje bezpośrednio core.py. Niezależny benchmark opisany wcześniej nie ma zachowanego skryptu ani logu wykonania, więc jego liczby nie są zweryfikowanym dowodem.
