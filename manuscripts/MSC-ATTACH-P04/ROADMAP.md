# ROADMAP — MSC-ATTACH-P04

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues tylko dla konkretnych usterek, blokad i wspólnych zależności. Nie przyznaje nowych zgód.

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zmienia statusu naukowego ani zgód. Powiązany [plan programu](../../ROADMAP.md#attachment-dynamics), nie stanowi dowodu ani zezwolenia. 

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować lag, estymand sprzężenia, zakłócenia, częstotliwość pomiaru i granice identyfikacji. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | PASS (GO wyłącznie dla T02 syntetycznego) |
| T02 | Benchmark ΔB w selektywnie maskowanych oknach, niezależne pełne odniesienie, identyfikowalność ważenia MAR i wrażliwość MNAR. | Jawny protokół, metryka i plan analizy; kod Python, jeśli dotyczy | T01 GO | PARTIAL (smoke 20/20 na scenariusz oraz 240/240 replik diagnostycznych; kwalifikacja otwarta) |
| T03 | Ocenić odzyskanie pełnego ΔB, bias, pokrycie i stabilność pod selekcją; raportować ograniczenia inferencji. | Raport z dowodami, niepewnością i ograniczeniami | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: T02, ekran N=100–500 × 100 z niezależnym pełnym odniesieniem i porównaniem complete-case/HT-MAR, z pełnym mianownikiem osób i wspólną obserwowalnością promptów. Pierwotne ESM DEFER.

## Historyczne kryteria ESM (DEFER, zachowane dla proweniencji)

#76, M04-H1, M03 i dyady wyłącznie dla ESM DEFER, nie aktywnego benchmarku.

### [#76](https://github.com/MatPomGit/arc-neuro/issues/76) — [dataset] [P0] Attachment Dynamics: legally reusable longitudinal relationship datasets
- [ ] Search candidate longitudinal/ESM relationship datasets and document original constructs, timings, population, licensing and access.
- [ ] Assess whether H1 comparable-lag dyadic inference and M04 coupling are identifiable from each dataset.
- [ ] Prepare GO/DEFER/NO-GO comparison, extraction plan and authorized-data-only codebook without importing personal records.

### Definition of Done
Provenance-backed feasibility matrix with sample/interval suitability, access restrictions and explicit no-go when incompatible.

### Odroczony etap empiryczny — [analyze] [P1] MSC-ATTACH-P04: M04 longitudinal estimands and GO/NO-GO
- [x] AI: formally specify lag/estimand, confounds, temporal sampling and identification limitations.
- [ ] AI: test synthetic missingness and sensitivity, and compare available lawful secondary datasets.
- [ ] Human gate: approve any new prospective diary/ESM protocol only if secondary evidence cannot answer the hypothesis; obtain ethics approval separately.

### Definition of Done
Independent M04 analysis/readiness report, precommitted feasibility criteria and human-data NO-GO by default.

## Odbiór T01 i częściowy rezultat T02 (2026-12-03)

T01 REUSED/PASS: [measurement_plan.md](human_study/measurement_plan.md), sekcja T01, blob f7b259fea3d0e4afd133d694f6131abfdb158f7c na HEAD ac66009e2c67aabbb5af22d3fd93615d3911c4df. Istnieje formalny Delta_B, macierz identyfikacji, definicja 1–4 h, rozdzielenie estymandu międzyosobniczego i sprzężenia wewnątrzosobniczego, zasady grupowego holdoutu, okazji, zakłóceń oraz braków. GO wyłącznie dla symulacji i metadanych; DEFER dla potwierdzającego M04, STOP dla inferencji przyczynowej/PID. Nie używać przyszłego lagu jako predyktora. T02 PARTIAL: [aktualizacja screeningu](secondary_data/longitudinal_relationship_dataset_screen.md#aktualizacja-metadanych-2026-12-03-bez-pobierania-rekordów), dwa nowe wydania ESM, w tym jawnie usunięte daty S2. Nie uruchomiono symulacji ani nie pobrano rekordów. #76/#78 pozostają otwarte. Status naukowy PLANNED bez zmian.

Decyzja projektowa 2026-12-13: wybrano warunkowo ESM zamiast niezgodnych danych wtórnych; 14 dni × 4 pomiary, Delta_B 0,01, ridge logistic; scenariusz 300 + 20 pilotażowych, do kwalifikacji. [Plan](human_study/measurement_plan.md). T02 PARTIAL; brak symulacji, M03, etyki i autoryzacji akwizycji.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** benchmark metodologiczny predykcji przy selektywnych brakach. Bramka wejściowa: T04; kwalifikacja symulacyjnego estymandu, dokładność odniesienia i oceny predykcji, nie walidacja aparatury lub ESM. Kryteria empiryczne pozostają DEFER; statusy T/PUB utrzymane.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

## Diagnostyka T02 (2026-12-24)

[Skrypt](analysis/aggregate.py), [wynik i manifest SHA256](analysis/diagnostic.txt). 20 replikacji na scenariusz, N=200, 14 dni × 4 pomiary, MCAR 25%, stały lag 3 h, syntetyczny M03, grupowy holdout i ridge logistic. Średnia Delta_B (SD): efekt 0: -0.0001288981 (0.0005530656); efekt 0.6: 0.0160892115 (0.0051335906). Odrzucenie kierunkowe (dolna granica CI > 0): 1/20 (5%) i 18/20 (90%); dwustronne wykluczenie zera: 2/20 (10%) i 18/20 (90%). Średnia szerokość CI 0.001187902 i 0.021189706 (alternatywa powyżej roboczego progu 0.02). Wszystkie 20 hashy checkpointów zgodne; ponownie obliczono wyłącznie agregację; 2/2 testy kierunkowe PASS. O1/Y1 doprecyzowano jako propozycje do wywiadu kognitywnego, bez walidacji. Diagnostyka techniczna, nie estymacja mocy ani kwalifikacja N. Brak zmiennych lagów, MAR/MNAR, pełnej analizy wrażliwości, rzeczywistego M03 i zgód. T02 PARTIAL, PLANNED; T03 BLOCKED.

**Odbiór zgodności z roadmapą (2026-12-24):** T02: kierunkowe i dwustronne kryteria rozdzielono w [diagnostyce](analysis/diagnostic.txt), odpowiednio 5% i 10% przy zerowym efekcie (20 replik). Próg szerokości 0,02 niespełniony w alternatywie; PARTIAL, następnie analiza wrażliwości, nie zatwierdzenie N; kwalifikacja pomiaru dotyczy ESM DEFER. [CI 51543218822](https://github.com/MatPomGit/arc-neuro/actions/runs/51543218822), HEAD `aaea2d061121f3db97cb75ecbe9f3fa7867ae40c`: oba zadania HEAD/merge i kompilacja PDF PASS; dowód dotyczy rewizji przed aktualizacją roadmapy.

## Wrażliwość T02 (2026-12-24)

[Skrypt](analysis/sensitivity.py), [wyniki wszystkich replik](analysis/sensitivity.json), [testy](analysis/test_sensitivity.py). Zrealizowano 240/240 replik (6 scenariuszy × 2 efekty × 20), N=200, 14×4, seedy 20262224–20262243 rozłączne z historycznym smoke, sparowane między komórkami. Grupowy podział 70/30 i pięciokrotne CV, ridge logistic; zachowany estymand osobowy Brier. MAR: prawdopodobieństwo braku zależy od cechy bazowej; MNAR: od ukrytego działania przy okazji w poprzednim oknie. Oba mechanizmy mają średnie prawdopodobieństwo braku 25%. Jitter ±1,2 h czasu promptu ogranicza kwalifikację do 1–4 h, rzeczywisty lag nie jest predyktorem. Analiza wyłącznie complete case; bez korekcji MAR/MNAR. DGP efektu niezależny od lagu.

| Scenariusz | ΔB, efekt 0,6 | Średnia szerokość CI | Dodatnie odrzucenia | Okna testowe (średnia) |
| --- | ---: | ---: | ---: | ---: |
| MCAR 10% | 0,01566 | 0,01829 | 20/20 | 1265 |
| MCAR 25% | 0,01701 | 0,02061 | 19/20 | 881 |
| MCAR 40% | 0,01587 | 0,02325 | 17/20 | 570 |
| MAR 25% | 0,01576 | 0,02121 | 18/20 | 917 |
| MNAR 25% | 0,01473 | 0,02019 | 17/20 | 828 |
| Jitter, MCAR 25% | 0,01672 | 0,02110 | 19/20 | 720 |

Przy zerowym efekcie dodatnie odrzucenia 0/20 w pięciu scenariuszach i 1/20 w MNAR; górna granica Wilsona odpowiednio 0,161 i 0,236, zatem nie potwierdzono bramki ≤7%. MNAR zmienił częstość działania w oknach testowych (0,409→0,318), jitter pozostawił 81,59% czasowo kwalifikujących się okien przed uwzględnieniem braków i okazji. Jedynie MCAR 10% miał średnią szerokość CI ≤0,02. Nie jest to dowód mocy, pokrycia CI ani odpowiedniej liczebności. Pokrycie i prawdziwa skala efektu Brier wymagają niezależnej populacji referencyjnej. Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0; `python analysis/sensitivity.py`; powtórzenie zachowało wszystkie wyniki, 8/8 lokalnych testów PASS. SHA-256 JSON `bdbaf6d5afe8bf6f212240ef857b500aa8e41e792bd8886a5c688a43d566a592`. T02 PARTIAL, T03–T04 BLOCKED, PLANNED; brak walidacji M03 i danych ludzkich.

## Decyzja metodologiczna i ścieżka niskokosztowa (2026-12-24)

**Wybór: metodologiczny benchmark predykcji czasowej przy selektywnych brakach; pierwotne ESM DEFER.** P04 ocenia przyrost predykcyjny na nowych osobach, nie odzyskanie parametrów dynamiki (P02) ani ogólne modelowanie nieregularnego czasu i braków (P05, DEFER). Porównanie 5 wtórnych zbiorów nie wykazało zgodności M03/O1/Y1 i lag 1–4 h; 240 symulacji wykazało szerokości CI ok. 0,018–0,023 i zmianę rozpowszechnienia Y pod MNAR. Porównać complete-case ΔB na unseen people z MAR weighting (wagi tylko z treningu, sprawdzić positivity), na tych samych kompletnych oknach niezależnej populacji syntetycznej; osobny dwustopniowy model szansy okazji/działania tylko dla odrębnego estymandu wszystkich okien. MNAR: granice/wrażliwość, nie pozorna korekta. Ekran N=100–500×100, ≥1000 replik tylko dla uprzednio wybranych scenariuszy null/praktycznego Δ=0,01/reference/adverse i właściwego pokrycia. Publikować metodę, nie efekt relacji. [ADEMP](https://doi.org/10.1002/sim.8086), [proper scoring](https://doi.org/10.1198/016214506000001437).

Rewizja zakresu wdrożona 2026-12-24 na polecenie właściciela, przed nowymi symulacjami. Pierwotny plan empiryczny DEFER; bramki T/PUB utrzymane. Koszt publikacji sprawdzić w PUB1.

**Rozliczenie recenzji #232 (24.12):** [P04 P2/P3](https://github.com/MatPomGit/arc-neuro/pull/232#issuecomment-8030613134). Główny HT używa pełnego n_+ i znanych m_i/O, także osób bez obserwowanych okien; R to wspólna obserwowalność pary. Coverage i kierunkowy błąd I rodzaju względem conditional reference dla ustalonej pary prognoz; band MC nierozstrzygnięty osobno. Bootstrap osób z ustalonymi wagami. Historyczne ESM DEFER; nowy benchmark NOT_RUN, T02 PARTIAL.
