# ROADMAP — MSC-CR-P05 — Wspólne wsparcie i selektywność polegania na poradach AI

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Rewizja zakresu 24.12.2026, zgodnie z decyzją o niskokosztowej ścieżce metodologicznej. Zachowano [pierwotny plan empiryczny](https://github.com/MatPomGit/arc-neuro/tree/b1f56ee863c8a325df4067081013df4ec035552f/manuscripts/MSC-CR-P05/ROADMAP.md) jako DEFER i jego dowody historyczne. Nie zmieniono statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt odrębności i wykonalności | Porównanie metod pomiaru, udokumentowany wkład metodologiczny | brak | GO |
| T02 | Zdefiniować estymandy i generator syntetyczny | Jawna prawda generatora, parametry, wagi, kryteria wsparcia, ziarna i testy | T01 GO | READY |
| T03 | Zaimplementować niezależną kwalifikację estymatorów | Porównanie surowych miar, warunkowych ilorazów i standaryzacji, testy i próby braku wsparcia | T02 | BLOCKED |
| T04 | Zamrozić protokół benchmarku | Scenariusze, kryteria niepewności, niezależne ziarna i manifest | T03 | BLOCKED |
| T05 | Wykonać benchmark i analizę wrażliwości | Bias, RMSE, pokrycie, błąd I, nieestymowalność i MCSE | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T02, ustalić dokładne parametry c/e i przesunięcia pozycji, niezależne ziarna oraz testy przed generowaniem Z. Po recenzji #217 przyjęto wybór binarny, zmianę U przy c≠e, G przy c+e>0. Nowa siatka N=60/102/162/222/300 daje pełne trójki; odrzucono bootstrap pojedynczych osób oraz komplikację resamplingu niepełnego bloku. T03: bootstrap 999 całych bloków/grupę, próg 95% estymowalnych dla przedziału; prawda warunkowa względem banku (średnie ryzyka marginalne po osobach). T04: zamrozić reguły i rozliczać I/K, C/K, C/I, R/K, R/I (I wydane przedziały, K wszystkie próby, C pokrycie, R odrzucenia przy null); brak wsparcia bez imputacji, bias/RMSE z mianownikiem estymowalnych punktów. REVISE, bez badań z ludźmi.

## T01. Dowody i historyczna decyzja

Pełna [macierz dowodów T01 i poprzednie decyzje T02](https://github.com/MatPomGit/arc-neuro/tree/b1f56ee863c8a325df4067081013df4ec035552f/manuscripts/MSC-CR-P05/ROADMAP.md) pozostają dostępne. W aktualnym zakresie podstawą jest [Schemmer i in. 2023](https://publikationen.bibliothek.kit.edu/en/1000158077): dwa odrębne składniki adekwatnego polegania. Wkład P05 ma dotyczyć identyfikacji kontrastu przy nierównych mianownikach i pokryciu banku. P01/P07 dotyczą jakości dowodu i tonu, P02/P06 transferu lub szkolenia, P08 jakości uzasadnień. Dalsze porównanie metod i źródeł przed zamrożeniem; nie deklarować bezwzględnego pierwszeństwa. Dawne źródła rozwojowe pozostają motywacją, nie dowodem trafności benchmarku. Empiryczny protokół i jego zgody pozostają DEFER. Audit-live UNAVAILABLE; nie wykonano bootstrap.py --mode audit-live.

## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T06; benchmark syntetyczny i granice identyfikacji, bez wniosków rozwojowych. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

2026-12-24: PR #217, Python 3.12.16: 6/6 testów lokalnych PASS. Diagnostyka odrzuca niespójny przydział tej samej osoby do grup oraz raportuje trafność bazową i mianowniki także dla zgodnych prób i brakującej odpowiedzi końcowej. Testy: bieżące wsparcie jest nadal opisowe, nie kwalifikacją GLMM. T02 READY, T03 BLOCKED, bez danych; CI 51504010219 HEAD+merge PASS.

Analiza braków: surowe ryzyko w komórce ograniczono przez n/(d+m) i (n+m)/(d+m), gdzie n to przejścia, d obserwowane niezgodności, m brakujące wyniki. Brak wszystkich obserwacji nie daje wsparcia, a przedział [0,1] nie jest estymatą punktową. 9/9 testów Python PASS; 75 konfiguracji, w tym 464 niepuste uzupełnienia. To diagnostyka, nie standaryzacja GLMM ani kwalifikacja liczebności.

## T02: ekran wsparcia (2026-12-24)

[Generator](support_screen.py), [wyniki](support_screen.json), [testy](test_support_screen.py): 20 000 badań syntetycznych (4 scenariusze × 5 N × 1000), seedy z drzewa 20261224. Zrównoważone bloki trzyosobowe: każda pozycja dwukrotnie/blok, 8 zadań i 4 poprawne porady w domenie losowane niezależnie od odpowiedzi. Intercepty skalibrowano marginalnie do założonych trafności; osoba i wspólna pozycja mają efekty losowe. Liczono obecność obserwowanej niezgodności dla każdej z 36 pozycji w każdej z sześciu komórek.

| Scenariusz | N=60 | 100 | 160 | 220 | 300 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Trafność równa 0,70, SD=0,4 | 559 | 947 | 998 | 1000 | 1000 |
| Równa, SD=0,8; 10% MCAR | 74 | 501 | 834 | 960 | 983 |
| 0,55/0,70/0,85, SD=0,4 | 53 | 536 | 914 | 987 | 998 |
| Różna, SD=0,8; 10% MCAR | 1 | 84 | 406 | 646 | 823 |

Liczby oznaczają replikacje z pełnym wsparciem banku z 1000. W ostatnim scenariuszu przy N=300 dolna granica Wilsona wyniosła 0,798, a kwantyl 5% najmniejszej liczby obserwacji w komórce pozycja×grupa×porada wyniósł 0 mimo ok. 400 obserwacji w najmniej licznej całej komórce. Kwantyl 95% największej szerokości granic surowego S przy brakach wyniósł 0,225. Nie kwalifikowano mocy ani inwariancji; najpierw dostosować trudność banku bez doboru na danych końcowych, nie zwiększać automatycznie N. Ekran nie obejmuje generowania Z, dopasowania GLMM ani minimalnych progów liczebności. Python 3.12.16/NumPy 2.3.5, 14/14 testów PASS (5 nowych, niezależna kwadratura i zgodność z surowym trial_support). SHA-256 JSON `cad58966336a467199f50eed25cb097db7709a77af185c0f0363fd630488b93f`. Powtórzenie identyczne bajtowo. T02 READY, T03 BLOCKED, PROSPECTIVE.

## Decyzja metodologiczna i ścieżka niskokosztowa (2026-12-24)

**Wybór: artykuł metodologiczny o wspólnym wsparciu i selektywności polegania na poradach AI; badanie rozwojowe DEFER.** Pełne porównanie 3 grup wieku wymaga kwalifikacji DIF, 60 osób w pilotażu i osobnych zgód; nawet 300/grupę dało 823/1000 pełnego wsparcia w niekorzystnym scenariuszu, dolna Wilson 0,798, granice braków p95 0,225. Nie zwiększać mechanicznie N, nie zamieniać dzieci na dorosłych pod tym samym pytaniem. Dane wtórne tylko gdy zawierają początkową decyzję, poprawność porady, końcową decyzję, wiek i porównywalny bank. Rewizję rodzaju pracy zapisano 24.12.2026; wykorzystać ekran 20 000 badań, wygenerować Z przy tych samych S i różnych c/e, porównać naiwne uśrednianie zmian z warunkową selektywnością i marginalną standaryzacją wspólnego banku przy heterogeniczności, DIF i brakach. Raportować bias, pokrycie, błąd I, odsetek niewspartych komórek; niezależne seedy. Wyłącznie własności metody i granice identyfikacji, nie rozwój dzieci. Jeśli wkład odrębny niepotwierdzony, HOLD zamiast kolejnej publikacji. [ADEMP](https://doi.org/10.1002/sim.8086).

Nie zmienia statusów naukowych ani zgód. Rewizja zapisana w main.tex, study.md i study.yaml; dalszy benchmark niewykonany; koszt publikacji sprawdzić w PUB1.
