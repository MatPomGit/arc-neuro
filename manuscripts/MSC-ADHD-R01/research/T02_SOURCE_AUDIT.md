# T02: pilotaż odzyskania metadanych i ponownej kwalifikacji

2026-12-03. Rewizja wejściowa decc43c4e6b2cfaf9f24567959d5352bc80f7cde. Kwerenda celowana według czterech znanych DOI, nie systematyczne wyszukiwanie w sześciu bazach. Nie odtworzono eksportu SciSpace. Poniżej własne streszczenia dowodów, nie kopie abstraktów.

| Identyfikator źródłowy | DOI / PMID | Źródło i poziom odczytu | Uzasadnienie wstępnej kwalifikacji |
| --- | --- | --- | --- |
| altmann2007timecourse | 10.3758/BF03193094 / 18229478 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/18229478/), [tekst i abstrakt](https://paperity.org/p/10463113/timecourse-of-recovery-from-task-interruption-data-and-a-model) | Kandydat: gra komputerowa, przerwanie, trajektoria latencji pierwszych dziesięciu odpowiedzi. Nie utożsamiać latencji pierwszej odpowiedzi z ustabilizowaniem. |
| altmann2014momentary | 10.1037/a0030986 / 23294345 | [PubMed](https://pubmed.ncbi.nlm.nih.gov/23294345/), abstrakt | Graniczny: przerwanie sekwencji czynności, błędy kolejności po przerwaniu; abstrakt nie ustala wystarczającej trajektorii recovery. Pełny tekst do oceny. |
| R01-SEED-001 | 10.3389/fnhum.2014.01072 / 25674058 | [wydawca](https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2014.01072/full), abstrakt i metody | Soshi, Ando, Noda, Nakazawa, Tsumura i Okada; tom 8 (2014), publikacja 26.01.2015. Graniczny: Go/No-go, porównania pierwszej i drugiej próby po błędzie; opóźnione PES nie oznacza powrotu do poziomu odniesienia. |
| R01-SEED-002 | 10.1186/s41235-023-00512-y / 37864085 | [wydawca](https://link.springer.com/article/10.1186/s41235-023-00512-y), abstrakt, metody i wyniki | Lewis i Gutzwiller (2023), Cognitive Research: Principles and Implications 8, 65. Kandydat: zadanie wielozadaniowe, błąd i cztery opóźnienia 0,25/1/2/3 s. Brak istotnej interakcji błędu i opóźnienia; nie wnioskować o udowodnionym czasie powrotu na podstawie zaniku istotności kontrastów. |

Reguła robocza interpretacji istniejących kryteriów: człowiek + interaktywne zadanie + identyfikowalna perturbacja + proces recovery z osią czasu lub uporządkowanymi próbami. Sam pojedynczy kontrast latencji nie wystarcza. Przypadek graniczny zachować do pełnotekstowej oceny; nie dodawać wymogu istotności statystycznej ani trafności inkrementalnej. Nie zmieniono protokołu. Ocena niezależna od automatycznych etykiet w sensie zastosowania kryteriów od nowa przez jednego agenta; nie jest to podwójna niezależna selekcja. Nieznane identyfikatory wierszy CSV i brakujące 101 abstraktów pozostają nierozstrzygnięte. Czterech rekordów nie doliczać do formalnego PRISMA. Następnie zweryfikować pełne teksty i doprecyzować decyzje.

## E2: ponowna kwalifikacja, 2026-12-03

Decyzje jednego oceniającego, niezależne od etykiet automatycznych; nie formalna podwójna selekcja. Wszystkie cztery rekordy dotyczą ludzi, zadania komputerowego i identyfikowalnej perturbacji. Ostatnie kryterium oceniono oddzielnie.

| ID | Decyzja robocza | Dowód i granice |
| --- | --- | --- |
| altmann2007timecourse | INCLUDE | [Tekst autorski, s. 1080](https://gregtrafton.com/papers/Altmann-Trafton2007_Article_TimecourseOfRecoveryFromTaskIn.pdf): 375 osób, 13377 przerwań; pozycje 1–10. Pierwszy RT od końca przerwania, kolejne od poprzedniej odpowiedzi; asymptota opisowa, nie indywidualny próg stabilności. |
| altmann2014momentary | PENDING | [Podgląd wydawcy](https://www.researchgate.net/publication/234085167_Momentary_Interruptions_Can_Derail_the_Train_of_Thought), podpis wykresu pozycji po przerwaniu. Nie zweryfikowano kompletnej analizy i reguły końca. |
| R01-SEED-001 | INCLUDE | [Metody i wyniki](https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2014.01072/full): RT przed błędem oraz pierwsza i druga próba Go po błędzie; porównanie po poprawnym hamowaniu. Przyspieszenie pierwszej, spowolnienie drugiej próby. To dynamika dostosowania, nie czas stabilnego powrotu. Rok publikacji według wydawcy 2015 (tom 8, DOI z 2014); odnotowano rozbieżność zestawu ziaren, bez cichej zmiany zamrożonej specyfikacji. |
| R01-SEED-002 | INCLUDE | [Metody i wyniki](https://link.springer.com/article/10.1186/s41235-023-00512-y): opóźnienia 0,25/1/2/3 s, proporcja błędów po błędzie vs poprawnej odpowiedzi. Interakcja nieistotna; brak dowodu określonej latencji powrotu. |

INCLUDE oznacza kandydaturę do taksonomii procesu, nie indywidualny estymand czasu zdarzenia ani ostateczne włączenie PRISMA. Nieznane progi, reguły cenzorowania i stabilizacji oznaczać jako nieustalone, nie jako zero. Nie zmieniono kryteriów protokołu. Nie odzyskano pierwotnych identyfikatorów 101 brakujących abstraktów; ich status pozostaje UNAVAILABLE. Następnie uzgodnić regułę rozstrzygania przypadków granicznych i zakres możliwego odbioru T02.
