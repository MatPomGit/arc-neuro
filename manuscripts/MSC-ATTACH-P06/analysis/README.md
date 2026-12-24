# CA: walidacja eksportu i pierwsze analizy opisowe

Działający pakiet oparty na bibliotece standardowej Pythona. Nie wymaga stosu GEE H1 i nie uruchamia Monte Carlo. Dane wejściowe i raporty są **prywatne**. Kod, testy i generator są publiczne; generator tworzy wyłącznie oznaczone dane syntetyczne.

## Zakres wykonany

- Ścisła kontrola czterech CSV, kluczy, kompletności 42 zaplanowanych promptów na rozpoczętą osobę, wersji instrumentu, chronologii, zakresów i braków strukturalnych.
- Pierwsze terminowe wysłanie wyznaczane po czasie wysłania, niezależnie od kolejności w CSV. Remis czasów wymaga wyjaśnienia w źródle. Formularze późne, przerwane, po rezygnacji i duplikaty nie zwiększają realizacji.
- CA-F1: dokładne liczniki i mianowniki na osobę, również przy zerze odpowiedzi; osobno pełny plan, okres do rezygnacji i potwierdzone dostarczenia.
- CA-F2: surowe czasy formularzy oraz czasy pojedynczych pozycji od wyświetlenia do odpowiedzi, osobno dla wszystkich/wybranych prób i typów zakończenia; liczba nieobserwowanych czasów jest zachowana.
- CA-M1/M2: braki wśród wyświetlonych pozycji, rozkłady wartości, sufit/podłoga, udział wartości brzegowych oraz SD na osobę przy wymaganym minimum ocen.
- CA-D1: trzy zaplanowane korelacje opisowe (`C_state–A_state`, `A_state–W_solitude`, `A_state–X_distance`), osobno między średnimi osobniczymi i po centrowaniu wewnątrzosobniczym, z jawnymi liczebnościami osób i par.
- Niepewność: deterministyczny bootstrap całych osób dla median zaplanowanych wskaźników wykonalności, zgodnie z `design_config.json`; przy zbyt małej liczbie osób przedział pozostaje `null`.
- Prywatny rejestr kwalifikacji każdej próby oraz SHA-256 wejściowych plików, konfiguracji i kodu analizy. Brak imputacji i automatycznej naprawy błędnych danych.

W źródłowym repozytorium techniczna bramka G08 była zamknięta dla tego kontraktu eksportu; po migracji wymaga ponownego potwierdzenia. Testy CI obejmują walidację, syntetyczny przebieg end-to-end, czasy pozycji, bootstrap i CA-D1. CA-Q1 pozostaje odrębną bramką G10 opartą na rzeczywistych wywiadach kognitywnych i nie może zostać zastąpiona danymi syntetycznymi. Raport nie wylicza jednego automatycznego werdyktu „badanie gotowe”, ponieważ domeny wykonalności muszą być interpretowane oddzielnie wraz z governance i CA-Q1. Walidator nie sprawdza prawdziwości zdarzeń raportowanych przez telefon, zgód ani prywatności każdej dowolnej wartości identyfikatora. Nie jest systemem do zbierania danych.

## Próbny przebieg od głównego katalogu repozytorium

Użyć `.venv` repozytorium. Poniższe katalogi muszą jeszcze nie istnieć; zmień nazwy przy kolejnym przebiegu.

```bash
python manuscripts/MSC-ATTACH-P06/analysis/synthetic.py --output build/ca_synthetic/export
python manuscripts/MSC-ATTACH-P06/analysis/analysis.py --input build/ca_synthetic/export --output build/ca_synthetic/report
python -m unittest discover -s manuscripts/MSC-ATTACH-P06/analysis -p "test_analysis.py" -v
```

Oczekiwany wynik przykładu: jedna syntetyczna osoba, 42 prompty, 2 wybrane wysłania, 1 duplikat, 1 spóźnione wysłanie i 1 przerwana próba. Brak potwierdzonych dostarczeń daje `null` dla realizacji wśród potwierdzonych dostarczeń, nie 100%. Żadna liczba nie jest wynikiem badania ludzi.

Eksport rzeczywisty wymaga tych samych kolumn i warunków [kontraktu](../protocol/data_contract.md). Program czyta cztery tabele; `changes.csv` jest odrębnym dziennikiem pochodzenia, nie źródłem automatycznej korekty surowych wartości. Wszystkie cztery tabele muszą istnieć także przy braku odpowiedzi. Dokładne nagłówki tworzy generator; nie korzystać z plików syntetycznych jako szablonu do ręcznego dopisywania ludzi.

Analiza kończy się kodem 2 przy błędzie, zanim utworzy raport analityczny. Istniejący katalog wynikowy nie jest nadpisywany. Identyfikatory pseudonimowe pozostają w wynikach do kontroli wyboru prób: nie publikować `report.json` bez osobnej kontroli agregacji i prywatności.


