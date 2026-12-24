# ROADMAP — MSC-AR-P24 — Długotrwałe używanie agenta jako regulatora emocji a własne strategie samoregulacji

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Powiązane zadania: Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Przed realizacją odczytaj aktualny protokół, Issues i dowody; nie duplikuj istniejących prac. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-AR-P24 | Macierz dowodów i GO/NO-GO | brak | PASS |
| T02 | Zdefiniować korzystanie z agenta jako regulatora oraz niezależne strategie samoregulacji. | Jawne definicje i kryteria, zapisane w protokole | T01 GO | PARTIAL |
| T03 | Zaprojektować pomiary podłużne, kontrolę wyjściowych różnic i symulację braków. | Reprodukowalna procedura, źródła lub kod Python i testy | T02 | BLOCKED |
| T04 | Opracować bezpieczny protokół obserwacyjny lub warunkowy eksperyment bez wymuszania zależności. | Raport i dowody, wymagane zgody jeśli dotyczy | T03 | BLOCKED |
| T05 | Oszacować zmiany strategii i alternatywne wyjaśnienia; nie wyciągać wniosków przyczynowych z samej korelacji. | Wyniki, niepewność i ograniczenia | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T02, operacjonalizacja ekspozycji i samodzielnych strategii; GO dotyczy wyłącznie opracowania protokołu. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01: macierz dowodów i decyzja (2026-12-03)

Przegląd celowany, niesystematyczny (zapytania: AI chatbot emotional dependence longitudinal; chatbot emotion regulation strategies; regulatory flexibility; cognitive offloading). Odczyt opisów i abstraktów, nie pełna ekstrakcja wszystkich badań.

