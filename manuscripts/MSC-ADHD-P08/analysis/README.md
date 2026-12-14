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


### Uzupełniające porównanie F03/U01–U04

Historyczne R=24: [wyniki](../results/f03_summary.json), [manifest](../results/f03_manifest.json) i przypięty kod 00c7484758844466fde3114dff3a1ddef06d10ba. Nie nadpisywać tych plików. W historycznym polu coverage_precision brakowało czynnika z; nie interpretować go jako 95% półszerokości Wilsona.

Nowy przesiew z niezależnym seedem 20261204: 6 scenariuszy, R=4, M=2, B=19; porównanie prefiksów M=2/5 oraz B=9/19. 24 zbiory, 72 replikacje metod, maks. 1368 replikacji bootstrapowych metod (2736 dopasowań dla M=2, dodatkowo 360 punktowych). MCAR/MAR/MNAR w rodzinach efektu zerowego lub dodatniego korzystają ze wspólnego strumienia DGP; estymatory i bootstrap sparowane w obrębie zbioru. Nie gwarantuje to pełnej kalibracji CI. Próg średniej maksymalnej zmiany krańców CI B=9/19: 2 p.p., wyłącznie przesiewowy. MCSE i półszerokość Wilsona 95% raportowane osobno, oba progi 2 p.p. R=4 nie wystarcza do ich potwierdzenia.

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B analysis/validate_f03.py --source-commit "$SOURCE_COMMIT" --out /tmp/p08-u03 --workers 2

Ustaw SOURCE_COMMIT na pełny SHA rzeczywiście odtworzonej rewizji (w checkout: git rev-parse HEAD); zweryfikuj zgodność plików z tą rewizją przed uruchomieniem. Runner zapisuje deklarowany SHA i hasze źródeł, nie potwierdza samodzielnie ich zgodności z Git. Manifest zapisuje również zmienne środowiskowe wątków (nie rzeczywistą liczbę wątków bibliotek). Każdy przebieg wymaga świeżego katalogu; znacznik .u03-run pozostaje także po awarii. Podsumowanie agreguje liczniki błędów i ostrzeżeń z wszystkich replikacji, również nieudanych, według scenariusza i metody z fazą w kluczu.

Opcjonalnie --start i --stop wyznaczają półotwarty zakres 0–4; pełna agregacja przez summarize wymaga każdego klucza scenario/rep/method dokładnie raz. Niepełna partia ma status PARTIAL. Zachować replicates.json, summary.json i manifest.json w odrębnym katalogu. Kryteria są diagnostyczne, nie wybierają automatycznie estymatora. Diagnostyka per metoda i faza obejmuje typ/treść ostrzeżenia i błędu, liczby nieudanych dopasowań. Wariant no-RE nie jest właściwym MI. Nowe obliczenia jeszcze NOT_RUN; pełny odbiór nie nastąpił.


### Uzupełniający eksperyment IPW (F03)

Plan: R=24/scenariusz, B=39, M=2 dla MI, seed 20261204. Odtworzenie dokładnego historycznego wyniku: w odrębnym katalogu pobrać źródła z bazy 7033a7d38e46d7e28d0218fe8a1024d6f4c9a9ab oraz nowe ipw.py i validate_ipw.py z tego PR; sprawdzić SHA-256 wszystkich plików z manifestem. W szczególności nie używać zmienionego współbieżnie validate_f03.py (U01–U05) do porównania bajtowego.

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B analysis/validate_ipw.py --out /tmp/p08-ipw --workers 4

Można wykonać sześć partii --start/--stop (0:4, 4:8, 8:12, 12:16, 16:20, 20:24); połączyć rekordy, sprawdzić pełny zbiór kluczy scenario/rep/method, sortować i użyć summarize. IPW dotyczy monotonicznego dropout MAR i slotów MCAR obecnego DGP; nie jest finalnym estymatorem danych rzeczywistych. [Raport](../results/T03.md), [podsumowanie](../results/ipw_summary.json), [manifest](../results/ipw_manifest.json). Zachowano wszystkie historyczne artefakty i współbieżne zmiany U01–U05.

### Następna kwalifikacja GEE no RE (T03)

Runner `qualify_gee.py` wykorzystuje istniejący DGP, estymand i implementację GEE. Seed 20261214 jest niezależny od historycznych przebiegów. Trzy główne scenariusze (null_complete, null_mar, base), R=1000 na scenariusz, M=20/B=1000. Sparowana kontrola pierwszych 20 indeksów każdego scenariusza: M=40/B=2000, te same strumienie DGP i bootstrapu; progi zmiany estymatu 1 p.p. i krańców CI 2 p.p. Średnia zmiana B=500/1000 jest dodatkową diagnostyką prefiksu. MNAR osobno, R=100 jako test odporności na naruszenie MAR; nie zastępuje planowanej analizy delta ani nie dowodzi identyfikacji. Nie zmieniono wcześniejszych progów ani wyników.

Z czystego checkoutu przypiętego commitu, w katalogu manuskryptu:

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    python -B -m unittest discover -s tests -v
    python -B analysis/qualify_gee.py batch --mode smoke --start 0 --stop 2 --out /tmp/p08-gee-smoke

Smoke ma osobny seed, R=2, M=2/B=9; wyłącznie kontrola techniczna. Tryby qualification/stability/sensitivity wymagają odrębnie zatwierdzonego budżetu (flaga --authorized-budget nie jest zgodą). Sam bootstrap qualification oznacza 60 mln dopasowań, stability 4,8 mln, sensitivity 2 mln. Partie po 1–4 indeksy, osobne katalogi, pełny SHA checkoutu i hasze źródeł oraz wyników. Po każdej partii utrwalić i zweryfikować zdalnie manifest i wyniki przed następną. Aggregate wymaga pełnego, rozłącznego pokrycia indeksów i zgodnej proweniencji; compare-stability zestawia sparowane partie qualification/stability. Nie uruchamiać kosztownej kwalifikacji w zwykłym CI.

E4 po recenzji PR #158: rozłączne domeny RNG 10000+j i 20000+j (legacy runner bez zmian), SHA-256 tablic wejściowych DGP, sprawdzenie zakresów i zgodności przeliczonego podsumowania. Test integracyjny wykonuje dwie małe partie smoke z rzeczywistym DGP i dopasowaniem, przy zastępczych metadanych checkoutu. Dodatkowe testy obejmują prefiksy RNG, fingerprint, luki, nakładanie i uszkodzenia. Przy M=40 wskaźnik wewnętrzny M_stability=M jest trywialny, nie stanowi dowodu stabilności; właściwa kontrola to compare-stability dla M20/B1000 i M40/B2000.

Stan: poprawki i testy zapisane, wykonanie w CI do potwierdzenia. Pełna kwalifikacja NOT_RUN; brak zatwierdzenia MI, N i protokołu. T03 PARTIAL.