Proweniencja: Mateusz Pomianek, ARC Attachment Dynamics, rewizja `9ddb0708dfcd380bcdc5a33f3a52d3b3c8df4b62`. Kod Apache-2.0 ([licencja](LICENSE)); opis CC-BY-4.0 ([licencja](../LICENSE-CC-BY-4.0.txt)). Zmieniono ścieżki konfiguracji i polecenia. Nie przeniesiono danych uczestników ani wyników jednostkowych.


## T02: diagnostyka marginalnego log-score (odrębna od CA)

Generator winiet odtwarza osiem warunków i sześć pozycji porządkowych na osobę. W diagnostyce ograniczonej progi, bezwzględne ładunki i średnie warunkowe są znane z generatora i identyczne dla obu modeli; porównywana jest ranga **resztowej kowariancji czynników osób**, nie pełne dopasowanie struktury pomiarowej i średnich. Na zbiorze rozwojowym wybierano maksymalną sumę marginalnych logarytmów wiarygodności: model jednoczynnikowy z korelacją ±1 i model dwuczynnikowy z wewnętrznej siatki korelacji zapisanej w raporcie. Logarytm wiarygodności bloku obejmuje całkowanie po wspólnych czynnikach (kwadratura Gaussa–Hermite'a), nie iloczyn marginalnych prawdopodobieństw każdej pozycji. Na rozłącznych osobach testowych liczy się różnicę log-score na ważną odpowiedź i uśrednia po osobach. Brak oznacza `None`; blok bez odpowiedzi pomija się, a nie koduje zerem.

Oddzielny test DIF używa znanej korelacji 0,8 oraz znanej lokalizacji i ładunków; na osobach rozwojowych wybiera przesunięcie progów jednej pozycji w kontekście 1 z siatki −0,5/0/+0,5. Porównanie ze wspólnymi progami na osobach testowych nie rozstrzyga pełnej niezmienniczości ani kontrastów H2. Ziarna różnych zbiorów są rozłączne.

[Raport](vignette_marginal_report.json): 6 replikacji na komórkę, 48 zbiorów dla rangi i 24 dla DIF (n=40/400; test 12/120 osób). Łącznie 15 840 syntetycznych bloków, 760 320 odpowiedzi, niezależnie od dodatkowych 160 bloków kontroli numerycznej. Dla n=400 średnie różnice rangi (naty/odpowiedź): null +0,0000664 (4/6 >0), ρ=0,5 +0,0219234, ρ=0,8 +0,0054048, ρ=0,95 +0,0007230 (każda alternatywa 6/6 >0). Dla n=40 przy ρ=0,95 średnia −0,0003765 (4/6 >0); przypadek graniczny pozostaje trudny. W DIF przy rzeczywistym przesunięciu 0,5 właściwy wariant wybrano 5/6 (n=40) i 6/6 (n=400), przy zerowym przesunięciu 0/6 błędnych wyborów dla każdej liczebności. Są to małe liczebności powtórzeń, wyniki opisowe; dodatnie Δ nie jest testem decyzji H1.

Wstępnie 31 węzłów dawało maksymalną różnicę score na osobę względem 61 węzłów 0,0014454 naty/odpowiedź, porównanie 61/121 na 4 świeżych zbiorach n=40, wszystkich 11 korelacjach, 0,00007227. Pełne powtórzenie tych samych 72 zbiorów 31→61 zmieniło maksymalne Δ o 0,0008021 bez zmiany znaku (>0), ale zmieniło jeden wybór korelacji przy n=40, ρ=0,95. Nie ustanawia to uniwersalnej tolerancji, zwłaszcza dla efektów bliskich zeru. Pełne dopasowanie nieznanych progów, ładunków i średnich, analiza zależności lokalnych, braków informacyjnych, pokrycia H2 i niezależna kwalifikacja pozycji pozostają otwarte. Nie zatwierdzono N ani progów wyboru.

Odtworzenie (Python 3.12.16, NumPy 2.3.5; `analysis/requirements-lock.txt` dotyczy tylko tej diagnostyki, CA pozostaje niezależne):

```bash
python manuscripts/MSC-ATTACH-P06/analysis/vignette_marginal.py
python -m unittest discover -s manuscripts/MSC-ATTACH-P06/analysis -p "test_vignette*.py" -v
```

W lokalnym wykonaniu 11/11 testów PASS (w tym 3 istniejące); sprawdzono normalizację kategorii, momenty kwadratury, marginalizację całego bloku, brak przecieku testu do wyboru parametrów, kontrasty lokalizacji i selektywne przesunięcie DIF. Dla domyślnego generatora odtworzono identyczne odpowiedzi 1600 syntetycznych osób (4 scenariusze × 400, ziarno 20261224) z wcześniejszą rewizją. Nowe zbiory są syntetyczne; instrument CA, zgody i bramki naukowe bez zmian.
