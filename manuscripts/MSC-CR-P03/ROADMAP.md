# ROADMAP — MSC-CR-P03

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zmienia statusu naukowego ani zgód.  Przed realizacją uzgodnić aktualne Issues i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować dyfuzję norm językowych, ekspozycję na AI i jednostkę sieciową; odróżnić wpływ od homofilii. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | PASS (GO dla symulacji) |
| T02 | Zbudować symulację sieci z kontrolowanym wpływem i wspólną ekspozycją; porównać modele zerowe. | Jawny protokół, metryka i plan analizy; kod Python, jeśli dotyczy | T01 GO | PARTIAL |
| T03 | Po GO ocenić legalne dane lub zatwierdzony eksperyment; raportować wrażliwość na topologię, zależność i alternatywne mechanizmy. | Raport z dowodami, niepewnością i ograniczeniami | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: T02, protokół i symulacja syntetyczna. Statusy nie cofają potwierdzonych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01. Operacjonalizacja i macierz dowodów (2026-12-03)

Źródła projektu: study.md i main.tex (main 0f233e6c86fc40b7ca2685b80d4e49c821415030; przed zmianą HEAD gałęzi f81bce646c9ae6c0ef4b1456dd08081c1cade471). Przegląd ukierunkowany, nie systematyczny. W wyszukaniu Issues dla MSC-CR-P03 nie zwrócono zgłoszeń.

**Konstrukt.** Norma językowa oznacza tutaj obserwowalną konwencję opisową, np. wybór jednego z dwóch równoważnych semantycznie sposobów sformułowania wypowiedzi. Przyjęcie oznacza użycie wariantu docelowego w porównywalnym kontekście, nie internalizację norm moralnych, aprobatę ani zmianę przekonań. W symulacji stan binarny Y(i,t) jest jawny; empiryczny pomiar wymaga zamrożonego słownika, jednostki wypowiedzi, kryteriów kwalifikacji i walidacji kodowania.

**Jednostka i ekspozycja.** Węzeł to syntetyczny użytkownik; obserwacja to węzeł w iteracji; niezależną jednostką replikacji jest cała sieć z niezależnym seedem. Krawędź określa możliwość ekspozycji na poprzednią wypowiedź sąsiada. Bezpośrednia ekspozycja A(i,t) na docelowy wariant AI (przydział, nie detektor pochodzenia tekstu) jest osobna od udziału sąsiadów używających wariantu w poprzedniej iteracji S(i,t). Homofilia oznacza zależność tworzenia krawędzi i preferencji wyjściowych od wspólnej cechy; wspólna ekspozycja oznacza skorelowane bodźce AI lub kontekst w tej samej grupie/czasie bez transmisji przez krawędzie. Aktualizacje synchroniczne, topologia stała w obrębie przebiegu, ekspozycja przed wynikiem.

**Estymand projektowy:** średnia różnica częstości użycia wariantu docelowego w ustalonym końcowym kroku między parami symulacji z włączonym i wyłączonym wpływem sąsiadów, przy identycznej topologii, stanie początkowym, ekspozycji AI i porównywalnych losowaniach. Częstość p(t) = suma Y(i,t)/N; trajektoria p(t) i zróżnicowanie między uprzednio określonymi grupami (bezwzględna różnica częstości) są miarami wtórnymi. Sama częstość nie mierzy polaryzacji; różnica grup to wskaźnik segregacji użycia, nie polaryzacji postaw. Oczekiwany kierunek efektu zależy od stanu początkowego i bodźca; nie zakłada się uniwersalnego wzrostu adopcji. Kontrast identyfikuje efekt w zadanym modelu, nie efekt empiryczny.

