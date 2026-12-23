# ROADMAP: MSC-ADHD-P09. Selektywna utrata danych a zgodność pomiaru czasu powrotu do celu: analiza syntetyczna

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: [MSC-ADHD-P05](../MSC-ADHD-P05/ROADMAP.md), [plan programu](../../ROADMAP.md#adhd). Sprawdź bieżący stan i dowody przed wykonaniem; nie powielaj Issues. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P09 | Macierz dowodów i GO/NO-GO | brak | GO |
| T02 | Zdefiniować niezmienniczość recovery między urządzeniami i kontekstami oraz dopuszczalny błąd. | Zapisane definicje, estymand i plan analizy | T01 GO | GO |
| T03 | Przygotować wspólny replay i testy perturbacji częstotliwości, jakości oraz synchronizacji. | Reprodukowalny kod Python, konfiguracja i testy | T02 | GO |
| T04 | Oddzielnie kwalifikować każde urządzenie; po zgodach porównać sparowane warunki. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | GO |
| T05 | Ocenić zgodność i granice generalizacji, nie utożsamiać korelacji ze zgodnością. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T05 po kwalifikacji, zgodach i danych; cykl zakończony. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01: audyt wykonalności i odrębności (2026-12-02)

Właściciel naukowy: Mateusz Pomianek. IDEA / DEFER pozostaje bez zmian. Ryzyko R1 dokumentacyjne. Base main: 13a51a9e9018313f85d8d7fdb938a6e1acff3009; źródła repozytorium odczytano na HEAD PR #112 a18abd5732875c35c0ea308787837175491994f8. Odczyt katalogu, AGENTS.md, dokumentacji programu, study.md, study.yaml i main.tex potwierdzony. W study.md wynik nieokreślony, ale main.tex i study.yaml zawierają roboczy kontrast median bezwzględnych rozbieżności czasu wznowienia między kontekstami; T02 ma usunąć rozbieżność opisów, nie zmieniać H1 bez uzasadnienia.

### Macierz dowodów literaturowych

E3/E4, 02.12.2026: ponowna celowana weryfikacja 10 rekordów i jednego dodatkowego precedensu. Zapytania: identyfikatory PMID/DOI poniżej, autorzy i tytuły, "contextualized cognition". PubMed, strony wydawców i rekordy instytucjonalne; metadane, abstrakty i dostępne fragmenty. Brak pełnego logu wyszukiwania E2; nie przypisuje się mu wstecz weryfikacji E3/E4. Nie jest to przegląd systematyczny.

| Źródło | Dowód i znaczenie dla P09 |
| --- | --- |
| [Bland i Altman (1986)](https://pubmed.ncbi.nlm.nih.gov/2868172/), źródło już cytowane | Zgodność to różnice pomiarów, nie korelacja. |
| [Bland i Altman (2007)](https://pubmed.ncbi.nlm.nih.gov/17613642/) | Powtarzane pary u tych samych osób wymagają uwzględnienia zależności; nie traktować epizodów jako niezależnych osób. |
| [Bridges i in. (2020)](https://doi.org/10.7717/peerj.9414) | Zewnętrzny pomiar dokładności czasu platform eksperymentalnych; sam zegar aplikacji nie wystarcza do fizycznej kalibracji. |
| [Anwyl-Irvine i in. (2021)](https://doi.org/10.3758/s13428-020-01501-5) | Dokładność i precyzja różnią się zależnie od konfiguracji platformy, przeglądarki i systemu. |
| [Pronk i in. (2020)](https://pubmed.ncbi.nlm.nih.gov/31823223/) | Benchmark czasu na ekranach dotykowych i klawiaturach; błąd zależy od konfiguracji. |
| [Nicosia i in. (2023; online 2022)](https://doi.org/10.3758/s13428-022-01925-1) | Bezpośredni precedens techniczny: 26 smartfonów, Android/iOS, łączna latencja 35–140 ms; sama ocena opóźnień BYOD nie stanowi nowości. |
| [Passell i in. (2021)](https://pubmed.ncbi.nlm.nih.gov/33954913/) | Wolniejsze czasy na urządzeniach mobilnych w porównaniach obserwacyjnych; nie oddzielają całkowicie urządzenia od doboru osób. |
| [Sliwinski i in. (2018; online 2016)](https://pubmed.ncbi.nlm.nih.gov/27084835/) | N=219, powtarzane zadania mobilne; rzetelność między osobami i wewnątrz osób to różne wielkości, nie dowód wymienności dwóch urządzeń. |
| [Cognitive EMA (2023)](https://doi.org/10.2196/45028) | Przerwania wiązały się silniej z dokładnością niż z czasem reakcji; związki nie dowodzą przyczynowości. |
| [ANAM UltraMobile (2025, wydanie)](https://pubmed.ncbi.nlm.nih.gov/39271299/) | Dokładność czasu reakcji na tabletach: kolejny bliski precedens kwalifikacji urządzeń, nie walidacja recovery. |
| [Contextualized cognition (2026; online 2025)](https://doi.org/10.1080/13854046.2025.2534720) | 190 dorosłych, EMA 14 dni; związki kontekstu z wykonaniem, nie zgodność równoczesnych pomiarów recovery. |

Wniosek: nie wykazano pierwszeństwa. Potencjalnie odrębny wkład to ilościowe oszacowanie, jak kontekst zmienia zgodność dwóch pomiarów tego samego epizodu powrotu do celu, a nie kolejny benchmark opóźnień, korelacja czasów ani dowód kliniczny.

### Macierz odrębności i wykonalności

| Źródło | Ustalenie |
| --- | --- |
| [P01: BYOD](../MSC-ADHD-P01/contracts/docs/byod_cross_device_benchmark_protocol.md), [telemetria](../MSC-ADHD-P01/contracts/docs/telemetry_specification.md) | P01 już obejmuje benchmark techniczny, deterministyczny replay i kwalifikację kontekstu. P09 korzysta z tych kontraktów, nie duplikuje ich. P01 rozróżnia T_pre, T_rec i T_total, czas wejścia i potwierdzenia, brak, nieważność oraz cenzorowanie. |
| [P05](../MSC-ADHD-P05/ROADMAP.md) | T1/T2 PARTIAL, T3 LOCAL_TESTED na wcześniejszej rewizji, brak sprzętowego GO, nierozstrzygnięte okna i synchronizacja. P05 dotyczy estymatora EEG, P09 zgodności między urządzeniami; nie zakładać, że EEG jest referencją prawdy. |
| P04 | Wskazany w study.md, odczyt study.md i main.tex na HEAD zwrócił 404; brak wpisu P04 w katalogu i brak wyników wyszukiwania Issues dla MSC-ADHD-P04 w E4. Odrębność UNAVAILABLE, nie zakładać nieistnienia pracy. |
| [S02](../MSC-ADHD-S02/main.tex), [P10](../MSC-ADHD-P10/main.tex), [R01](../MSC-ADHD-R01/main.tex) | Schemat i replay, estymacja przy cenzorowaniu oraz przegląd miar są komplementarne. Nie powielać tych wyników jako samodzielnej nowości P09. |
| [P07](../MSC-ADHD-P07/study.md), [P08](../MSC-ADHD-P08/study.md) | Efekt podpowiedzi i odroczony transfer to inne pytania; wspólny materiał nie jest niezależną replikacją. |
| [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex) | ST-07 NOT_VERIFIED; aktualny stan komponentów w raporcie T04. Sprzęt, niezależna referencja, dane, N i zamrożony protokół niepotwierdzone. |
| [#45](https://github.com/MatPomGit/arc-neuro/issues/45) | Otwarte; brak potwierdzenia etyki, zgód, ochrony danych i bezpieczeństwa. NO-GO dla rekrutacji i akwizycji. |

### Decyzja T01

IDEA / DEFER; NO-GO dla pomiarów i publikacji. Metody: [study.md](study.md). Odrębność P01/P04 do rozstrzygnięcia przed publikacją.

T01: [E3](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6146295431), [E5](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6146334375). F01–F04 PASS dokumentacyjne na HEAD b6f27dea920e0f3730735532c35df7ce63c1de38. P04 UNAVAILABLE. audit-live NOT_RUN; CI HEAD i merge oraz odbiór PR wymagane.

## T02 (2026-12-02)

Projekt T02: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex). H1 bez zmian; ważone mediany, bootstrap, marginesy 500/250 ms i statusy braków. R1 dokumentacyjne, przyszła analiza R2. Brak zatwierdzenia progów, sprzętu, N i zgód. Kontrola statyczna PASS.

E4 T02: [E3](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6146425108). F01–F03: Hoeffding, wspólny horyzont 20000 ms, bramki 90%/5%, flaga STOP, kontrola degeneracji D, wersja 0.2.1.

E5 T02: [odbiór](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6146467386) na HEAD 26aa668a756cce434df5e576bf16d02a61590870. F01–F03 PASS dokumentacyjne; T02 GO. Hoeffding przy wszystkich sukcesach wymaga n>=738 dla dolnej granicy 0,95; wykonalność progu do T04, nie docelowe N. CI #46833431463 w toku; audit-live NOT_RUN.

## T03 (2026-12-02)

[Replay](analysis/replay.py), [config](analysis/replay_config.json), [testy](tests/synthetic/test_replay.py), [dowody E2/E4](results/T03_REPLAY.md). E4: F01–F03, 0.1.1, 11/11 testów, 13 scenariuszy, 2 identyczne raporty, 4/4 bloby. [E5](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6146613922): F01–F03 PASS, T03 GO syntetyczne. Bez walidacji fizycznej, R2.

## T04 (2026-12-02)

[Raport wykonalności](results/T04_FEASIBILITY.md) 0.1.1: F01–F02, [E3](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6146675372). G1–G6, A/B/R, 15+5 prób. [E5](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6146708306): T04 GO tylko dla raportu; T05–T06 BLOCKED. #45 OPEN, bez sprzętowego PASS i danych. Zachowano PR #112; wznowienie wg sekcji 5 raportu.

22.12.2026: dodatkowy benchmark syntetyczny przy T03, bez odblokowania T05/T06 empirycznych. 20 bloków po 25 okazji/kontekst. Selektywne maskowanie 8% opóźnionych par redukuje obserwowany D z 1000 do 0 ms, granice pełnego śladu [0,1000]; rzadki błąd ukrywa 8% niezgodności przy warunkowym udziale 1. Granice [0,92,1]. Osobny binarny odbiór niezależnego bloku: 59/59 sukcesów daje jednostronną dokładną dolną granicę .95049, inny estymand niż Hoeffding i nie N ludzi. 11 wcześniejszych testów PASS, dokładny replay JSON i mała enumeracja PASS. Brak sprzętowego GO, zgód i nowego badania ludzi; T05/T06 nadal BLOCKED.

22.12.2026: wyczerpująca enumeracja 476 konfiguracji, 476/476 prawd w granicach identyfikacji; 148 konfiguracji z dostępnością ≥90%, 2 ukrycia i 1 zawyżenie mediany oraz 4 pozorne przekroczenia punktowego progu zgodności. Opracowano zwarty tekst metodologiczny zamiast planu przyszłego badania. Nie zmieniono empirycznej bramki T05/T06 ani statusu DEFER.

22.12.2026: 15/15 testów syntetycznych oraz 8 testów strukturalnych i ARC PASS; odtworzenie raportu identyczne bajtowo. Tectonic 0.17.0/Biber 2.17, 5 stron A4, 5/5 wizualnie zweryfikowanych, 6 odniesień APA, brak overfull/undefined/missing glyphs. Odbiór naukowy i ostateczny wybór kanału publikacji pozostają odrębne; empiryczne T05/T06 BLOCKED.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** analiza metodologiczna / syntetyczna. Bramka wejściowa: T06; dopuścić samodzielny artykuł tylko o selektywnych brakach i granicach, bez wniosków o ludziach; walidacja empiryczna nadal DEFER. Obecne odroczenie/HOLD pozostaje w mocy; kolejne etapy możliwe tylko po dopuszczeniu odpowiedniego zakresu przez właściciela.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
