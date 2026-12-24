# ROADMAP — MSC-ATTACH-P06

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues tylko dla konkretnych usterek, blokad i wspólnych zależności. Nie przyznaje nowych zgód.

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zmienia statusu naukowego ani zgód. Powiązany [plan programu](../../ROADMAP.md#attachment-dynamics), nie stanowi dowodu ani zezwolenia. Przed realizacją uzgodnić aktualne Issues i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Utrzymać IDEA_REVIEW; zdefiniować bliskość i autonomię oraz konteksty, odróżnić od teorii P01. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | PASS (GO dla T02; dowody poniżej) |
| T02 | Porównać modele jednowymiarowy i dwuwymiarowy, symulować identyfikowalność i niezmienniczość. | Jawny protokół, metryka i plan analizy; kod Python, jeśli dotyczy | T01 GO | NOT_VERIFIED (wykonalne syntetycznie) |
| T03 | Po GO ocenić dostępność legalnych danych, a ewentualne badanie po zgodach; raportować rozdzielność konstruktów i niepewność. | Raport z dowodami, niepewnością i ograniczeniami | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: T02, protokół i syntetyczna ocena identyfikowalności oraz inwariancji; bez akwizycji danych. Statusy nie cofają potwierdzonych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01. Macierz dowodów i decyzja o wykonalności

Wersja 0.1.0, 2026-12-03. Właściciel naukowy: Mateusz Pomianek. Odczyt P06 (main.tex, study.md, study.yaml, references.bib) i P01 (sections/03_framework.tex, sections/06_falsification.tex, ROADMAP.md) na SHA 1d15cb30730f4a2f148c2b633f608e2e1a6b3e95; baza PR: 0f233e6c86fc40b7ca2685b80d4e49c821415030. Przegląd celowany, nie systematyczny. A = abstrakt i metadane PubMed; FT = dostępny tekst pełny, sprawdzono wskazane ustalenia, nie odtwarzano analiz.

| Dowód | Wniosek dla P06 | Ograniczenie |
| --- | --- | --- |
| Patrick, Knee, Canevello i Lonsbary (2007), JPSP 92(3), 434-457, [DOI](https://doi.org/10.1037/0022-3514.92.3.434), A | SDT rozróżnia autonomię, więź i kompetencję; trzy badania wiążą zaspokojenie potrzeb z funkcjonowaniem relacji. | Nie utożsamiać całej potrzeby więzi z chwilową bliskością; nie jest to test H1 ani H2 P06. |
| Kluwer, Karremans, Riedijk i Knee (2020), PSPB 46(4), 603-616, [DOI](https://doi.org/10.1177/0146167219867964), [FT](https://pmc.ncbi.nlm.nih.gov/articles/PMC7057354/) | W trzech badaniach współwystępowanie więzi i autonomii wiązało się z konstruktywnym reagowaniem; autonomia nie oznacza niezależności ani dystansu. | Bezpośredni konkurent dla ogólnej tezy o rozdzielności; nie daje dowodu przewagi modelu pomiarowego na nowych osobach w obu kontekstach P06. |
| Knee, Lonsbary, Canevello i Patrick (2005), JPSP 89(6), 997-1009, [DOI](https://doi.org/10.1037/0022-3514.89.6.997), A | Autonomiczna motywacja relacyjna wiąże się z reakcjami na nieporozumienia i satysfakcją po konflikcie. | Motywacja do pozostawania w związku nie jest identyczna z chwilową swobodą wyboru; brak porównania modeli P06. |
| [P01, sekcja 03](../MSC-ATTACH-P01/sections/03_framework.tex), Relational state and target | P01 już proponuje dwa współrzędne stanu i celu oraz sprzężenie regulacyjne; jawnie odróżnia autonomię od niskiej bliskości. | P06 nie może przypisywać sobie nowości samej reprezentacji dwuwymiarowej ani testować mechanizmu dynamicznego P01 na statycznych winietach. |

### Definicje i granice konstruktu

Bliskość: subiektywnie odczuwana więź emocjonalna z partnerem w danej sytuacji, nie częstość kontaktu, wsparcie jako zachowanie ani globalna satysfakcja ze związku. Autonomia: subiektywna zgodność działania z własną wolą i możliwość wyboru bez odczuwanej presji, nie samodzielność, unikanie lub fizyczne oddalenie. Są to oceny stanów w winietach, a nie cechy przywiązania. Dopuszczalne są wszystkie cztery kombinacje wysokiego/niskiego poziomu obu konstruktów. Rozdzielność oznacza odrębną informację pomiarową, a nie korelację równą zero.

Konteksty zgodne z main.tex: konflikt (rozbieżność preferencji partnerów) i codzienna decyzja (zwykły wybór bez jawnego sporu). W każdym kontekście skrzyżować dostępność wsparcia i swobodę decyzji w układzie 2 x 2. Wsparcie i swoboda są bodźcami, nie wskaźnikami latentnymi; ich skutki mogą się nakładać. Nie zakładać skuteczności manipulacji ani wyłączności ścieżek. H2 wymaga porównywalnej skali efektów i uprzedniej operacjonalizacji kontrastu.

P06: pytanie o predykcyjną rozdzielność ocen bliskości i autonomii oraz stabilność pomiaru między kontekstami. P01: pytanie o przejście od stanu i celu do działania, informacji zwrotnej i recovery. P06 nie mierzy docelowego stanu, błędu regulacji ani dynamiki; może dostarczyć podstawy pomiarowej dla przyszłego rozszerzenia P01, lecz nie waliduje jego mechanizmu. Potencjalny wkład P06 to test konkurencyjnych modeli w dwóch kontrolowanych kontekstach, nie twierdzenie o pierwszeństwie. Przegląd nie ustala wyłączności tego projektu.

### Decyzja T01

GO wyłącznie dla przygotowania protokołu i symulacji syntetycznych T02; DEFER dla akwizycji, badań z ludźmi, analizy danych bez potwierdzonych praw i publikacji. Status IDEA / IDEA_REVIEW pozostaje bez zmian. T02 powinno porównać jednoczynnikowy model (z dopuszczalnymi znakami ładunków) z dwoma skorelowanymi czynnikami na tych samych odpowiedziach, z rozdziałem osób między dopasowaniem i testem; wynik główny to różnica logarytmicznego wyniku predykcyjnego. Rozdzielić ocenę trafności predykcyjnej i inwariancję progów/ładunków. Przetestować ryzyko błędnego wyboru przy jednym czynniku, wysokiej korelacji, małej próbie i zmianach parametrów między kontekstami. Nie przyjmować arbitralnego progu GO jako dowodu empirycznego.

Odbiór T01: sprawdzono zgodność definicji, kontekstów i hipotez z main.tex oraz study.yaml, trzy identyfikatory DOI z publicznymi źródłami i zakres P01; macierz i decyzja spełniają kryterium naukowe T01. Brak danych, wyników empirycznych i nowych zgód. Ryzyko zmiany dokumentacyjnej R1. Pełny audit-live i lokalne walidatory repozytorium: UNAVAILABLE w tym środowisku; CI na nowym SHA wymaga sprawdzenia. Definicje poszczególnych E0-E8 nie są wyszczególnione w odczytanych AGENTS.md i roadmapie: UNAVAILABLE; kontynuacja według ID zadań.

Decyzja T02 (2026-12-13): porządkowe modele czynnikowe, marginalny score na nowych osobach, osobna ocena inwariancji; scenariusz 400+20 do kwalifikacji syntetycznej. [Manuskrypt](main.tex). Bez zgód i akwizycji.

2026-12-22: rozwinięto model porządkowy, marginalny estymand predykcji, inwariancję i projekt kwalifikacji. Doprecyzowano odrębność CA i sprawdzono jego design_config. T02 nadal NOT_VERIFIED: brak symulacji modelu winiet i kwalifikacji pozycji. Protokół CA bez zmian.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** psychometria zależna od kontekstu. Bramka wejściowa: T04; odrębność bliskości i autonomii, pomiar, porównanie modeli i niepewność. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

2026-12-24: niezależny przegląd treści CA (10 pozycji, 4 winiety rozumienia) i syntetycznego generatora. [Uwagi i kandydackie sondy poznawcze](analysis/vignette_static_review.md): kontakt a bliskość emocjonalna, działanie a życzenie, intensywność a częstość. Sześć syntetycznych pozycji głównego projektu nadal bez ustalonego brzmienia dla uczestnika. Odtworzenie trzech istniejących testów generatora w Pythonie: 3/3 PASS. Instrument, progi i CA bez zmian; T02 NOT_VERIFIED, brak ocen ludzi i zamrożenia.

**Odbiór zgodności z roadmapą (2026-12-24):** T02: [sondy poznawcze](analysis/vignette_static_review.md) i generator wspierają operacjonalizację; nie zmieniono CA ani progów. NOT_VERIFIED dla porównania modeli i inwariancji; następnie symulacja tych modeli i ustalenie brzmień pozycji. [CI 51543232854](https://github.com/MatPomGit/arc-neuro/actions/runs/51543232854), HEAD `80c7672b2ecbf251bf10b1ac766cd77bf1e429ce`: oba zadania HEAD/merge i kompilacja PDF PASS; dowód dotyczy rewizji przed aktualizacją roadmapy.