| Dowód | Znaczenie dla P03 | Granica wnioskowania |
| --- | --- | --- |
| [Shalizi i Thomas (2011)](https://doi.org/10.1177/0049124111404820) | Niezmierzona homofilia i transmisja są zasadniczo nierozróżnialne z samych obserwacji sieciowych; konieczny model zerowy bez wpływu. | Nie dowodzi braku wpływu ani nie identyfikuje go przez samą korektę obserwowanych cech. |
| [Centola (2010)](https://doi.org/10.1126/science.1185231) | Eksperymentalna manipulacja strukturą sieci wskazuje na znaczenie lokalnego wzmocnienia dla dyfuzji zachowań. | Zachowanie zdrowotne, nie konwencja językowa ani ekspozycja na AI. |
| [Hohenstein i in. (2023)](https://doi.org/10.1038/s41598-023-30938-9) | Eksperymentalna komunikacja wspomagana AI uzasadnia osobny mechanizm bezpośredniej ekspozycji. | Interakcje rozmówców nie ustanawiają wieloetapowej transmisji sieciowej. |
| [Agarwal, Naaman i Vashistha (2025)](https://doi.org/10.1145/3706598.3713564) | Kontrolowane zadania pisania wskazują, że sugestie AI mogą homogenizować styl. | Nie rozdzielają transmisji między sąsiadami od wspólnej ekspozycji sieciowej. |
| study.md, main.tex | Kanoniczny zakres obejmuje symulację sieci, częstość przyjęcia i topologię; brak zweryfikowanych danych empirycznych. | Parametry modelu nie są oszacowaniami empirycznymi; źródłowa proweniencja niepubliczna UNAVAILABLE. |

**Decyzja GO dla T02:** najprostszy model binarny z oddzielnymi parametrami bezpośredniej ekspozycji i wpływu sąsiadów. W T02 porównać co najmniej brak wpływu i brak AI, samą ekspozycję AI (w tym wspólną), sam wpływ i oba mechanizmy; homofilię kontrolować poprzez cechę wyjściową i dobór krawędzi. Zachować te same warunki w kontrastach, nie traktować węzłów ani iteracji jako niezależnych replikacji. Nie potrzeba generowania tekstów LLM, usług płatnych ani aplikacji. Brak dowodu absolutnej nowości; różnica wobec badań nad bezpośrednim wspomaganiem pisania polega na testowaniu mechanizmów transmisji w sieci, a nie na kolejnym pomiarze homogenizacji indywidualnej. DEFER dla T03 w zakresie danych ludzkich do potwierdzenia praw, protokołu, ochrony danych i wymaganych zgód. Żadna akwizycja ani publikacja nie została autoryzowana przez tę decyzję.

Odbiór T01: definicje, macierz dowodów i decyzja spełnione w zakresie projektowania syntetycznego. Status PROSPECTIVE pozostaje bez zmian. Nie wykonano audit-live ani testów repozytorium w tym środowisku; wymagane kontrole dokładnego SHA przed integracją.

Decyzja projektowa T02 (2026-12-13): estymand i model doprecyzowano w main.tex oraz study.yaml. Wymagane niezależna kwalifikacja, plan/symulacja i odbiór przed zamrożeniem; bez danych, zgód i nowego wyniku.

2026-12-22: formalizacja modelu i kontrastu, jawna kandydacka siatka ER/WS/SBM oraz plan precyzji MC i kontroli mechanizmów. T02 READY do implementacji i testów; bez wyników ani zmiany statusu.


## T02. Dowody implementacji (2026-12-24)

PR #215, zweryfikowany HEAD przed aktualizacją roadmapy: `d41c738124d40a219cb303775132cd2f11f9641a`.

| Artefakt | Zakres | Stan |
| --- | --- | --- |
| analysis/simulation.py | Synchroniczna aktualizacja binarna | SOURCE_WRITTEN |
| analysis/topology.py | ER, WS, SBM | SOURCE_WRITTEN |
| analysis/paired.py | Rozdzielone strumienie, wspólne losowania, ekspozycja grupowa i parametry homofilii | SOURCE_WRITTEN |
| analysis/metrics.py | Kontrasty adopcji i różnicy grupowej | SOURCE_WRITTEN |
| analysis/precision.py | Plan replikacji, przedział t, osiągnięta precyzja | SOURCE_WRITTEN |
| analysis/runner.py | Rozdzielenie faz planistycznej i właściwej | SOURCE_WRITTEN |
| tests/test_simulation.py, test_topology.py, test_paired.py, test_metrics.py, test_precision.py, test_runner.py | 30 metod testowych | SOURCE_WRITTEN |

Zapis kodu potwierdzony zdalnie. Brak dowodu wykonania pełnego zestawu testów dla wskazanego HEAD; workflow #1525 ostatnio QUEUED. Do odbioru: wykonanie testów, weryfikacja SciPy, jawna konfiguracja scenariuszy i protokół odtwarzania, kontrola modeli zerowych. Parametry homofilii pozostają kandydackie. Nie wykonano właściwych eksperymentów ani nie uzyskano wyników naukowych. T02 PARTIAL; T03, T04 i ścieżka publikacyjna pozostają BLOCKED.

### Aktualizacja dowodów T02 (2026-12-24)

PR #215, HEAD przed aktualizacją dokumentacji: e307d743519ca751088a88c34c8ad1d8632f42ae. Dodano scenarios.json (CANDIDATE), scenarios.py, export.py, analysis/README.md oraz test_export.py i test_scenarios.py. Łącznie 8 modułów i 37 metod testowych według inwentarza implementacji. Enumeracja kombinatoryczna: 108 warunków, 27 redundantnych przy ba = 0, 81 po redukcji. Wynik enumeracji kodu Python i pełnego zestawu testów pozostaje niepotwierdzony. Wcześniejszy workflow #1531 dla d134ea155a70ab3f7f0d53b2b632f153a3183b36 wykazał SUCCESS kroku testów manuskryptów, bez dostępnego indywidualnego logu P03; nie stanowi dowodu odbioru aktualnego HEAD. Parametry homofilii i master_seed pozostają nieustalone. T02 PARTIAL, bez wykonania właściwych eksperymentów.

### Potwierdzona kwalifikacja historyczna (2026-12-24)

[Workflow #1531, contract (head)](https://github.com/MatPomGit/arc-neuro/actions/runs/51495265584/job/159140696313), rewizja d134ea155a70ab3f7f0d53b2b632f153a3183b36. Log z 02:54:09 UTC: Testing manuscripts/MSC-CR-P03/tests; Ran 33 tests in 0.507s; OK. Python 3.12.3 według logu joba. Krok testów manuskryptów SUCCESS; indywidualny kod wyjścia procesu i wersja SciPy dla P03 nie są jawnie rozliczone w dostępnym dowodzie. Cały job CANCELLED, zatem nie jest to pozytywny odbiór integracyjny. Wynik 33/33 dotyczy wyłącznie wskazanej rewizji, przed dodaniem enumeratora i czterech jego testów. Aktualny zestaw 37 testów wymaga odrębnego potwierdzenia. T02 PARTIAL; brak wyników właściwej symulacji.

## Ścieżka publikacyjna do zgłoszenia

**Zakres:** modelowanie sieciowe. Bramka wejściowa: T04; niezależne strumienie, homofilia i wspólna ekspozycja; inferencja tylko warunkowa względem modelu. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
