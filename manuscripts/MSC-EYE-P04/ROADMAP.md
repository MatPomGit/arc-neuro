# ROADMAP — MSC-EYE-P04

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: IDEA_DEFINED; bez zmiany statusu ani zgód. Przed realizacją uzgodnić aktualne Issues, protokół i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować korzyść podpowiedzi i koszt błędnej interwencji; sprawdzić odrębność od EYE-P03 i AFFECT-P06. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | GO (analiza obliczeniowa) |
| T02 | Porównać polityki stałą, reaktywną i selektywnie wstrzymującą podpowiedź na identycznych zadaniach; symulować błędy gaze. | Jawny protokół, mierzalne kryteria, reprodukowalny kod Python i testy | T01 GO | PARTIAL |
| T03 | Po GO i zgodach ocenić sprawność zadania, zbędne podpowiedzi i kalibrację decyzji; raportować kompromis ryzyko–pokrycie. | Raport dowodów, niepewności i ograniczeń; wymagane zgody | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: kwalifikacja metrologiczna P02/P03 i protokół empiryczny; bez rekrutacji przed wymaganymi zgodami. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: doprecyzowano estymand i walidację w main.tex i study.yaml; bez zmiany statusu, odbioru T01 i zgód. Wymagana kwalifikacja referencji, planu i sprzętu przed akwizycją.

E4.0 R04: stały mianownik okazji, postępowanie po zakończeniu, przerwaniu i awarii oraz zawężenie wniosku do H1/H2. [Plan](main.tex). Bez nowych danych i kwalifikacji.


### T01 — źródła i rozdzielenie poziomów analizy

- [Krafka i in. (2016)](https://openaccess.thecvf.com/content_cvpr_2016/html/Krafka_Eye_Tracking_for_CVPR_2016_paper.html), s. 2182 (wyniki walidacji): metrologia kamery mobilnej i znaczenie kalibracji, bez oceny użyteczności podpowiedzi.
- [Horvitz (1999)](https://doi.org/10.1145/302979.303030), sekcja Expected Utility and Thresholds for Agent Action: decyzja zależy od prawdopodobieństwa potrzeby i kosztów działania/zaniechania. Wkład P04 to audyt konkretnych kryteriów H1/H2 i konsekwencji selekcji bramki, nie nowość ogólnej teorii decyzji.
- [Lee i See (2004)](https://doi.org/10.1518/hfes.46.1.50_30392): właściwe poleganie na automatyzacji. Nie badano tu zaufania użytkowników.
- [Źródłowy projekt gry](https://github.com/MatPomGit/arc-xr/blob/0e225fa6c659ecc2b41ac021df3051619e067070/docs/pomysl_badawczy_mobile_gaze_adaptive.md), §§ 4–6: wybór dotykiem, bez wskazówek w warunku statycznym, ta sama reguła w pozostałych dwóch warunkach, różniących się bramką jakości.
- [EYE-P03](../MSC-EYE-P03/study.md) dotyczy makro-F1 regionów i abstencji klasyfikatora; P04 dotyczy skutków polityki interfejsu. [AFFECT-P06](https://github.com/MatPomGit/arc-ai/blob/2122655cfc6df93317c8442c7a5e537b40bcd084/manuscripts/MSC-AFFECT-P06/study.yaml) w arc-ai bada regulator trudności z ograniczonym krokiem i martwą strefą względem celu okienkowej skuteczności, nie wydawanie podpowiedzi przy stałej trudności. Wspólne są bramkowanie i parowanie strumieni; różne aktory, straty, hipotezy i scenariusze. Nie powiela się jego wyników ani kodu. GO tylko do analizy obliczeniowej, bez deklaracji kompletności przeglądu, pomiarów i publikacji.

### T02 — benchmark 1.1.0

- [Kod](analysis/policy_benchmark.py), [wyniki](results/policy-benchmark.json); NumPy 2.3.5, niezależne ziarna kwalifikacyjne i testowe. Uruchomienie z katalogu manuskryptu: `python analysis/policy_benchmark.py --out results/policy-benchmark.json`. 4096 prób kwalifikacji, 8192 wspólne próby testowe, 10 scenariuszy × 6 polityk; 491 520 testowych przebiegów polityk.
- Dokładna rekurencja pochłaniania: 420/420 porównań pól z symulacją, maksymalne odchylenie 2,503 SE Monte Carlo; odrębna implementacja JavaScript potwierdziła 480/480 zagregowanych wartości dokładnych (maks. różnica 3,33e-16); testy jednostkowe 6/6 PASS, JSON identyczny w drugim przebiegu.
- H1/H2 spełnione w 10/10 konfiguracjach przez wybraną bramkę, także przez tryb bez podpowiedzi. Ukończenie względem reaktywnej: w 8/10 mniej, 1/10 bez różnicy, 1/10 więcej. Przy łącznym przesunięciu pokrycie potrzebnych okazji 6,10%, ukończenie −23,74 p.p. względem reaktywnej; w sprzyjającym bramce +14,69 p.p.
- T02 PARTIAL: kwalifikacja rzeczywistych pomiarów jakości i interfejsu pozostaje otwarta. Zachować H1/H2, dodatkowo kwalifikować koszt abstencji i użyteczność względem obu komparatorów. Minimalna implementacja i pomiar metrologiczny przed badaniem użytkowników. Brak danych ludzi.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** metody symulacyjne / HCI. Bramka wejściowa: T04; odrębność po kalibracji, porównanie z time-only/reactive/static; nie twierdzić o rzeczywistej skuteczności użytkowej bez danych. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
