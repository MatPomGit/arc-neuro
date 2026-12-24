# ROADMAP — MSC-CR-P08

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować nieujawnione założenia i jakość bezpośredniego uzasadnienia ucznia, nie transfer odroczony. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | GO ([macierz dowodów](protocol/coding.md)) |
| T02 | Opracować rubrykę kodowania naturalnych promptów i uzasadnień; niezależni koderzy, test zgodności i anonimizacja. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | PARTIAL ([protokół](protocol/coding.md)); ocena treściowa i zgodność niezweryfikowane |
| T03 | Po zgodach zebrać odpowiedzi według ustalonego zadania; zapewnić ochronę danych małoletnich. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | BLOCKED |
| T04 | Analizować liczbę założeń i jakość uzasadnienia z kontrolą zagnieżdżenia, długości i poziomu edukacji. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: T02, ocena treściowa i zgodność rzeczywistych koderów. Test zgodności rzeczywistych koderów i ocena treściowa wymagają udokumentowanego wykonania; nie rozpoczynać T03 bez zgód. T01: 6 zweryfikowanych rekordów DOI i decyzja GO wyłącznie metodologiczna (2026-12-13). Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

T02 (2026-12-13): [punktacja i metryki](analysis/t02_scoring.py), [fikcyjny bank i testy](analysis/test_t02_scoring.py). Python 3.13.5, `python -m unittest -v test_t02_scoring` w katalogu analysis: 11/11 PASS po korekcie błędnej wartości oczekiwanej ICC z -2 na -3 (MSR=MSC=0; MSE=8; n=3). Blob kodu `c4db9b79e5258a34823cbf1350e84d655550e116`, testów `66e7b9a626cb7232f1a31f53c867f15252658302`; oba zgodne ze zdalnym odczytem. Pięć fikcyjnych przypadków, brak danych empirycznych. Testy obejmują punktację, braki, degenerację, kappa binarną i liniowo ważoną oraz ICC(A,1), nie bootstrap CI ani rzeczywistą rzetelność. Przy braku miary zwracane None, nie zero. T02 PARTIAL; brak niezależnej oceny treściowej, ocen koderów i autoryzacji badań. Nie uruchamiać T03. CI nowego HEAD wymaga weryfikacji.

T02 (2026-12-13): [bootstrap klastrowy](analysis/t02_bootstrap.py), [testy](analysis/test_t02_bootstrap.py). Python 3.13.5, polecenie `python -m unittest -v test_t02_bootstrap` w katalogu analysis: 7/7 PASS (0,191 s); istniejący kod punktacji bez zmian, blob c4db9b79e5258a34823cbf1350e84d655550e116 zgodny z lokalną kopią. Zdalnie potwierdzono blob implementacji 7bc2a547e2f275ddd7d11af7e01065ab04b54994 i testów 80326f93169ac6eeb0a65875fcd151671436eaa2. Dane wyłącznie fikcyjne, 2000 replik, seed 808. Dwa klastry mieszane: kappa 0, CI [-1,1], 2000/2000 estymowalnych; dwa jednorodne klastry: kappa 1, 1003/2000 estymowalnych, CI nie raportować; trzy klastry: 1927/2000, CI [1,1]. Próg 95% estymowalnych replikacji jawnie dopisano do protokołu, nie jest dowodem pokrycia. Przegląd techniczny: całe klastry z powtórzeniami, uporządkowanie ID, braki zachowane, brak imputacji i niezależny seed; zakres ograniczony do metryk zgodności, bez oceny H1. T02 PARTIAL z uwagi na niezależną ocenę treściową i rzeczywistą zgodność koderów. Nie rozpoczynać T03. CI dokładnego HEAD i rewizji merge wymaga weryfikacji.

