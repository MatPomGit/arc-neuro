# ROADMAP — MSC-CR-P10

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować moderację efektu odroczonego transferu przez etap edukacji; wykazać odrębność wobec P02. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | PASS (GO projektowe) |
| T02 | Sprawdzić niezmienniczość wspólnej skali, równoważność zadań i moc dla interakcji. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | PASS (protokół i moc planistyczna; walidacja empiryczna oczekuje) |
| T03 | Opracować podłużny protokół z pomiarem wyjściowym, odroczonym i odrębnymi zgodami dla małoletnich. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | PARTIAL (projekt i QA; brak zgód i walidacji) |
| T04 | Oszacować interakcję etap edukacji × warunek, z niepewnością i analizą odpływu uczestników. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: T03, niezależna ocena treści, wykonalność, zatwierdzenie protokołu i zgody; bez rekrutacji. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01. Macierz dowodów i decyzja (2026-12-13)

Podstawa: main `37b6a623b505f2b84caeb06e572eeb55f3fae542`; odczyt study.md, study.yaml, main.tex, references.bib, paper.json P10 oraz study.md, ROADMAP.md i main.tex P02. Wyszukanie Issues MSC-CR-P10 nie zwróciło pozycji. Przegląd ukierunkowany, nie systematyczny; nie stanowi dowodu bezwzględnej nowości.

