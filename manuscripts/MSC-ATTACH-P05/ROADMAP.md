# ROADMAP — MSC-ATTACH-P05

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues tylko dla konkretnych usterek, blokad i wspólnych zależności. Nie przyznaje nowych zgód.

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zmienia statusu naukowego ani zgód. Powiązany [plan programu](../../ROADMAP.md#attachment-dynamics), nie stanowi dowodu ani zezwolenia. Przed realizacją uzgodnić aktualne Issues i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Utrzymać IDEA_REVIEW, wykazać odrębność od P02 i zdefiniować informacyjne braki oraz nieregularność interwału. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | PASS (ocena T01; DEFER dla samodzielnego artykułu) |
| T02 | Zbudować symulator MCAR/MAR/MNAR oraz czasu ciągłego; porównać metody na znanej prawdzie. | Jawny protokół, metryka i plan analizy; kod Python, jeśli dotyczy | T01 GO | BLOCKED |
| T03 | Raportować bias, RMSE i pokrycie względem mechanizmu braków; empiryczne zastosowanie wyłącznie po osobnej decyzji. | Raport z dowodami, niepewnością i ograniczeniami | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: T02 pozostaje BLOCKED (brak T01 GO dla samodzielnego artykułu). Wznowienie wyłącznie po nowym dowodzie odrębnej nowości. Statusy nie cofają potwierdzonych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.


## T01 — rozstrzygnięcie wykonalności (2026-12-03)

Zachowano IDEA_REVIEW. Ponownie wykorzystano [macierz F-ATT-01](audits/2026-10-12_F-ATT-01_evidence_matrix.md), w tym przegląd z 2026-12-01 i definicje MCAR/MAR/MNAR. Nie powtarzano przeglądu tych samych abstraktów. Aktualna [roadmapa P02](../MSC-ATTACH-P02/ROADMAP.md) i [metody P02](../MSC-ATTACH-P02/sections/04c_robustness_methods.tex), odczyt na SHA e3755e5ed50a4e0db3beea2121521bc939b64d93, potwierdzają, że odzyskiwanie parametrów regulatorów, równoważność obserwacyjna i nieregularne próbkowanie są już w zakresie P02. P05 może odróżniać się celem dotyczącym procesu obserwacji, ale odrębna nowość naukowa nie jest wykazana.

| Kryterium | Dowód i rozstrzygnięcie |
| --- | --- |
| Mechanizm braków | MCAR: odpowiedź niezależna od pełnego wyniku i historii przy ustalonym projekcie; MAR: zależność od obserwowanej historii i harmonogramu; MNAR: dodatkowa zależność od nieobserwowanego wyniku po warunkowaniu. |
| Interwały | Oddzielać planowany odstęp d, opóźnienie realizacji pomiaru i odstęp między dostępnymi pomiarami. Samo egzogeniczne zróżnicowanie d nie oznacza MNAR. |
| Odrębność od P02 | P02: odzyskiwanie rodzin i parametrów regulatora; potencjalny P05: identyfikacja kontrastu przy selekcji obserwacji. Odrębność pytania nie wystarcza do osobnej publikacji. |
| Estymand | Nachylenie trendu z main.tex nie jest współczynnikiem sprzężenia A21 z macierzy F-ATT-01. Żaden nie jest zamrożony; dla odrębnej pracy kandydatem pozostaje zbiór identyfikowany sprzężenia, a nie powtórzenie porównań trendu. |
| Nowość | Dotychczasowa macierz wskazuje bliski precedens EMA/DSEM; [Manski (2005)](https://doi.org/10.1016/j.ijar.2004.10.006) potwierdza, że ograniczanie parametrów przy brakach jest istniejącą metodą. Poniższy kontrprzykład jest zastosowaniem tej zasady, nie nowym twierdzeniem. |

### Ścisły kontrprzykład znaku kontrastu opóźnionego

Ilustracyjny model populacyjny, nie dane empiryczne ani wynik Monte Carlo. Niech X będzie w pełni obserwowaną binarną zmienną początkową, d egzogenicznym zarejestrowanym odstępem (1 albo 3 godziny; oba występują), Y binarnym wynikiem po d, R wskaźnikiem jego obserwacji. Dla każdej warstwy (X,d) ustalmy obserwowalne masy a=P(R=1,Y=1|X,d)=1/5 oraz b=P(R=1,Y=0|X,d)=3/10; P(R=0|X,d)=1/2. Wtedy q=P(Y=1|X,d) należy do [a,1-b]=[1/5,7/10]. Każde q z tego przedziału jest osiągalne: P(R=1|Y=1,X,d)=a/q oraz P(R=1|Y=0,X,d)=b/(1-q). Przy braku dodatkowych ograniczeń na warstwy przedział jest ostry.

Dwa generatory o identycznym rozkładzie (X,d,R,RY), z takim samym rozkładem X,d: generator A ma q(0,d)=3/10 i q(1,d)=6/10, generator B odwrotnie, dla obu d. Kontrast opóźniony q(1,d)-q(0,d) wynosi odpowiednio +3/10 i -3/10 przy identycznym prawie obserwacji. Ostry zbiór kontrastu to [-1/2,1/2] osobno dla każdego d. Nie jest to dowód nieidentyfikowalności A21 w konkretnym OU ani przyczynowości. Nie zakłada się wspólnego procesu ciągłego łączącego oba odstępy; konstrukcja dotyczy niezależnych jednostek z jednym pomiarem kontrolnym. Przy znanej dodatkowej strukturze dynamicznej zbiór może być węższy.

Walidacja: Python 3, fractions.Fraction, dokładna arytmetyka wymierna; 8/8 praw obserwacji (2 odstępy × 2 wartości X × 2 generatory), 2/2 przeciwne kontrasty, zgodność granic. Brak losowania (seed nie dotyczy). Test algebraiczny lokalny, nie test CI ani odtworzenie P02. Przegląd techniczny: prawdopodobieństwa odpowiedzi w przykładzie są ściśle między 0 i 1, wszystkie trzy masy sumują się do 1. Nie zmieniano main.tex ani planów P02.

**Decyzja T01: DEFER** dla samodzielnego artykułu; zakończono ocenę, nie potwierdzono odrębnej nowości. Nie uruchamiać T02 bez wykazania nowego wyniku wykraczającego poza klasyczne ograniczenia, P02 i najbliższą literaturę EMA. Ewentualna integracja z P02/H1 jest rekomendacją, nie dokonaną zmianą zakresu. Pełne teksty najbliższych metod z macierzy nadal wymagają weryfikacji, jeśli pojawi się odrębny kandydat na wkład. Bez zgód na badania ludzi, bez nowych wyników empirycznych i bez awansu statusu naukowego.

Decyzja zakresowa 2026-12-13: preferować włączenie istniejącego kontrprzykładu i analizy procesu obserwacji do P02, nie uruchamiać odrębnych symulacji P05. Odrębny projekt tylko po wykazaniu niezależnego pytania i wartości replikacji (nie wymogu bezwzględnej nowości). DEFER samodzielnej pracy utrzymany; brak przeniesienia materiałów lub zmiany H1.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** metodologia braków danych. Bramka wejściowa: T04; zachować DEFER z aktualnego planu; kwalifikacja generatora i identyfikowalności nie zastępuje walidacji podłużnej. Obecne odroczenie/HOLD pozostaje w mocy; kolejne etapy możliwe tylko po dopuszczeniu odpowiedniego zakresu przez właściciela.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
