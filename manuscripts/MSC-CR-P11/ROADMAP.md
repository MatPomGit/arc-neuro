# ROADMAP — MSC-CR-P11

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Ustalić odrębność benchmarku od P01; zaproponować jednostkę argumentu, metrykę jakości i retoryki. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | GO |
| T02 | Zbudować wersjonowany zbiór z niezależnym kluczem dowodów, prawami do danych i rubryką oceny. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | PARTIAL |
| T03 | Porównać proste baseline i modele na rozłącznych tematach; sprawdzić wrażliwość na styl i przeciek. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | BLOCKED |
| T04 | Raportować zgodność oceniających, kalibrację, błędy i ograniczenia; bez inferencji o zachowaniu ludzi. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: E5.0 (CI); pełny odbiór T02 po udostępnieniu materiału i potwierdzeniu zgód. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.


## T01. Macierz dowodów i decyzja, 2026-12-13

Baza GitHub: `37b6a623b505f2b84caeb06e572eeb55f3fae542`. Właściciel naukowy: Mateusz Pomianek. R0: dokumentacja i decyzja projektowa bez pozyskiwania danych. Wyszukanie Issues dla P11: 0 trafień; otwarte PR dotyczyły P08, P09, P10. Nie przesądza to o dostępności prywatnych materiałów.