| Źródło (zweryfikowane metadane i treść indeksowana) | Znaczenie | Granica wnioskowania |
| --- | --- | --- |
| [Barnett i Ceci (2002)](https://doi.org/10.1037/0033-2909.128.4.612) | Rozdzielenie transferu według treści, kontekstu i czasu. | Nie bada AI ani moderacji edukacyjnej. |
| [Bastani i in. (2025)](https://doi.org/10.1073/pnas.2422633122) | Eksperyment szkolny z tutorami AI uzasadnia osobny pomiar bez narzędzia. | Matematyka i konkretny sposób wsparcia; nie rozstrzyga transferu osądu między etapami. |
| [Kuhn (1999)](https://doi.org/10.3102/0013189X028002016) | Rozwojowy model krytycznego myślenia uzasadnia hipotezę zróżnicowania osądu. | Nie wyznacza kierunku ani wielkości interakcji z AI. |
| [Long i Magerko (2020)](https://doi.org/10.1145/3313831.3376727) | Kompetencje AI literacy mogą wyjaśniać heterogeniczność. | Ramy kompetencji, nie dowód efektu przyczynowego. |
| [Putnick i Bornstein (2016)](https://doi.org/10.1016/j.dr.2016.06.004) | Niezmienniczość pomiaru jest warunkiem interpretacji porównań grupowych i podłużnych. | Nie potwierdza trafności projektowanej skali. |
| [Kestin i in. (2025)](https://doi.org/10.1038/s41598-025-97652-6) | Eksperyment akademicki z tutorem AI pokazuje znaczenie konstrukcji interwencji. | Inna populacja, domena i komparator; porównanie z Bastani nie identyfikuje moderacji przez etap edukacji. |
| P02: study.md, ROADMAP.md, main.tex | P02 bada odroczony efekt ekspozycji u dorosłych. | P02 nie identyfikuje interakcji szkolnego etapu edukacji z warunkiem. |

**Projektowy estymand i hipoteza.** Dwie uprzednio ustalone grupy: klasy VII–VIII szkoły podstawowej i klasy I–II szkoły ponadpodstawowej. W obrębie klas losowy przydział 1:1 do uczenia z tym samym ustandaryzowanym wsparciem AI lub bez AI, z porównywalną treścią i czasem. Y to wynik na wspólnej skali jakości osądu w nowych zadaniach bez AI po 14 dniach od ekspozycji; pomiar wyjściowy bez AI. Estymand ITT: Δ = (E[Y(1)-Y(0)|etap ponadpodstawowy]) - (E[Y(1)-Y(0)|etap podstawowy]); w każdej grupie średnia po uczniach, nie po klasach. H0: Δ = 0; H1: Δ ≠ 0, dwustronnie. Brak dostatecznych podstaw do hipotezy kierunkowej. Randomizacja identyfikuje różnicę efektów przydziału w badanych grupach, nie przyczynowy wpływ zmiany etapu edukacji. Wiek, typ szkoły i kompetencje wyjściowe mogą współwystępować z etapem; nie interpretować interakcji jako mechanizmu rozwojowego. Zanieczyszczenie między warunkami należy ograniczyć organizacyjnie i monitorować. Szczegóły skali, równoważności, mocy i liczebności pozostają T02.

**Odrębność:** P02 estymuje efekt ekspozycji u dorosłych, P10 różnicę efektów między dwiema szkolnymi grupami w jednym porównywalnym eksperymencie. Wkład P10 wymaga identyfikowalnej interakcji i odpowiedniej precyzji, a nie samej zmiany populacji lub porównania istotności w podgrupach. Nie łączyć automatycznie danych z P02.

**Decyzja GO dla T02:** kryterium T01 spełnione w zakresie projektowania. Jeżeli nie da się wykazać porównywalności skali lub zapewnić wystarczającej mocy interakcji, DEFER dla wnioskowania porównawczego (bez zastępowania interakcji prostymi efektami). Brak danych, zgód, potwierdzonego doboru szkół, zamrożonego protokołu i gotowości aparatury. NO-GO dla rekrutacji, pomiarów i publikacji bez odrębnych zgód; status PROSPECTIVE pozostaje. Definicje numeryczne E0–E8 w odczytanych dokumentach UNAVAILABLE; stosuje się kolejność T01–T05.

## T02. Dowody (2026-12-13)

[Protokół](protocol/T02.md), [kod](analysis/power_t02.py), [wyniki planistyczne](results/power_t02.csv). Zrealizowano jawne kryterium odbioru: protokół, estymand, plan analizy oraz 9 deterministycznych scenariuszy mocy. Lokalny test skryptu i identyczność dwóch przebiegów PASS. Dla interakcji 0,25 SD: 1392–3840 uczniów, referencyjnie 2160. Nie jest to dowód niezmienniczości, równoważności ani wykonalności rekrutacji. Brak danych, zgód i finalnego N; status PROSPECTIVE. T03 wyłącznie w zakresie projektowania i QA bez uczestników. Przed badaniem konieczne zatwierdzenie i empiryczna walidacja pomiaru.

## T03. Dowody projektowe (2026-12-13)

[Procedura](protocol/T03.md), [bank i klucze](protocol/vignettes_t03.psv), [projekt dokumentacji etycznej](protocol/ethics_t03.md), [QA](analysis/qa_t03.py), [wynik QA](results/qa_t03.txt). 24 winiety, 12 dopasowanych par, cztery domeny, alokacja i kontrbalansowanie; lokalny test na 650 fikcyjnych osobach w 50 klasach PASS. Status PARTIAL: brak empirycznej równoważności, zatwierdzonej liczebności, oceny ekspertów i zatwierdzonego środowiska AI, zgód oraz uczestników. Bank jawny, tylko projektowy; kontrolowane warianty wymagają walidacji przed wykorzystaniem. T04 niedopuszczalne bez T03 i rzeczywistych danych; status PROSPECTIVE.

T03 / T1: [materiały lekcji](protocol/T1_lesson.md), [wierność i odstępstwa](protocol/T1_fidelity.md), [QA](analysis/qa_t1.py), [wynik](results/qa_t1.txt). Ukończono projekt wspólnego materiału i skryptów obu warunków (30 min, cztery bloki, maks. 8 min okna AI), procedurę awarii, kontaminacji i stop. Nowe 5 testów Python PASS na fikcyjnych rekordach; bez testu rzeczywistego modelu. T03 PARTIAL: niezależna ocena, zatwierdzenie środowiska i liczebności, zgody i pilotaż nadal wymagane. Nie powtarzać wykonanych testów bez zmiany wejścia.

T03 / wykonalność: [protokół](protocol/feasibility_t03.md), [kod](analysis/feasibility_t03.py), [wyniki](results/feasibility_t03.txt). Wykorzystano parametry referencyjne T02; 3 scenariusze rekrutacji i 3 pilotażu, deterministyczne testy PASS. Referencyjnie badanie główne: 48 szkół, 144 klasy, 3456 zaproszonych; niezależny pilotaż: 34 szkoły, 1020 pełnych par. Jawne założenia, progi GO/DEFER; brak potwierdzenia zasobów, finalnego N, identyfikowalności modelu ordinalnego, zgód i walidacji empirycznej. T03 PARTIAL; DEFER uruchomienia badania.

T03 / identyfikacja: [model i decyzja](protocol/identification_t03.md), [kod](analysis/identification_t03.py), [wynik](results/identification_t03.txt). Lokalny rząd jakobianu: bez kotwic 292/302, z kotwicami bez wspólnego T0 232/234, z kotwicami i wspólnym T0 230/230. 640 syntetycznych osób, maski strukturalne PASS. Doprecyzowano model T02; brak empirycznej niezmienniczości, zatwierdzenia kotwic i testu estymatora docelowego. T03 PARTIAL.

T03 / estymator: [metoda](protocol/estimate_t03.md), [kod](analysis/estimate_t03.py), [wyniki](results/estimate_t03.txt). Ordinalny ULS, trzy dopasowania na dwóch scenariuszach syntetycznych, 230 parametrów bez DIF, RMSE 0,041121; zwolnienie naruszonej kotwicy poprawia odzyskanie średniej. Testy PASS, identyczność dwóch przebiegów. Braki strukturalne obsłużone; zwykłe braki jawnie odrzucane. T03 PARTIAL: niepewność klastrowa, MAR, model z warunkiem, walidacja empiryczna i zgody nadal wymagane.

T03 / MAR i szkoły: [metoda](protocol/mar_t03.md), [kod](analysis/mar_t03.py), [wyniki](results/mar_t03.txt). IPW dla całego brakującego T2, wszystkie T0, linearyzowany jackknife szkół. Trzy replikacje: średni błąd CC +0,273088, IPW +0,026711; 3/3 CI obejmują prawdę (bez walidacji pokrycia). Kontrola jednego pełnego refitu PASS. Częściowe braki, szersza kwalifikacja niepewności i model główny pozostają otwarte. T03 PARTIAL, brak zgód i danych empirycznych.
