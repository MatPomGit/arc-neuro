# T03. Brak całego T2 i niepewność na poziomie szkoły

2026-12-13. Właściciel naukowy: Mateusz Pomianek. Checkpoint T03-MAR-0001. Prototyp do niezależnego pilotażu, dane wyłącznie syntetyczne. Bez zmian głównego estymandu, liczebności, zgód i statusu naukowego.

## Zakres i estymacja

Rozszerzenie istniejącego ordinalnego ULS z estimate_t03.py. Obsługiwany przypadek: kompletne T0, całe T2 obserwowane lub brakujące, przy MAR warunkowo względem obserwowanej sumy T0 i grupy etap × sekwencja. W buforze -1 oznacza strukturalny brak pozycji, -2 cały brakujący pomiar T2. Częściowe braki pozycji, niekompletne T0 i błędne maski są jawnie odrzucane, a nie uzupełniane zerem. Nie jest to rozwiązanie ogólnego MAR ani zastąpienie wielopoziomowej imputacji z T02 dla głównego wyniku.

W każdej grupie dopasowuje się logistyczny model prawdopodobieństwa obserwacji T2 z wyrazem wolnym i sumą T0 (centrowaną i skalowaną). Momenty wyłącznie T0 liczy się na wszystkich dostępnych osobach, także tych bez T2. Momenty T2 i międzyterminowe wykorzystują znormalizowane odwrotności oszacowanego prawdopodobieństwa obserwacji (IPW, estymator Hájeka). Marginesy użyte do odwrócenia każdej korelacji tetrachoricznej muszą pochodzić z tej samej ważonej lub nieważonej próby co odpowiedni moment wspólny. Następnie dopasowanie dotychczasowego modelu ULS z kotwicami i wspólnym T0. Nie zmieniano istniejącego skryptu historycznego. Nowy moduł wykorzystuje jego funkcję fit, parametry kwadratury i indeksy, powiela krótki mechanizm inwersji z uwagi na inne marginesy dla par i zachowanie historycznej sumy kontrolnej.

IPW wymaga poprawnej specyfikacji modelu obserwacji, warunkowej niezależności braków od nieobserwowanego wyniku i dodatnich prawdopodobieństw. Próg ostrzegawczy p<0,05, p>0,9999 przy niekompletnym T2 skutkuje odrzuceniem dopasowania, bez arbitralnego obcinania wag; brak obserwacji T2 w całej grupie, osobliwość, niepełne kategorie i graniczna korelacja uniemożliwiają analizę. W przyszłości uwzględnić dostępne predyktory odpływu, w tym szkołę, klasę, warunek i dostępność aparatury, diagnostykę rozkładu wag/ESS i analizy MNAR. W obecnym teście generowanie braków dokładnie odpowiada przyjętemu modelowi; nie sprawdzono jego błędnej specyfikacji.

## Niepewność

Kontrast demonstracyjny to różnica średnich latentnych T2 etapów, uśredniona po obu sekwencjach, nie interakcja ITT. Szkoła jest najwyższą jednostką niezależności; usunięcie jednej szkoły obejmuje wszystkie jej klasy i obie sekwencje. Osobno w każdym etapie tworzy się delete-one-school momenty, przeliczając model obserwacji i IPW. Dla oszczędności nie dopasowuje się ponownie pełnego ULS w każdej replice: delta kontrastu w przybliżeniu c'J^+(m_{-s}-m), gdzie J jest jakobianem funkcji reszt w optimum, c wektorem kontrastu. Jest to linearyzacja Gaussa-Newtona (pomija składnik drugiej pochodnej ważony resztami); nie pełny jackknife. Wariancja to suma po etapach (S_g-1)/S_g razy suma kwadratów odchyleń usunięciowych oszacowań od średniej replik etapu. Przybliżony CI 95%: estymata ± t_{0,975; min(S_g)-1} SE. Szkoły niezależne, zagnieżdżenie w etapie, brak krzyżowania szkół między etapami, równoliczne szkoły w symulacji. Refit jednej szkoły sprawdza lokalny błąd linearyzacji, nie gwarantuje adekwatności dla wszystkich szkół. Nie jest to skalibrowany test WLSMV ani wnioskowanie o wszystkich parametrach.

## Test syntetyczny

Trzy replikacje, seed 31005–31007, każda 32 szkoły, 16 na etap, 48 uczniów na sekwencję/szkołę (3072 osoby); wspólny losowy intercept szkoły o wariancji 0,12 dla obu pomiarów i sekwencji, wariancja latentna marginalna 1, korelacja 0,45. Nie symulowano odrębnego efektu klasy; usuwanie całej szkoły obejmuje dowolne zagnieżdżone klasy, lecz ich osobny komponent wymaga dodatkowego scenariusza. Brak T2 generowano logit p=0,85+b*(suma T0-12)/6, b=-0,6 w podstawowym i 1,1 w ponadpodstawowym; prawdziwy kontrast 0,25 SD. Porównano pełne dane przed maskowaniem, complete-case i IPW dla tego samego generatora. Nie powtarzano wcześniejszych testów bez nowych warunków.

| Seed | Brak T2 | Pełne | CC | IPW | CI 95% IPW |
| --- | ---: | ---: | ---: | ---: | --- |
| 31005 | 971 | 0,343722 | 0,558496 | 0,302975 | [0,006106; 0,599843] |
| 31006 | 969 | 0,286737 | 0,564623 | 0,318085 | [-0,009987; 0,646156] |
| 31007 | 925 | 0,233275 | 0,446145 | 0,209074 | [-0,123497; 0,541645] |

Średni błąd ze znakiem pełne/CC/IPW: +0,037911/+0,273088/+0,026711 SD. To średnie z trzech replikacji, nie wiarygodne oszacowanie obciążenia populacyjnego. Wszystkie 3 CI obejmują prawdę, co nie pozwala potwierdzić nominalnego pokrycia. Dokładne ponowne dopasowanie po usunięciu szkoły 0 (seed 31005): różnica względem linearyzacji 0,000503 SD, próg testu <0,05. Asercje dodatniego SE, uporządkowania CI, zgodności momentów przy powtórzeniu i odrzucania niepoprawnej maski/niepełnego T0 PASS. Nie testowano wszystkich mechanizmów braków, granicznych wag ani wszystkich usunięć pełnym refitem.

## Reprodukowalność i decyzja

Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0. Uruchomienie z katalogu manuskryptu: OPENBLAS_NUM_THREADS=1 python analysis/mar_t03.py. Wynik results/mar_t03.txt. Lokalnie wykonano skrypt z asercjami. SHA256 kodu 58a44f68d077c40ef6468e0dbbde45e9b06ef403464455004582436317a005a3, wyniku 52d277beb4aa201bb1e36611a1d828e7d48157d02508a5098996e5b399a2fb28. Oczekiwane blob SHA kodu 08344419623f0ec42c5a14a52e13470440623a1f i wyniku 3b3de27f77a81888073a0bc759640a3d277e01ac.

GO dla wykonalności ograniczonego prototypu. DEFER dla wykorzystania empirycznego: kwalifikacja przy częściowych brakach, modelu obserwacji, nierównych szkołach, pełnych refitach i skalibrowaniu niepewności pozostaje; nie rozszerzać automatycznie na główny kontrast interakcji. Nie deklarować potwierdzenia nominalnego pokrycia, empirycznej niezmienniczości ani zgód. T03 PARTIAL.