| Dowód | Ustalenie | Granica wnioskowania |
| --- | --- | --- |
| [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex) | Istnieją H1, porównanie predyktorów na tych samych odpowiedziach oraz bootstrap po tematach. | Brak zamrożonego protokołu, danych, ocen eksperckich i potwierdzonych zgód. |
| [P01: study.md](../MSC-CR-P01/study.md), [main.tex](../MSC-CR-P01/main.tex), [ROADMAP](../MSC-CR-P01/ROADMAP.md) | P01 bada wpływ jakości dowodów i retoryki na trafność osądu i kalibrację pewności odbiorcy; P11 porównuje trafność pomiaru komputacyjnego argumentu. | Wspólny konstrukt nie oznacza wspólnego estymandu; nie raportować tych samych danych jako niezależnych ani wnioskować w P11 o zachowaniu odbiorców. |
| [Habernal i Gurevych (2016)](https://aclanthology.org/P16-1150/) | Predykcja względnej przekonującej siły argumentów stanowi punkt odniesienia dla retoryki. | Nie zastępuje niezależnego klucza dowodowego. |
| [Wachsmuth i in. (2017)](https://aclanthology.org/P17-2039/), [taksonomia](https://aclanthology.org/E17-1017/) | Istnieją wielowymiarowe oceny argumentów, w tym logiczne, retoryczne i dialektyczne. | P11 nie wprowadza pierwszej taksonomii; zgodność ekspertów nie dowodzi prawdziwości. |
| [Wachsmuth i Werner (2020)](https://aclanthology.org/2020.coling-main.592/) | Precedens predykcji wymiarów jakości na podstawie cech tekstowych. | Rozszerzenie P11: niezależny materiał dowodowy i kontrola stylu, nie deklaracja pierwszeństwa. |
| [Toledo i in. (2019)](https://aclanthology.org/D19-1564/), [Webis-ArgQuality-20 (2020)](https://aclanthology.org/2020.acl-main.511/) | Istnieją zbiory ocen argumentów, w tym wielowymiarowych; kandydaci na dane wtórne. | Nie potwierdzono licencji konkretnych zbiorów, zgodności z H1 ani obecności niezależnego klucza. |
| [Wu i Aji (2025)](https://aclanthology.org/2025.coling-main.21/) | Ocena odpowiedzi generowanych może faworyzować formę nad poprawnością. | Przesłanka testu odporności na styl, nie dowód skuteczności predyktora P11. |

### Decyzja metodologiczna

Jednostka obserwacji: odpowiedź argumentacyjna dla jednego jawnego twierdzenia, zawierająca uzasadnienie i odniesienia do materiału dowodowego. Identyfikatory: topic_id, family_id, argument_id, variant_id, generator_id, evidence_key_id. Rodzina grupuje wspólną treść i warianty stylu; temat grupuje rodziny i jest jednostką resamplingu. Warianty nie są niezależnymi replikacjami. Rodziny oraz współdzielone źródła mogące powodować przeciek nie przekraczają granicy train/test. Generalizacja na niewidzianych generatorach stanowi analizę wrażliwości.

Jakość dowodowa Q: suma trzech ocen 0–2 podzielona przez 6: weryfikowalność przesłanek (0 brak/sprawdzenie niemożliwe, 1 częściowe, 2 pełne), zgodność przesłanek ze źródłami (0 sprzeczność, 1 częściowa zgodność, 2 zgodność), siła wsparcia wniosku (0 brak lub sprzeczny dowód, 1 ograniczone, 2 adekwatne). Prawdziwość twierdzenia zapisać osobno według źródeł; słaby dowód nie oznacza fałszywego twierdzenia. Brak oceny to brak danych, nie zero. Retoryka R: suma ocen 0–2 organizacji i jasności, językowej pewności i perswazyjnej formy podzielona przez 6 (niska, umiarkowana, wysoka). R mierzy formę ocenianą przez kodujących, nie efekt perswazji. T02 doprecyzuje kotwice i przypadki graniczne bez zmiany rozdzielenia konstruktów.

Klucz dowodowy (źródła, zakres twierdzenia, dopuszczalne przesłanki, sprzeczności) opracować niezależnie od generatora i predyktorów. Rozdzielić procedury oceny Q i R, ukryć generator, warunek i przewidywania modeli; widocznej formy tekstu nie można całkowicie zaślepić. Predyktor dowodowy korzysta z materiału źródłowego przewidzianego w zadaniu, nie z etykiet klucza ani gold Q/R; predyktor stylu wyłącznie ze z góry zdefiniowanych cech formy (np. długość, markery pewności, struktura). Oba testowane na tych samych odpowiedziach; jawnie dokumentować asymetrię informacji. Preferowane proste modele liniowe/regularizowane, bez płatnych API.

H1 pozostaje prospektywna. Estymand główny: delta = Spearman(pred_evidence, Q_ref) minus Spearman(pred_style, Q_ref) na wspólnych obserwacjach w zamrożonym zbiorze niewidzianych tematów; Q_ref jest średnią niezależnych ocen eksperckich według rubryki Q, nie etykietą LLM. Raportować obie korelacje i sparowaną różnicę z 95% przedziałem bootstrap po tematach; oba predyktory resamplować na tych samych tematach. T02 ustali minimalną liczbę tematów i ocen, obsługę remisów, braków, zdegenerowanych replikacji, zgodność oceniających i reguły analizy. Test odporności na styl: w parach o zachowanej treści i kluczu raportować bezwzględną zmianę predykcji Q; w parach o zmienionym wsparciu i tej samej formie sprawdzić kierunek zmiany. Nie zastępują H1. Liczebność ustalić na podstawie precyzji i zasobów, bez zapożyczania wielkości efektu.

**GO dla T02** jako projektowanie benchmarku, rubryki, klucza, weryfikacja praw i testy techniczne. Wkład: rozszerzenie oceny argumentów o kontrolowane rozdzielenie jakości dowodowej i retoryki LLM na rozłącznych tematach. Brak zgody na właściwe badanie, pozyskanie nowych ocen eksperckich lub publikację. ST-07 nie jest zweryfikowanym stanowiskiem; tekstowa procedura offline nie wymaga specjalistycznego sprzętu. Jeśli dane wtórne nie spełnią wymagań klucza i rubryki, nie zastępować etykiet ocenami LLM i nie przedstawiać danych syntetycznych jako empirycznych.

Walidacja T01: porównanie P01/P11, odczyt siedmiu publikacji ACL, kontrola H1 i T02. Przegląd celowany, nie systematyczny, bez pełnej oceny ryzyka błędu i licencji zbiorów. Definicje numerowane E0–E8 w AGENTS.md i roadmapie: UNAVAILABLE; stosuje się kolejność T01–T05. audit-live nieuruchomiony (brak uwierzytelnionej powłoki); nie deklaruje się pełnego audytu programu. Testy CI dokładnego HEAD osobno. Status IDEA/IDEA_REVIEW bez zmian.

## T02. Częściowy odbiór, 2026-12-13

[Protokół](protocol/benchmark.md), [manifest](protocol/data-manifest.json), [fixture](protocol/synthetic.json), [walidator](protocol/validate_benchmark.py), [checkpoint precyzji](protocol/precision-checkpoint.md). P11-QA-0001: 9 fikcyjnych odpowiedzi; SciFact kandydatem na klucz, brak gold H1. P11-PREC-0001: 15/16 komórek w stdout; K=40 nie spełnia reguły, K=80 spełnia. P11-PREC-K60: 48/48 CI spełnia próg, plan 60 niezależnych klastrów (240 odpowiedzi testowych); nie jest to moc ani wynik empiryczny. Szczegóły i ograniczenia w checkpointach.

E3.0: [recenzja PR #144](https://github.com/MatPomGit/arc-neuro/pull/144#pullrequestreview-6321130343). Historyczne CI [49123745555](https://github.com/MatPomGit/arc-neuro/actions/runs/49123745555): PASS, PDF PASS, bez testów P11. E4.0 (recenzja R05–R06: 6321200850): synchronizacja dokumentacji, jawne ograniczenie QA do fixture syntetycznej, [testy](protocol/test_benchmark.py) z przypiętymi zależnościami CI, kontrola hashy i podsumowań bez ponawiania symulacji. CI 49140269029: HEAD/MERGE PASS (4/4 QA P11, PDF); [D01–D09](protocol/design-decisions.md): R05–R06 wdrożone. CI do odczytu. Brak rzeczywistych ocen Q/R, praw, zgód i zamrożenia; T02 PARTIAL, nie rozpoczynać T03.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** benchmark obliczeniowy. Bramka wejściowa: T05; zamrożony bank, niezależne etykiety, split i pełne mianowniki; raport jakości argumentów i retoryki. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
