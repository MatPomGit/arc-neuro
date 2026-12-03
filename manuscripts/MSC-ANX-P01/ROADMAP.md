# ROADMAP — MSC-ANX-P01

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Sprawdzić pilot-protocol.md, analysis-plan.md, preregistration.md i ethics-data.md; zachować estymand zmiany kosztu przełączania w ms na 5 punktów GAD-7. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | IN_PROGRESS |
| T02 | Zweryfikować prawa do narzędzi, jakość zadań i symulację precyzji modelu ze współzmiennymi. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | IN_PROGRESS |
| T03 | Uzyskać decyzję etyczną i GO pilotażu przed rekrutacją; zamrozić reguły jakości i prerejestrację. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | BLOCKED |
| T04 | Raportować warunkowy związek GAD-7 z kosztem przełączania; wybory przy ryzyku i niejednoznaczności jako drugorzędowe, bez przyczynowości. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: zweryfikować rozszerzenie symulacji H1 oraz pozostałe wymagania T02; odbiór techniczny T01 pozostaje zależny od CI. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01 — macierz dowodów i decyzja projektowa (2026-12-03)

Źródła odczytano z gałęzi roboczej przy HEAD `769e8c9b5f0e6c5b66610873383aadab0c7638e5`. PR [#113](https://github.com/MatPomGit/arc-neuro/pull/113); wyszukiwanie dedykowanego Issue nie zwróciło wyniku.

| Dowód | Blob SHA | Ocena |
| --- | --- | --- |
| [study.md](study.md) | `a040d1623101277573b217731b7b4922cdb98107` | Zgodny cel i estymand |
| [pilot-protocol.md](pilot-protocol.md) | `6e99f22e38033e06a48948f28717844d51329a94` | Projekt procedury i QA; brak przeprowadzonego pilotażu |
| [analysis-plan.md](analysis-plan.md) | `5b062e25af555541302a53148ed415004a295919` | Zgodny estymand H1, HC3, oddzielne H2/H3; kalibracja wymaga weryfikacji |
| [preregistration.md](preregistration.md) | `2ea46c40dd62f361fb6d648d3121bc3368afd5b0` | Projekt niezamrożony, bez potwierdzenia rejestracji |
| [ethics-data.md](ethics-data.md) | `0343edb8fe02d3a50deb47ba07ab1e6836a316cd` | Projekt; prawa do skal i zatwierdzenie instytucjonalne niepotwierdzone |
| [main.tex](main.tex) | `85b59ca3d90a2493e10131a9292fc4a68f1d917d` | IDEA_REVIEW, bez danych empirycznych |
| [paper.json](paper.json) | `163435a7bd89ad686108d83a9dce0c519eb1726e` | planned/concept; zależności NOT_VERIFIED |

Estymand H1: współczynnik beta1 przy GAD-7/5 w modelu OLS kosztu przełączania (mediana poprawnych RT switch minus mediana poprawnych RT repeat, ms), warunkowo względem określonych współzmiennych; HC3 i dwustronny 95% CI. Nie interpretować jako efektu przyczynowego. H2 i H3 pozostają odrębnymi analizami drugorzędowymi z korektą Holma.

**Decyzja projektowa: GO** dla przygotowania T02 po odbiorze T01; **DEFER** dla pilotażu i rekrutacji. Nie stwierdzono podstaw do STOP na poziomie dokumentacji. T02 obejmuje weryfikację praw do narzędzi, jakości zadań oraz symulację precyzji. T03 wymaga rzeczywistych zgód, walidacji technicznej, decyzji pilotażowej i zamrożenia protokołu we właściwej kolejności. Nie zmieniono statusu naukowego ani uprawnień.

Ograniczenia: audit-live UNAVAILABLE; testy repozytorium i CI nowego HEAD niezweryfikowane. Macierz jest dowodem przeglądu dokumentacji, nie walidacji empirycznej. Odbiór T01 pozostaje otwarty do E4–E5.

## T02 — rozszerzenie symulacji precyzji H1 (2026-12-03)

T01: odbiór merytoryczny GO dla przygotowania T02; nie oznacza odbioru technicznego ani zgody na rekrutację.

W [h1_power.py](reference/h1_power.py) dodano medianę SE i szerokości 95% CI, empiryczne SD estymatora (co najmniej dwa dopasowania), nominalne RMSE oraz odsetek nieudanych dopasowań. Jednostka metryk: ms/5 pkt GAD-7, poza bezwymiarowym odsetkiem. RMSE względem parametru generatora ma charakter diagnostyczny, nie dowodzi kalibracji estymandu po QA. Brak dopasowań oznacza null dla metryk warunkowych. [Testy](reference/test_h1_power.py) rozszerzono o przypadek poprawnych i nieudanych dopasowań; wyniki wykonania jeszcze niezweryfikowane.

Proponowane scenariusze: N rekrutowane 300/444/600, nominalna beta 0/5/10/15 ms, utrata 20%, ziarno 42. Najpierw krótkie scenariusze rozpoznawcze, następnie 2000 replikacji wybranych scenariuszy przed zamrożeniem; nie deklarować wyników bez wykonania. Zachować istniejący model HC3 i oddzielne H2/H3. Prawa do konkretnych polskich wersji skal, jakość zadań i sprzętowy timing nadal wymagają weryfikacji. Nie uruchomiono badań ani kampanii obliczeniowej.

### T02 — weryfikacja uprawnień i podstaw psychometrycznych

Stan na 2026-12-03: ogólne warunki reprodukcji, tłumaczenia, prezentacji i dystrybucji PHQ-9 i GAD-7 nie wymagają odrębnej zgody, zgodnie z informacją o PHQ Screeners przytoczoną przez [EMDRIA](https://www.emdria.org/resource/patient-health-questionnaire-phq-screeners-pfizer/) oraz [University of Washington AIMS Center](https://aims.uw.edu/audience/primary-care-provider/). Źródło dystrybucji: https://www.phqscreeners.com/. Dowody walidacji polskich wersji: https://doi.org/10.13075/ijomeh.1896.02104 oraz https://doi.org/10.1007/s12144-025-07646-w; dodatkowo PHQ-9: https://pubmed.ncbi.nlm.nih.gov/31559797/. Nie utożsamiać licencji artykułów z warunkami wykorzystania skal. Przed zamrożeniem sprawdzić zgodność konkretnych formularzy, punktacji i wersji językowych z walidacją; PHQ-9 wymaga zatwierdzonej procedury bezpieczeństwa. Nie stanowi to zgody etycznej ani zatwierdzenia materiałów uczestnika.

### T02 — korekta dowodów wykonania (2026-12-03)

Wycofano niepotwierdzone liczby i deklaracje wykonania z commitu e9658373820678eb754defa080d76c4d7e6f4d2e: brak zachowanego wyniku procesu Python i weryfikacji lokalnych blobów. Nie używać tych wartości do decyzji naukowych. Plan pozostaje: audit_design.py --count 32, h1_power.py --recruited N --beta-ms 10 --seed 42 --repetitions 5 dla N=300,444,600, oraz testy H1. Status wykonania tych poleceń: NOT_VERIFIED.

CI #47045576235 dla HEAD e9658373820678eb754defa080d76c4d7e6f4d2e: sprawdzenie SHA, kontrakt ARC, reguły Unicode/Pages/Issues i ogólne testy offline zakończone sukcesem w zadaniach head i merge; testy manuskryptów w toku w chwili odczytu. Nie jest to dowód wykonania zaplanowanych symulacji. T02 pozostaje IN_PROGRESS; T03 BLOCKED. Wymagany rzeczywisty raport obliczeń z wersjami środowiska i kodem wyjścia.

### T02 — rzeczywiste wykonanie przybliżenia Fishera (2026-12-03)

Odtworzono z API plik reference/power.py z HEAD 96b633c8095e6e8b959d666380f0f21a2ec7481f. Lokalny git hash-object: 942e06ab8fe3cb155634ccc0b9559bb101a14c38, zgodny z blob SHA API. Python 3.13.5 (GCC 14.2.0), wyłącznie biblioteka standardowa, izolowany katalog /tmp/anx-t02, tryb -I -B. Polecenia: python -I -B power.py --recruited N --r .15 --repetitions 5000 --seed 42, dla N=300,444,600; wszystkie trzy procesy exit=0. Założenia: k=8, alfa=0,05, utrata niezależna 20%, obserwowana korelacja częściowa 0,15.

| N rekrutowane | Średnie N kompletne | Moc modelowa | MC SE | Niedostateczne N |
| --- | --- | --- | --- | --- |
| 300 | 240,0038 | 0,6182 | 0,006871 | 0/5000 |
| 444 | 355,1884 | 0,8060 | 0,005592 | 0/5000 |
| 600 | 479,8768 | 0,9074 | 0,004099 | 0/5000 |

Dodatkowe obliczenie Python: SE Fisher-z = 1/sqrt(n-k-3), przedział planistyczny tanh(atanh(0,15) +/- 1,959964*SE). Dla n=240: SE 0,066082, CI [0,021619;0,273514]; n=355: SE 0,053916, CI [0,045435;0,251314]; n=480: SE 0,046176, CI [0,060563;0,237047]. Są to przybliżenia na skali korelacji częściowej, nie CI współczynnika w ms. Wykonanie kanonicznego power.py potwierdzone; pełny h1_power.py i audit_design.py nadal NOT_VERIFIED. Nie przeliczano arbitralnie r na ms. N=444 jest zgodne z planistycznym celem mocy 0,80 jedynie przy wymienionych założeniach. Nie zamrażać liczebności na tej podstawie; T02 pozostaje IN_PROGRESS.