E3.0/E4.0 (2026-12-13): [recenzja](https://github.com/MatPomGit/arc-neuro/pull/141#pullrequestreview-6320747484). Historyczne CI [49117952642](https://github.com/MatPomGit/arc-neuro/actions/runs/49117952642): HEAD 469daafe24d6b3d244e29e2efd0c74a86f58b57a i testowy MERGE 197e5c8f82a44cb4d3b61284d12746e0fa19e000, oba 18/18 PASS i kompilacja PDF. E4.0: ujednolicenie study.yaml, study.md i main.tex, prospektywna reguła redukcji modelu oraz dwa dodatkowe testy bootstrapu (nieidealna zgodność, degeneracja i próg 95%). Wyniki nowego CI wymagają odczytu; wcześniejsze CI nie waliduje zmienionej rewizji. T02 nadal PARTIAL, brak zgód i oceny empirycznej; nie uruchamiać T03.


## Decyzja audytu 2026-12-13

Wybrano prospektywnie uczniów dwóch sąsiednich poziomów edukacji (klasy VII–VIII, orientacyjnie 13–15 lat), a nie mieszaninę młodzieży i dorosłych. Sześć krótkich zadań z trzech domen (po dwa: ocena informacji, interpretacja danych, decyzja z ograniczeniami), z kluczem koniecznych przesłanek wspólnych dla strategii, losowa kolejność i ten sam dostęp do AI; niezależne uzasadnienie bez AI. Pilotaż 40 (20 na klasę) odrębny od próby głównej, z pełnym podwójnym kodowaniem. Główny estymand i rubryka pozostają bez zmian. Roboczy cel planowania: częściowa korelacja 0,20 w uproszczonym modelu niezależnych osób; przy trzech stopniach swobody współzmiennych przybliżenie Fishera daje 197 kompletnych osób, z 15 procent braków scenariusz 240 rekrutowanych (120 na klasę). Nie jest to moc modelu mieszanego. Przed zamrożeniem symulować docelowy współczynnik i pokrycie z rzeczywistym rozkładem p, Q, zagnieżdżeniem w uczniach, szkołach i zadaniach oraz brakami; szkoła jako klaster wnioskowania przy wieloszkolnym projekcie, a przy niewielu szkołach ograniczyć wniosek do badanych placówek. Najmniejsze wystarczające N w wielokrotnościach 20, bez strojenia efektu na pilotażu. Ocena treści, zgodność koderów, zgody i ochrona danych małoletnich pozostają warunkami.

E4.0 R02: model ustalonego banku zadań i szkół, klastrowanie szkół w inferencji i QA; 240 + 40 pozostaje scenariuszem do kalibracji. [Protokół](protocol/coding.md). Bez nowych danych i zamrożenia.

22.12.2026: uzupełniono manuskrypt 0.1.3 o pełną operacjonalizację rubryki i formalizację istniejącego modelu. Protokół i bramki bez zmian; T02 PARTIAL, brak empirycznej kwalifikacji. Źródła Erduran i in. (2004) oraz Bastani i in. (2025) potwierdzono ponownie.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T05; liczba założeń i jakość uzasadnienia z kontrolą długości, zagnieżdżenia i poziomu edukacji. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

2026-12-24: [PR #220](https://github.com/MatPomGit/arc-neuro/pull/220), wcześniejszy HEAD `7cd269dba25ce184a3671a42dbdc08157926211c`, CI 51501154797 SUCCESS. W I02 wyeliminowano pragmatyczną dwuznaczność słowa „tylko”: komunikat o środzie jawnie nie podaje informacji o czwartku; klucz i rubryka pozostają bez zmian. Niezależna kontrola arytmetyczna: D01 60% vs 50%, C01 A, C02 B (35/50/30 minut do terminu). Python 3.12.16: 5/5 lokalnych testów banku PASS; SHA-256 `a1c8343be1ea81afd35dc0e1a123b992295c04c9508247321e182a5a0ab233d0`. T02 PARTIAL; niezależna ocena koderów, pilotaż i zgody nadal NOT_RUN. Nowy HEAD wymaga CI; nie zmieniono H1, danych ani protokołu.

24.12: po dwóch ocenach modelowych rozdzielono C01/C02 na atomowe przesłanki (K=2), doprecyzowano I02/D01 i rubrykę, równoważne dowody i NA. 6/6 testów strukturalnych PASS w Pythonie (izolowane wykonanie w pamięci na zaktualizowanym banku). T02 PARTIAL; panel ludzi, pilotaż i zgody nadal NOT_RUN; H1 bez zmian.

**Odbiór zgodności z roadmapą (2026-12-24):** T02: [rubryka](protocol/coding.md) rozróżnia atomowe przesłanki, równoważne dowody i NA; sześć zadań, zachowany H1. PARTIAL; następnie ocena treściowa i zgodność rzeczywistych koderów, przed T03. [CI 51543132868](https://github.com/MatPomGit/arc-neuro/actions/runs/51543132868), HEAD `2f55d123a33486a00411319907e5b9095be4b078`: oba zadania HEAD/merge i kompilacja PDF PASS; dowód dotyczy rewizji przed aktualizacją roadmapy.
