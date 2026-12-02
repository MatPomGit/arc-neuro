# T03: syntetyczna ocena wykonalności

Kod Python, NumPy/SciPy/statsmodels ze wspólnego środowiska CI ARC. Wyłącznie dane syntetyczne. Z katalogu manuskryptu:

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    python3 -B -m unittest discover -s tests -v
    bash analysis/run.sh --mode smoke --out /tmp/p08-smoke
    bash analysis/run.sh --mode screen --method gee --out /tmp/p08-screen
    bash analysis/run.sh --mode pilot --method gee --out /tmp/p08-pilot

Etapowe budżety: smoke 2 x 2 x 1 x 5; screen 17 x 3 x 1 x 5; pilot 3 x 12 x 2 x 19; targeted 3 x 100 x 5 x 99; sensitivity 2 x 9 x 20 x 3 x 39; full 17 x 500 x 20 x 1000 (scenariusze x R x M x B; sensitivity dodatkowo przesunięcia). Ostatnie trzy tryby kosztowne i niewykonywane automatycznie; full wymaga odrębnego budżetu. Testy nie stanowią wiarygodnej oceny mocy.

GLMM: kwadratura GH 15 węzłów (kontrole 31/61), marginalna wiarygodność, kontrola gradientu i granic wariancji. GEE: working independence, bez deklaracji korekty małopróbkowej. Standaryzacja warunkowa względem formy bazowej, dwóch pozostałych dopuszczalnych sekwencji i 8 slotów. Prawda DGP: GH 41 i niezależne całkowanie w testach. Kalibracja całkowitego efektu utrzymuje docelowy kontrast mimo różnic praktyki, nie identyfikuje mechanizmu retencji.

Imputacja pozostaje przybliżonym kandydatem hierarchicznym, nie zatwierdzonym MI. Wykorzystuje inne wizyty; wspólny RE jest przybliżeniem. Bootstrap osób w warstwach/ramionach, nowe ID, ponowna imputacja, próg sukcesu 90%. Niezależne strumienie danych i estymacji, sparowane scenariusze/metody/delta. Benchmark pełnych danych i oracle-IPW używa prawdy DGP wyłącznie w diagnostyce; nie jest estymatorem danych rzeczywistych. Raport pokrycia warunkowego i awarii oraz MCSE. Przesunięcia logitu i skrajne 0/1 wyłącznie dla definiowalnych dopuszczalnych braków. Wartość missing to bazowe ryzyko nieobecności na wizycie, nie odsetek utraconych uczestników. Wersje, seed, parametry i hasze w manifest.json. Progi z jednej historii; dodatkowy blok diagnostyczny nie wchodzi do głównego kontrastu.

Wyniki i ograniczenia: [T03.md](../results/T03.md). Nie wybrano finalnego estymatora, nie zatwierdzono N, nie zamrożono protokołu, nie uzyskano zgód. Wymagana ocena docelowego M/B, właściwości MI/CI i empiryczna walidacja po odrębnych zgodach. Bez badań z ludźmi.


### Uzupełniające porównanie F03

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B analysis/validate_f03.py --out /tmp/p08-f03 --workers 4

Opcjonalnie --start i --stop wyznaczają półotwarty zakres replikacji (0–24). Przy łączeniu partii uporządkować rekordy według scenario, rep, method; sprawdzić brak luk/duplikatów, przeliczyć podsumowanie przez summarize. Stały PLAN określa budżet, kandydatów i kryteria, a manifest hasze i środowisko. Wariant no-RE jest porównaniem uproszczonym, nie właściwym MI. Wyniki w [f03_summary.json](../results/f03_summary.json) oraz [f03_manifest.json](../results/f03_manifest.json). Pełny odbiór nie nastąpił.
