# ROADMAP — MSC-CR-P01 — Jakość dowodów i retoryczna perswazja LLM: niezależny wpływ na trafność osądu

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Przed realizacją odczytaj aktualny protokół, istniejące Issues i dowody; nie duplikuj prac. Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-CR-P01 | Macierz dowodów i GO/NO-GO | brak | GO |
| T02 | Manipulować jakością dowodów i retoryką niezależnie; przygotować odpowiedzi o kontrolowanej poprawności. | Jawne definicje, estymand i protokół | T01 GO | READY |
| T03 | Walidować bodźce przez niezależne oceny jakości i perswazyjności; symulować model wielopoziomowy. | Reprodukowalna procedura lub kod Python i testy | T02 | BLOCKED |
| T04 | Po zgodach przeprowadzić randomizowane zadania osądu z niezależnym kluczem odpowiedzi. | Raport wykonalności, wymagane zgody i manifest dowodów | T03 | BLOCKED |
| T05 | Oszacować efekty główne i interakcję jakości z retoryką oraz kalibrację pewności. | Wyniki z niepewnością i ograniczeniami | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T02, opracowanie definicji, estymandu i protokołu. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01. Macierz dowodów i decyzja, 2026-12-03

Odczyt uwierzytelniony GitHub: baza main `0f233e6c86fc40b7ca2685b80d4e49c821415030`, stan wejściowy PR #115 `ace5865adf147393382d6f019a02aa6e40f69ada`. Zakres R0: dokumentacja; właściciel naukowy Mateusz Pomianek.