| Źródło | Znaczenie dla P24 | Granica wnioskowania |
| --- | --- | --- |
| [Risko i Gilbert (2016)](https://doi.org/10.1016/j.tics.2016.07.002) | Odciążanie poznawcze jako analogia teoretyczna | Nie dowodzi odciążania emocjonalnego ani jego szkodliwości |
| [Bonanno i Burton (2013)](https://doi.org/10.1177/1745691613504116) | Repertuar strategii jest jednym z komponentów elastyczności regulacji | Liczba strategii nie mierzy adekwatności kontekstowej ani skuteczności |
| [Fang i in. (2025), preprint](https://arxiv.org/abs/2503.17473) | Czterotygodniowe badanie kontrolowane, N=981; większe dobrowolne użycie wiązało się z gorszymi wskaźnikami psychospołecznymi | Intensywność użycia nie była randomizowana; wynik nie jest dowodem H1 P24 |
| [Badanie stylów odpowiedzi AI (2026), PMID 42774417](https://pubmed.ncbi.nlm.nih.gov/42774417/) | Randomizowane porównanie stylów odpowiedzi, N=380; odrębne pomiary samoskuteczności, jakości strategii i regulacji bez AI | Krótkoterminowy eksperyment, nie dowód zmiany repertuaru w życiu codziennym |
| [Dai i in. (2026)](https://doi.org/10.2196/98450) | Metaanaliza opublikowana 2 grudnia 2026: w podzbiorze randomizowanym g=0,22, 95% CI od -0,14 do 0,58; niewielka pewność i rzadkie długie obserwacje | Bardzo niska pewność GRADE; brak podstaw do przyjęcia szkodliwości lub korzyści a priori |

Proweniencja: [arc-xr, koncepcja 18](https://github.com/MatPomGit/arc-xr/blob/b4ce48ab1761801457fb9e8b343d141bf4a1e754/docs/pomysly.md) potwierdza pytanie o zmianę własnych strategii wskutek długotrwałego używania agenta. To koncepcja, nie zamrożony protokół.

Odrębność: [MSC-AR-P16](https://github.com/MatPomGit/arc-neuro/blob/0f233e6c86fc40b7ca2685b80d4e49c821415030/manuscripts/MSC-AR-P16/main.tex) bada randomizowane polityki adaptacji trudności oraz wznowienie zadania po wyłączeniu adaptacji. P24 bada naturalną zmienność użycia agenta i repertuar samodzielnie stosowanych strategii w kolejnym tygodniu. Katalog sprawdzono również pod kątem prac o regulacji przywiązania i kalibracji polegania na AI. Odrębność pytań i wyników głównych jest dokumentacyjna; niezależności przyszłych prób nie potwierdzono. Nie deklaruje się bezwzględnej nowości.

Wykonalność: prospektywny dzienniczek zdarzeń i tygodniowa agregacja, bez budowy aplikacji XR lub zależności od niezweryfikowanej aparatury ST-03. Rejestrować wszystkie kwalifikujące się sytuacje, także bez AI, aby ustalić mianowniki. Ryzyka: selekcja użycia przez nasilenie stresu i wcześniejszą samoregulację, współwystępujące wsparcie ludzi, różna liczba okazji do strategii, nierejestrowane zdarzenia, rezygnacja i zmiany modelu AI. Nie utożsamiać braku wpisu z brakiem strategii. Zależność czasowa i kontrola poprzedniego wyniku nie identyfikują efektu przyczynowego.

Decyzja T01: GO dla dalszego projektu obserwacyjnego, NO-GO dla rekrutacji, akwizycji i eksperymentalnego wymuszania polegania na AI. T02 powinno zdefiniować ekspozycję w tygodniu t, samodzielność i klasy strategii w tygodniu t+1, regułę kodowania oraz rozróżnienie tygodni bez zdarzeń i braków. Zgody, dane i status naukowy bez zmian. Audit-live NOT_RUN; pełne definicje E0–E8 w AGENTS.md i roadmapie UNAVAILABLE. Kontrola dokumentacyjna obejmuje źródła, zgodność H1 z main.tex i zależności T01/T02; pełne testy repozytorium i CI nowego SHA niepotwierdzone.

Decyzja projektowa T02 (2026-12-13): estymand i model doprecyzowano w main.tex oraz study.yaml. Wymagane niezależna kwalifikacja, plan/symulacja i odbiór przed zamrożeniem; bez danych, zgód i nowego wyniku.

22.12.2026: rozwinięto definicje, operacjonalizację i plan T02/T03 w main.tex, w tym model ograniczonego repertuaru, braki i zależności czasowe. Wang (2026), DOI 10.3389/fpsyg.2026.1950163: krótkoterminowy eksperyment, nie walidacja H1. Statusy zachowano: kwalifikacja, symulacja i zgody niepotwierdzone.


24.12.2026: [rubryka operacyjna T02](measurement.md) zawiera sześć klas, reguły samodzielności i agregacji oraz dziewięć syntetycznych przypadków referencyjnych. Audyt statyczny potwierdza zgodność z main.tex i study.yaml; przypadki nie stanowią wyników walidacji koderów. T02 PARTIAL: wymagane powiązanie z protokołem, kwalifikacja i testy; CI i kompilacja niepotwierdzone. T03 pozostaje BLOCKED. Bez zamrożenia protokołu, zmiany zgód lub statusu naukowego.

## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T06; zmiany strategii i alternatywne wyjaśnienia; brak przyczynowości z samej korelacji. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

## T02: implementacja bramki agregacji (2026-12-24)

[Kontrakt](measurement.md), [implementacja](analysis/p24_aggregation.py), [testy](analysis/test_p24_aggregation.py), [raport](analysis/test_report.md). Wydzielono agregację z fixture testowego, dodano walidację kodów, rozdzielono nieobserwowalność wskaźników i zaimplementowano kandydackie reguły kompletności 6/7 oraz wrażliwości 7/7 z main.tex. 21/21 testów PASS, w tym 125 kombinacji możliwych rozstrzygnięć porównanych z pełnym wyliczeniem. Bez danych uczestników, walidacji koderów, zamrożenia i zgód. T02 PARTIAL, T03 BLOCKED; CI bieżącego HEAD i odbiór metodologiczny pozostają wymagane.

## T02: kandydat diagnostyki zgodności koderów (2026-12-24)

[Implementacja](analysis/p24_agreement.py) i [testy syntetyczne](analysis/test_p24_agreement.py). Dla każdej klasy i samodzielności osobno rozliczono tablicę 2×2, odsetek zgodności, kappa Cohena, liczbę par i braków; niekodowalny wpis nie jest zerem. Stałe kodowanie przez dowolnego kodera jest operacyjnie niekwalifikowalne, nawet gdy klasyczna kappa może mieć wartość numeryczną. Bootstrap losuje całe osoby z powtórzeniami (kandydacko 2000 replik, jawne ziarno), zachowuje wszystkie wpisy wylosowanej osoby i raportuje liczbę nieestymowalnych replik. Percentyle warunkowe dla estymowalnych replik nie są bramką akceptacji. Testy obejmują kontrprzykłady z dokładnie znanymi tablicami, niekompletność, brak zmienności i grupowanie osób. Odbiór dokładnego HEAD `2f1098ec18f8ecc23290b2fd95101ba00c1e868d`: Python 3.12.16, 27/27 testów agregacji i zgodności PASS, CI [51499414091](https://github.com/MatPomGit/arc-neuro/actions/runs/51499414091) HEAD/merge PASS. Przy odrębnym syntetycznym przypadku dwóch osób (trzy pary 00, dwie pary 11), punktowa kappa=1; z 2000 replik klastrowych tylko 1024 miały estymowalną kappa, a 976 nie. Przykład uzasadnia obowiązek raportowania liczby replik nieestymowalnych; nie potwierdza jakości kodowania. Wciąż konieczna ocena niezależnych koderów na dopuszczonym pilotażu i ustalenie wymaganej liczby estymowalnych replik; T02 PARTIAL, T03 BLOCKED, bez danych, zamrożenia i zgód.

24.12: po dwóch niezależnych kontrolach AI rozszerzono przypadki referencyjne C10–C17 o brakujące klasy, rozróżnienie zamiaru i czynności, niejasną funkcję oraz istotne i nieistotne użycie AI. Wszystkie sześć klas ma przykład. To oczekiwania syntetyczne, nie oceny ludzi ani kappa; T02 PARTIAL, T03 BLOCKED.

**Odbiór zgodności z roadmapą (2026-12-24):** T02: [17 przykładów referencyjnych](measurement.md) pokrywa sześć klas i przypadki niejednoznaczne; korekty zgodne z definicjami ekspozycji i samodzielności. PARTIAL do niezależnego kodowania i oceny zgodności; T03 BLOCKED. [CI 51543213883](https://github.com/MatPomGit/arc-neuro/actions/runs/51543213883), HEAD `3b4eaf1fd882ee5ca5bb77c0e3ad53e56275c9f9`: oba zadania HEAD/merge i kompilacja PDF PASS; dowód dotyczy rewizji przed aktualizacją roadmapy.
