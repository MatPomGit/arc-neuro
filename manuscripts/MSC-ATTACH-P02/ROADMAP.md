# ROADMAP — MSC-ATTACH-P02

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues tylko dla konkretnych usterek, blokad i wspólnych zależności. Nie przyznaje nowych zgód.

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zmienia statusu naukowego ani zgód. Powiązany [plan programu](../../ROADMAP.md#attachment-dynamics), nie stanowi dowodu ani zezwolenia. Przed realizacją uzgodnić aktualne Issues i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować konkurencyjne mechanizmy, parametry i warunki identyfikowalności strukturalnej. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | PASS (GO dla T02; zob. macierz) |
| T02 | Implementować odzyskiwanie parametrów, misspecification, braki i niezależne holdouty z jawnymi seedami. | Jawny protokół, metryka i plan analizy; kod Python, jeśli dotyczy | T01 GO | PARTIAL (istniejące symulacje rozwojowe i kod kalibracji) |
| T03 | Raportować obciążenie, pokrycie, przypadki nierozróżnialności i wyniki negatywne; bez twierdzeń o walidacji ludzkiej. | Raport z dowodami, niepewnością i ograniczeniami | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: T02, uzgodnić pełny rejestr seedów i przeprowadzić [większą kalibrację](CLOSED_LOOP_CALIBRATION_PROTOCOL.md#larger-development-calibration-quantitative-planning-2026-12-24), nadal NOT_RUN. Wykonano niezależny pilot o pośrednim budżecie; szczegóły i niespełnione cele precyzji poniżej. Nie powtarzać archiwalnych sweepów. Statusy nie cofają potwierdzonych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Kryteria szczegółowe i bramki (status i dowody w roadmapie)

### Etap szczegółowy — [simulate] [P0] MSC-ATTACH-P02: M02 parameter recovery and competing mechanisms
- [x] Read M02 protocol and identify parameter aliasing, structural identifiability and nuisance assumptions.
- [ ] Implement seeded parameter-recovery benchmarks, model misspecification, missingness, and independent holdout checks.
- [ ] Report null/negative findings, uncertainty and conditions where mechanisms cannot be distinguished.

### Definition of Done
Versioned algorithm/seed/configuration, code and tests, complete simulation ledger, reproducibility note; synthetic ≠ human validation.

## T01 — macierz identyfikowalności (2026-12-03)

Zakres: standaryzowany generator M02, nie mechanizm psychologiczny. Źródła: [protokół](simulation_protocol.yaml), [równania](sections/04b_standardized_methods.tex), [definicje](sections/02c_formal_definitions.tex), [implementacja](analysis/controller_identifiability_suite.py). W tabeli `e` to błąd, `I` to leaky integral, `D` to różnica błędu, `a_prev` to poprzednia akcja; wszystkie modele regresyjne mają dodatkowy wyraz wolny.

| Rodzina | Parametry generatora i regresory | Warunek rozróżnienia / alias |
| --- | --- | --- |
| Intercept | brak nachyleń; stała | model zerowych nachyleń; nie jest zmierzonym kontekstem |
| AR | rho; a_prev | zmienność opóźnionej akcji; rho=0 redukuje do intercept |
| P | kP; e | zmienność e; kP=0 redukuje do intercept |
| PI | kP, kI; e, I | niezależność e i I po centrowaniu; kI=0 daje P |
| PID | kP, kI, kD; e, I, D | pełny rząd po uwzględnieniu stałej; kD=0 daje PI, kI=kD=0 daje P |
| ARX | kP, rho; e, a_prev | niezależność e i a_prev po centrowaniu; rho=0 daje P, kP=0 daje AR |
| Nonlinear | amplituda; tanh(e/w), w=0.12 znane | zróżnicowane e poza lokalnie liniowym zakresem; amplituda=0 daje intercept; małe e sprzyja przybliżonemu aliasowi z P |
| Switching | k+, k-; max(e,0), min(e,0) | obserwacje po obu stronach zera i pełny rząd; k+=k- daje P |

Dla idealnego warunkowego modelu liniowego z obserwowaną pełną historią, znaną konstrukcją cech i poprawnym równaniem średniej, równość średnich Xθ=Xθ' implikuje θ=θ' wtedy i tylko wtedy, gdy X ma pełny rząd kolumnowy. Równoważność między rodzinami wynika z ich wspólnych podmodeli: przy takich samych stanach początkowych, parametrach plant, innowacjach i regule obserwacji identyczne akcje w każdym kroku dają przez indukcję identyczne trajektorie stanu i obserwacji. Nie można odzyskać unikatowej nominalnej etykiety w tych przypadkach. Pełny rząd macierzy cech obserwowanych nie jest dowodem globalnej identyfikowalności latentnego układu zamkniętego. Przy clippingu regresja OLS nie odtwarza automatycznie latentnych wzmocnień; szum błędu, MCAR, stride, nieobserwowana historia i korelacja cech zmieniają problem. Parametry plant, rozkłady innowacji, leak, szerokość tanh, granica switching i stan początkowy są ustalonymi warunkami generatora, nie estymowanymi parametrami człowieka.

**Dowody:** [testy idealnego odzyskiwania i redukcji PID](analysis/test_identifiability_suite.py), [archiwum factorial](results/m02_factorial_development/metadata.json) (40 960 prób, development only), [archiwum robustness](results/m02_robustness_development/metadata.json) (8 960 triad, development only), [audyt inferencji](INFERENCE_AUDIT_2026-10-09.md). Odczytano źródła na SHA `f1c77abb66fc5e58d68aad7434ac130a6d1ffece`. Niezależny ilustracyjny test Python na deterministycznych syntetycznych cechach: 8/8 pełnych rzędów (1,2,2,3,4,3,2,3 w kolejności tabeli) i 3/3 redukcji PID→P, switching→P, ARX→P. Jest to kontrola algebraiczna, nie ponowne wykonanie testów repozytorium ani symulacji rozwojowych. Pełne surowe ledgery nie zostały ponownie odtworzone.

**Decyzja T01: GO** dla syntetycznego T02 w ustalonym modelu warunkowym, z jawnym raportowaniem nieidentyfikowalnych podmodeli i niepewności. **DEFER** dla globalnej identyfikowalności latentnej, pokrycia przedziałów parametrów bez odpowiedniego modelu obserwacji i finalnego potwierdzenia przed zamrożeniem protokołu. **STOP** dla wniosków o mechanizmach ludzkich na podstawie tych symulacji. T02 ma istniejący kod, testy i archiwa rozwojowe; nie powtarzać sweepów. Brakująca praca: niezależny pilot kalibracji zgodnie z [protokołem](CLOSED_LOOP_CALIBRATION_PROTOCOL.md), rozliczenie pokrycia i niepewności oraz bramek [inferencji](PRECISION_AND_INFERENCE_GATES.md). Bez nowych zgód i bez zmiany statusu naukowego.

Decyzja 2026-12-13: zgodnie z manuskryptem główny estymand to nominal recovery pełnego zbioru modeli na wszystkich próbach (nieudane = brak odzyskania). Paired loss i równoważność jako uzupełniające, podzbiór P/PI/PID i near-tie jako wspierające. Wilson punktowo; bootstrap sparowanych triad wymaga kalibracji. Tolerancja równoważności zależna od jawnej rozdzielczości predykcji, nie od wyników historycznych. Nie zamrażać siatki ani nie powtarzać archiwalnych sweepów.


## T02 — dowód techniczny CI (2026-12-24)

Na rewizji `a7a6e2f5827d72950f629c5c98f7ea66f1b57eaa` potwierdzono 8/8 testów kalibracji w [CI](https://github.com/MatPomGit/arc-neuro/actions/runs/51477962300/job/159083379834). Zachowano oryginalne 12 rekordów [diagnostyki](results/m02_calibration_smoke/diagnostics.json) i [metadane](results/m02_calibration_smoke/metadata.json): 144 triady, 0 niepowodzeń, 48/48 poprawnych przedziałów. Git blob SHA-1 zweryfikowany. SHA-256 pliku diagnostics.json, obliczony z dokładnego blobu podczas późniejszego odbioru: `b2f40d3004a97195937f2e5aa2497268b13b00bf821b9d1404a4e82fa6f789b6`. Nie powtarzano obliczeń. Smoke nie stanowi niezależnej kalibracji pokrycia ani podstawy wyboru metody. T02 PARTIAL; niezależny pilot rozwojowy pozostaje do wykonania zgodnie z protokołem. T03 i T04 BLOCKED; bez zamrożenia protokołu, badań ludzi lub publikacji.

## T02 — niezależny pilot rozwojowy (2026-12-24)

Wykonano przewidziany w protokole pilot na dokładnych źródłach `676bd689cbd34cb4c5ddc45b8c24ff62ba05ff87`. Wykorzystano 3 warunki, 2 generatory, po 200 prób wzorcowych i 20 prób kalibracyjnych po 20 triad, oraz 199 replik bootstrapu. Seed 4000000000, rozłączne bloki po 10 milionów w obrębie bieżącego uruchomienia; zakres nie nachodzi na zachowany smoke. Wyniki: [CSV](results/m02_calibration_pilot/closed_loop_coverage.csv), [metadane](results/m02_calibration_pilot/metadata.json). 8/8 testów jednostkowych kalibracji PASS, Python 3.12.16, NumPy 2.3.5 (pierwszy przebieg, niezgodny z lockiem 2.5.5; odtworzenie opisano niżej).

| Wskaźnik techniczny | Wynik |
| --- | ---: |
| Próby triad (wzorzec + kalibracja) | 3600 |
| Niepowodzenia wzorcowe | 269/1200 |
| Niepowodzenia kalibracyjne | 581/2400 |
| Poprawne przedziały (3 metody) | 341/360 |
| Warunek combined, liczebność wzorca P / PID | 63/200 / 68/200 |

Mediana szerokości i niepewność wzorca są raportowane osobno dla każdego warunku i metody. Iloraz błędu standardowego wzorca do mediany połowy szerokości przedziału wynosił 0,103–0,376; wzorzec nie jest znaną prawdą. W warunku combined próby z niepowodzeniem zmniejszają liczebność wzorca i prób kalibracyjnych. Pozorna częstość pokrycia jest warunkowa wobec poprawnych przedziałów oraz tego oszacowania wzorca, nie stanowi formalnej kwalifikacji metody. Nie wybierać metody ani epsilon na podstawie tych wyników.

Odtworzenie w rzeczywistym checkout exact SHA, z NumPy 2.3.5 oraz jednowątkowym BLAS:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python manuscripts/MSC-ATTACH-P02/analysis/m02_closed_loop_calibration.py --output build/MSC-ATTACH-P02/m02-calibration-pilot --conditions reference heavy_tail combined --generators p pid --reference-n 200 --trials 20 --sample-n 20 --bootstraps 199 --seed 4000000000 --coverage 0.95
```

Pilot uruchomiono bezpośrednio przez funkcję `calibrate`; parametry i SHA-256 wejść są zapisane w metadanych. Powtórzenie z NumPy 2.5.5: [CSV](results/m02_calibration_pilot_pinned/closed_loop_coverage.csv), [metadane](results/m02_calibration_pilot_pinned/metadata.json). Te same seedy, nie jest to niezależny dowód. Wszystkie liczebności i decyzje kategoryczne identyczne; 122 pola numeryczne różniły się wyłącznie w granicach maksymalnego błędu bezwzględnego 1,610e-15 (tolerancja porównania 1e-12). 51/51 testów analizy PASS przy NumPy 2.5.5, bez oddzielnego przypięcia matplotlib. Zaprojektować większą kalibrację z odpowiednim kryterium błędu Monte Carlo. Nie zmieniono bramek. T02 PARTIAL; T03, T04 BLOCKED. Bez badań ludzi, zamrożenia protokołu, kwalifikacji próby ani publikacji.

**Projekt zwiększonej kalibracji:** 6 komórek, wspólny budżet 3200 prób wzorca oraz 800 prób ×20; wyliczenia, założenia i kryteria w [protokole](CLOSED_LOOP_CALIBRATION_PROTOCOL.md#larger-development-calibration-quantitative-planning-2026-12-24). NOT_RUN, T02 PARTIAL. Odbiór techniczny [CI 51493580506](https://github.com/MatPomGit/arc-neuro/actions/runs/51493580506): 51/51 testów i kompilacja PDF PASS na HEAD `f0c56e287809248374be30f87f4e4399bb729218` oraz rewizji merge `ba33c71cfb7d65a259818445674debc5e9eeb22d`, bez zmiany bramek.

## Ścieżka publikacyjna do zgłoszenia

**Zakres:** modelowanie i identyfikowalność. Bramka wejściowa: T04; warunki identyfikacji, konkurencyjne modele, rzeczywiste symulacje i ograniczenia. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

**Odbiór zgodności z roadmapą (2026-12-24):** T02: przegląd wcześniejszej kalibracji i planu nie wykazał konieczności korekty; pozostaje PARTIAL. Następnie rozłączny większy przebieg kalibracji z ustalonym budżetem i kryterium precyzji Monte Carlo; nie wykonano go. [CI 51503491009](https://github.com/MatPomGit/arc-neuro/actions/runs/51503491009), HEAD `4d516a94e37544dfd7af31006d1249dad1cddcb6`: oba zadania HEAD/merge i kompilacja PDF PASS; dowód dotyczy rewizji przed aktualizacją roadmapy.

## T02 — niezależny pilot pośredni z 999 próbami bootstrapu (2026-12-24)

[Wyniki 18 wierszy](results/m02_calibration_pilot_intermediate/closed_loop_coverage.csv) i [metadane](results/m02_calibration_pilot_intermediate/metadata.json) z kodu `1905a9fa5f181c5e0164e5347dd9f1204ddaeeb9`. Przed wykonaniem ustalono 6 komórek, po 500 prób referencyjnych, 60 × 20 prób kalibracyjnych i 999 replik bootstrapu. NumPy 2.5.5, Python 3.12.16, jeden wątek BLAS; 10 200 triad w 96 s. Zakres seedów [60000000000, 63655029998] rozłączny z odczytanym archiwum i planowaną większą kalibracją; pełny historyczny rejestr pozostaje niepotwierdzony.

Niepowodzenia: 713/3000 prób wzorca oraz 1654/7200 prób kalibracyjnych, wyłącznie warunek combined. 1063/1080 poprawnych przedziałów; po 54–60 na wiersz. Pozorne pokrycie względem oszacowanego wzorca 45,76–96,30%; combined/PID/percentyle 27/59, Wilson 95% [0,337; 0,583]. Stosunek MCSE wzorca do mediany połowy szerokości 0,060–0,300 (4/18 ≤ 0,10), połowa szerokości Wilsona 0,058–0,123 (0/18 ≤ 0,05). Żadna metoda nie jest zakwalifikowana; niestabilność wzorca ogranicza interpretację, a mała liczba prób nie wystarcza do wnioskowania o nominalnym pokryciu. To niezależny pilot rozwojowy, nie kwalifikuje historycznego planu 3200/800; liniowe przeskalowanie pełnego kosztu na podstawie 96 s daje ok. 18 min, nie gwarantuje czasu wykonania. 8/8 testów kalibracji PASS, 18 wierszy i 72 wpisy epsilon oraz SHA-256 CSV zweryfikowane. T02 PARTIAL, T03/T04 BLOCKED; bez wyboru metody, epsilon, zamrożenia i danych ludzi.

Reprodukcja z katalogu repozytorium (nowy katalog wyników, lock NumPy):

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python manuscripts/MSC-ATTACH-P02/analysis/m02_closed_loop_calibration.py --output build/MSC-ATTACH-P02/m02-calibration-pilot-intermediate --conditions reference heavy_tail combined --generators p pid --reference-n 500 --trials 60 --sample-n 20 --bootstraps 999 --seed 60000000000 --coverage 0.95
```

## Decyzja metodologiczna i ścieżka niskokosztowa (2026-12-24)

**Wybór: samodzielny artykuł o identyfikowalności kontrolerów, wyłącznie symulacja.** Wykorzystać istniejące wyniki i niezależną kalibrację: odzyskanie modeli/parametrów, near-ties, misspecification; nie dodawać rodzin kontrolerów. Pierwszeństwo ma skuteczność na wszystkich rozpoczętych triadach, osobno warunkowe wyniki przy udanym dopasowaniu. Pilot 10 200 triad nie kwalifikuje żadnej metody CI (0/18 celów precyzji); ujemny wynik i mianowniki opisano w abstrakcie oraz sekcji Reporting and Reproducibility; karta badania zgodna z estymandem. Rozliczyć seedy i wykonać zrewidowane 6 komórek 4600/800×20/999 jednorazowo; przy niespełnieniu kryteriów nie wybierać metod na podstawie korzystnego wyniku, ograniczyć twierdzenia do rozkładów strat, granicy rozróżnialności i błędów rekonstrukcji. Ostateczny zakres referencyjny/adverse i niezależne ziarna ustalić przed końcowym przebiegiem; raportować MCSE, Wilson, niepowodzenia. Brak badań ludzi, brak twierdzeń o mechanizmach przywiązania. [ADEMP](https://doi.org/10.1002/sim.8086).

Statusy i zgody bez zmian; koszt publikacji sprawdzić w PUB1.

24.12: po recenzji 18/18 wierszy: max proxy referencji 4535 (heavy-tail/PID/percentyle), prób 478. Budżet 4600/800×20/999, 123600 triad; [protokół](CLOSED_LOOP_CALIBRATION_PROTOCOL.md#revised-prospective-budget-using-all-18-intermediate-summaries-2026-12-24), NOT_RUN. Paired delta jest warunkowym kontrastem strat, nie estymatorem odzyskania nominalnego na wszystkich triadach. Bramki niezmienione; pełny ledger nadal konieczny.
