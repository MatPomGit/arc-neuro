# T03: syntetyczna ocena wykonalności

Kod Python, NumPy/SciPy/statsmodels, wersje wspólnego środowiska CI ARC. Wyłącznie dane syntetyczne. Z katalogu manuskryptu:

    python3 -m unittest discover -s tests -v
    bash analysis/run.sh --mode smoke --out /tmp/p08-smoke
    bash analysis/run.sh --mode full --out /tmp/p08-full
    bash analysis/run.sh --mode sensitivity --out /tmp/p08-mnar

Tryb full jest kosztowny (500 replikacji, B=1000, M=20); nie jest wykonywany automatycznie w CI. Smoke nie stanowi oceny mocy ani pokrycia. Oddzielny kandydat GEE: --method gee (nie dobór na podstawie efektu). GLMM: 15-punktowa kwadratura Gaussa-Hermite'a, maksymalizacja marginalnej wiarygodności i standaryzacja; prawda DGP: niezależna 41-punktowa kwadratura, kalibracja marginalnych różnic ryzyka. Wszystkie sloty i formy mają wspólne wagi. Efekt praktyki zależny od ramienia i efekt retencji mogą być nierozróżnialne, kalibracja utrzymuje docelowy kontrast całkowity.

Imputacja jest przybliżonym kandydatem hierarchicznym (model logistyczny z regularyzacją, przybliżenie Laplace'a i wspólny losowy intercept), nie zatwierdzonym MI. Bootstrap klastrowy w warstwach/ramionach, nowe ID przez indeksy wierszy, pełna ponowna imputacja, próg sukcesu 90%. Wrażliwość MNAR: 9 kombinacji przesunięć logitu. Nie imputuje się wyników niedefiniowalnych lub niedozwolonych. Wersje, seed, parametry i hasze źródeł w manifest.json. Progi 20/30/45 wynikają ze wspólnej historii. Wartość missing to bazowe ryzyko nieobecności na wizycie, nie gwarantowany odsetek utraconych uczestników; raportować uzyskane braki. Brak danych, zgód, klinicznego N, empirycznej walidacji zadań i dowodu skuteczności.

Do pełnego odbioru T03: wykonać i ocenić siatkę Monte Carlo, kontrolę numeryczną kwadratury i regułę GLMM/GEE, stabilność B/M oraz testy skrajnych scenariuszy i braków. Wyniki smoke nie mogą zastąpić tego odbioru.