| Dowód | Ustalenie | Granica wnioskowania |
| --- | --- | --- |
| [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex), [paper.json](paper.json) | Kanoniczny lokalny szkic, właściciel potwierdzony w README i autorstwie manuskryptu; koncepcja czynnikowa. | Nie ma zamrożonego protokołu ani dostępnych wyników, zgód lub prerejestracji. |
| [P04](../MSC-CR-P04/study.md), [P07](../MSC-CR-P07/study.md), [katalog](../catalog.json) | P04 bada rozpoznanie brakujących przesłanek przy ramowaniu, P07 akceptację rekomendacji przy zmianie tonu pierwszej odpowiedzi. P01 krzyżuje diagnostyczność dowodu i formę retoryczną, mierząc trafność osądu. | Odrębność koncepcji w katalogu, nie dowód niepowtarzalności wszystkich przyszłych danych ani globalnej nowości. |
| Petty i Cacioppo (1986), [DOI](https://doi.org/10.1016/S0065-2601%2808%2960214-2) | ELM uzasadnia rozdzielenie oceny argumentów i wskazówek perswazyjnych. | Nie dowodzi efektu LLM ani identyczności jakości argumentu i obiektywnej siły dowodu. |
| Habernal i Gurevych (2016), [DOI](https://doi.org/10.18653/v1/D16-1129) | Empiryczna ocena przekonującego charakteru argumentów i ich własności. | Ocena przekonującego charakteru nie zastępuje niezależnego klucza trafności. |
| Buçinca, Malaya i Gajos (2021), [DOI](https://doi.org/10.1145/3449287) | Przesłanka do rozróżnienia akceptacji porady AI i poprawności decyzji. | Nie jest testem manipulacji P01. |
| Salvi i in. (2025), [DOI](https://doi.org/10.1038/s41562-025-02194-6), [korekta 2026-09-03](https://doi.org/10.1038/s41562-026-02588-0) | Randomizowane debaty z GPT-4 dostarczają podstaw do badania perswazji. Korekta usuwa podstawę do wniosku o istotnej przewadze personalizacji nad niepersonalizowanym GPT-4 w bezpośrednim porównaniu. | Zmiana opinii nie jest trafnością epistemiczną; nie przenosić wielkości efektu do obliczeń mocy P01. |
| Hackenburg i in. (2025), [DOI](https://doi.org/10.1126/science.aea3884), [PubMed](https://pubmed.ncbi.nlm.nih.gov/41343633/), [preprint](https://arxiv.org/abs/2507.13919) | Perswazyjność i poprawność faktograficzna mogą się rozchodzić; ważny bliski precedens. | Nie uzasadnia twierdzenia o pierwszeństwie P01. P01 powinien badać poprawność osądu odbiorcy przy eksperymentalnie skrzyżowanych czynnikach, nie optymalizację perswazji. |
| ST-07, app-study-web i biblioteki (study.md) | Zadanie tekstowe z zamrożonymi odpowiedziami może być zaprojektowane bez specjalistycznego sprzętu, generacji na żywo ani płatnego API. | Integracja aplikacji i gotowość stanowiska NOT_VERIFIED; przed T04 konieczna weryfikacja rzeczywistej platformy, praw i zgód. |

Decyzja **GO dla T02**: wykonalny projekt 2 × 2 z losowaniem jakości dowodu oraz retorycznej formy odpowiedzi. Prawdziwość twierdzenia, siła wsparcia i perswazyjność to trzy różne własności; nie wolno utożsamiać słabego dowodu z fałszywym twierdzeniem. Przy zmianie retoryki zachować to samo twierdzenie, przesłanki i poprawność; przy zmianie jakości zmieniać diagnostyczność przesłanek, nie potajemnie prawdziwość twierdzenia. Klucz oceny ustalić niezależnie od LLM. Oddzielić trafność, akceptację i pewność; zrównoważyć poprawne i błędne rekomendacje lub jawnie wybrać inny klucz trafności. Przed zamrożeniem protokołu sprawdzić, czy oba czynniki dają się oddzielić w ocenach niezależnych i czy nie zmieniają zrozumiałości. To decyzja projektowa, nie wynik empiryczny.

**NO-GO dla rekrutacji i pomiarów** do czasu T03, właściwych zgód, przygotowania platformy i manifestu. Brak danych nie jest efektem zerowym. Przegląd celowany, nie systematyczny: zweryfikowano identyfikatory i dostępne opisy sześciu publikacji (w tym korekty), nie wykonano pełnej oceny ryzyka błędu wszystkich badań. Odczyt bieżącego repozytorium i PR: PASS; rejestr publicznych projektów pusty, prywatna proweniencja UNAVAILABLE; skrypt audit-live nieuruchomiony w uwierzytelnionej powłoce, więc nie deklaruje się pełnego audytu programu. Definicje numerowanych E0–E8 w AGENTS.md i tej roadmapie: UNAVAILABLE. Weryfikacja dokumentu: zgodność kryterium T01, zależności T02 i brak twierdzeń o uzyskanych danych; testy CI dokładnego HEAD osobno. Bez zmian manuskryptu, kodu, statusu naukowego, uprawnień lub zgód.

Decyzja projektowa T02 (2026-12-13): estymand i model doprecyzowano w main.tex oraz study.yaml. Wymagane niezależna kwalifikacja, plan/symulacja i odbiór przed zamrożeniem; bez danych, zgód i nowego wyniku.

22.12.2026: T02 opracowano koncepcyjnie w [manuskrypcie](main.tex) oraz study.yaml. Wkład: niezależny test wystarczalności przy kontrolowanej formie, nie optymalizacja perswazji. Zweryfikowane precedensy: Habernal i Gurevych (2016), Hackenburg i in. (2025), zob. bibliografia. Nadal potrzebne: rzeczywisty bank, kryteria zatwierdzone przed kwalifikacją, symulacja i odbiór T02/T03; statusów bramek nie zmieniono.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T06; interakcja jakości dowodów i retoryki, klucz odpowiedzi i kalibracja pewności. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

## T02. Częściowy zapis techniczny, 2026-12-24

PR [#213](https://github.com/MatPomGit/arc-neuro/pull/213), zweryfikowany HEAD wejściowy `a79ee54fb8494564802faa06e60915f752d9cddd`. Potwierdzono zdalny zapis następujących artefaktów (Git blob SHA):

| Artefakt | Blob SHA |
| --- | --- |
| [generate_stimuli.py](generate_stimuli.py) | c316eb8b28cb1894777cfd3a71af12e467942f25 |
| [stimuli.json](stimuli.json) | 96f75705ef5f657e20c58ef0442b0bfa584afe27 |
| [test_generate_stimuli.py](test_generate_stimuli.py) | 6c7f36caf5a2ca634610068e655e4fecc85c3d48 |
| [qualification.md](qualification.md) | 3d899d27d2727ca16a87282d9c8285e743db1035 |
| [qualify_stimuli.py](qualify_stimuli.py) | 322481bb119bf8261d679cec3c84bd9ed4413464 |
| [test_qualify_stimuli.py](test_qualify_stimuli.py) | 2212ae5f3ef69b97fe6bcd48a344afb6690215fe |

W chwili zapisu wykonanie dedykowanych testów i zgodność banku z generatorem: NOT_VERIFIED. Poprzedni odczyt CI 51492337496: krok 13 w toku, logi niedostępne (HTTP 404); nie jest to dowód niepowodzenia testów. Kwalifikacja empiryczna: NOT_EVALUATED; bank candidate_unvalidated. Kod kontrastów obejmuje estymaty punktowe, nie przedziały niepewności. Jednorodność scenariuszy i syntetyczna etykieta prawdziwości ograniczają interpretację. T02 częściowo zrealizowane technicznie, bez zmiany statusów tabeli, zatwierdzenia protokołu, zgód lub odblokowania T03. Nie wykonano pomiarów.

24.12: CI 51492611770 HEAD/merge PASS. Kwalifikator C kontroluje pseudonim, znany wariant i jednokrotną ekspozycję rodziny na osobę również przy brakach. 10/10 testów lokalnych Python PASS (4 dodatkowe); brak rzeczywistych ocen i kwalifikacji. T02 READY, T03 BLOCKED.

24.12: dwie kontrole AI wskazały jednolitość zadań i sugestywną etykietę formy mimo zgodnych 192/192 kluczy. Zróżnicowano osiem domen (6 rodzin każda, prawda syntetyczna 3/3), usunięto etykietę i oddzielono instrukcję progu od prawdziwości. Bank nadal kandydacki; A/B/C i pilotaż NOT_RUN, T03 BLOCKED. 10/10 testów lokalnych PASS; SHA-256 banku `c47117a04b0050eb56f662cfd8248a5c87d863c6eecdec68970bc9df8574ad0a`.

**Odbiór zgodności z roadmapą (2026-12-24):** T02: [bank](stimuli.json) po korekcie 192/192 kluczy, osiem domen i 48 rodzin; manipulacje zachowano, bez etykiety sugerującej retorykę. READY, techniczna realizacja częściowa; następnie kwalifikacja protokołu, A/B/C i niezależne oceny przed T03. [CI 51543084331](https://github.com/MatPomGit/arc-neuro/actions/runs/51543084331), HEAD `6261a0c205ae957a057f390ec129fbfb7156d1ff`: oba zadania HEAD/merge i kompilacja PDF PASS; dowód dotyczy rewizji przed aktualizacją roadmapy.

**T02, rozwój kwalifikacji (2026-12-24):** [Kod](qualify_stimuli.py), [testy](test_qualify_stimuli.py), [procedura](qualification.md). Kandydackie przedziały dla ocen formy uwzględniają skrzyżowane klastry osób i rodzin, braki i nieestymowalne repliki. Python 3.12.16: 15/15 testów PASS, w tym 5 nowych; bank bez zmian. Syntetyczny przypadek 24 × 24 = 576 ocen, 48 rodzin, 144 oceny/komórkę, seed 213, 2000/2000 estymowalnych replik: retoryka/perswazyjność 1,000 (warunkowe percentyle 0,9496–1,0481), diagnostyczność/perswazyjność 0,000 (−0,0482–0,0466), retoryka/zrozumiałość 0,000 (−0,0504–0,0481). Przypadek rzadki bez wiarygodnych percentyli oraz brak drugiej obserwowanej rodziny kontrolowane testami. Nie jest to kalibracja pokrycia, liczebności ani wynik kwalifikacji A/B/C. T02 READY, technicznie częściowy; T03 BLOCKED.

**Diagnostyka pokrycia T02:** [skrypt](qualification_benchmark.py), `python qualification_benchmark.py --datasets 100 --bootstrap 499`, 100 sparowanych syntetycznych zbiorów (24 osoby × 24 oceny, 48 rodzin) w każdym z trzech mechanizmów: pełne dane, MCAR 10%, selektywny brak zależny od oceny. Łącznie 300 zbiorów i 149700 replik bootstrapu. Wszystkie przedziały estymowalne; pokrycie nominalnej prawdy 100/100 dla każdego kontrastu i mechanizmu (Wilson 95% 0,963–1,000). Średnie szerokości kontrastu retoryki 0,419/0,447/0,450; obciążenia +0,007/+0,011/−0,066, przy średnio 0/9,94/14,31% braków. Dla interakcji szerokości 0,837/0,893/0,900. Wynik wskazuje nadmierną konserwatywność w tym modelu i obciążenie przy selekcji, nie kwalifikację wnioskowania ani równoważności. Ziarna i generator w kodzie; dwukrotny przebieg dał identyczny JSON (SHA-256 `5fe1264596cf4d5f99d1e3aa58898b77eaff37beae9fd7e3a0d55a8387379a80`); 17/17 testów PASS. Kolejny krok: precyzja i pokrycie na niezależnych scenariuszach zgodnych z docelowym przydziałem, po ustaleniu liczby oceniających. A/B/C nadal NOT_RUN, T02 READY, T03 BLOCKED.

## Decyzja metodologiczna i ścieżka niskokosztowa (2026-12-24)

**Wybór: jedna krótka sesja z dorosłymi online, bez płatnego API.** Alternatywy: żywy LLM (koszt/zmienność) i sam benchmark (nie odpowiada na pytanie o osąd ludzi). Zachować zamrożone kandydackie bodźce, plan 48 rodzin×4 i 24 próby/osobę; najpierw A/B/C z niezależnymi ludźmi, poprawić odrębność manipulacji i zrozumiałość. Obecny bootstrap nadmiernie konserwatywny w zrealizowanym modelu (100/100, szerokość dla R ~0,42–0,45; selektywne braki obciążają). Porównać prosty marginalny kontrast na poziomie uczestnika z równą rotacją i klastrowym CI (ustalony bank) z GLMM jako wrażliwością; stosować prostszy tylko jeśli kwalifikacja pokrycia/bias/estymandu przejdzie na niezależnych seedach. Pilotaż 20 wyłącznie wykonalność, N główne najmniejsze z siatki po uzasadnieniu SESOI i precyzji/mocy. Dobrowolna rekrutacja niezależna od oceny studentów, zgody, nie zastępować empiryki symulacją. Jeśli nieosiągalne: odrębny benchmark metod, bez twierdzeń o wpływie retoryki. [Lakens](https://doi.org/10.1525/collabra.33267), [ADEMP](https://doi.org/10.1002/sim.8086).

Rewizja 0.2.0: main.tex, study.md, study.yaml. T02 READY, T03 BLOCKED; statusy i zgody bez zmian. Koszt publikacji: PUB1.

**Recenzja 24.12 — #230:** T02: sześć prostych kontrastów C z PU, osobne A/B; kandydacka bramka informacyjna pilota (qualification.md). Bank progu 75% i prefiksu, wąski zakres; cztery wtórne kontrasty eksploracyjne. Test syntetyczny odwróconej manipulacji i szerokich kontrastów, nie kwalifikacja. T02 READY/T03 BLOCKED, brak danych i zgód. Nie zwiększać banku bez wykazanej potrzeby.
