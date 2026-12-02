# ROADMAP: MSC-ADHD-P09. Odporność ekologiczna pomiaru recovery między urządzeniami i kontekstami

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: [MSC-ADHD-P05](../MSC-ADHD-P05/ROADMAP.md), [plan programu](../../ROADMAP.md#adhd). Sprawdź bieżący stan i dowody przed wykonaniem; nie powielaj Issues. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P09 | Macierz dowodów i GO/NO-GO | brak | GO |
| T02 | Zdefiniować niezmienniczość recovery między urządzeniami i kontekstami oraz dopuszczalny błąd. | Zapisane definicje, estymand i plan analizy | T01 GO | NOT_VERIFIED |
| T03 | Przygotować wspólny replay i testy perturbacji częstotliwości, jakości oraz synchronizacji. | Reprodukowalny kod Python, konfiguracja i testy | T02 | BLOCKED |
| T04 | Oddzielnie kwalifikować każde urządzenie; po zgodach porównać sparowane warunki. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | BLOCKED |
| T05 | Ocenić zgodność i granice generalizacji, nie utożsamiać korelacji ze zgodnością. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T02, projekt definicji, estymandu i planu analizy. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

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
| [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex) | ST-07 NOT_VERIFIED; aplikacja i biblioteki planowane według karty, rzeczywistej integracji nie potwierdzono. Dwa urządzenia, ich wersje, dostęp do wspólnego epizodu i niezależnej referencji nieustalone. Brak danych, N, zamrożonego progu i protokołu. |
| [#45](https://github.com/MatPomGit/arc-neuro/issues/45) | Otwarte; brak potwierdzenia etyki, zgód, ochrony danych i bezpieczeństwa. NO-GO dla rekrutacji i akwizycji. |

### Decyzja T01

GO dla dokumentacyjnego T02 po odbiorze E5; IDEA / DEFER bez zmian. NO-GO dla pomiarów, deklaracji niezmienniczości, samodzielnej publikacji i kwalifikacji sprzętu do czasu dowodów. T02 ma zachować istniejący kontrast H1, wspólne epizody i jednostki, uzasadnić uprzednio margines dopuszczalnej rozbieżności, raportować także bezwzględną zgodność osobno w obu kontekstach oraz pełne mianowniki. Zmiana mediany rozbieżności bliska zeru nie oznacza dobrej zgodności: oba konteksty mogą mieć duży błąd. Obie metody mają mierzyć tę samą operacyjnie zdefiniowaną wielkość; nie utożsamiać EEG z powrotem behawioralnym. Niezależna referencja potrzebna do oceny trafności, nie do samej oceny zgodności. Kontrast median warunkowy względem ważnych par; jawne mianowniki i brak zgodnych par, reguły w T02. Współbieżny pomiar powinien obserwować ten sam epizod bez wymuszania dwóch różnych zachowań; jeżeli urządzenia wymagają osobnych reakcji, porównanie wymaga odmiennego projektu. W T03 korzystać z istniejących kontraktów i kodu referencyjnego, bez kopiowania aplikacji; najpierw wspólne syntetyczne zdarzenia, potem perturbacje i niezależna kwalifikacja w T04. Nie dobierać progu na danych właściwych. Oddzielić fizyczną synchronizację, zmianę zachowania i braki pomiaru. Jeżeli P04 lub P01 zawiera identyczne pytanie i estymand, zintegrować wynik zamiast mnożyć publikacje, po decyzji właściciela.

E4 F01–F04: [E3](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6146295431). [E5](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6146334375): odbiór dokumentacyjny F01–F04 PASS na HEAD b6f27dea920e0f3730735532c35df7ce63c1de38. T01 GO, T02 NOT_VERIFIED, T03–T06 BLOCKED. Kontrola statyczna kryteriów i limitu PASS; bez ponownej kwerendy. P04 UNAVAILABLE. audit-live i lokalne walidatory NOT_RUN; wcześniejszy DNS bez logu P09. CI #46831651481 IN_PROGRESS w chwili odczytu; CI HEAD i merge oraz odbiór PR nadal wymagane. WIP: jeden PR, dwie gałęzie z main. Bez akwizycji, kosztów i publikacji.
