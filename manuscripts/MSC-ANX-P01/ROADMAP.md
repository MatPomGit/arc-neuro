# ROADMAP — MSC-ANX-P01

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Sprawdzić pilot-protocol.md, analysis-plan.md, preregistration.md i ethics-data.md; zachować estymand zmiany kosztu przełączania w ms na 5 punktów GAD-7. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | GO |
| T02 | Zweryfikować prawa do narzędzi, jakość zadań i symulację precyzji modelu ze współzmiennymi. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | IN_PROGRESS |
| T03 | Uzyskać decyzję etyczną i GO pilotażu przed rekrutacją; zamrozić reguły jakości i prerejestrację. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | BLOCKED |
| T04 | Raportować warunkowy związek GAD-7 z kosztem przełączania; wybory przy ryzyku i niejednoznaczności jako drugorzędowe, bez przyczynowości. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: T02, kalibracja precyzji H1 po QA na właściwym pipeline; potwierdzić źródłowe formularze, odbiór implementacji i timing sprzętowy. T01 GO dla przygotowania, nie dla rekrutacji. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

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

Ograniczenia: audit-live UNAVAILABLE; testy repozytorium i CI nowego HEAD niezweryfikowane. Macierz jest dowodem przeglądu dokumentacji, nie walidacji empirycznej. Odbiór historyczny T01: [PR #113](https://github.com/MatPomGit/arc-neuro/pull/113) scalony 2026-12-03, [CI #47051058422](https://github.com/MatPomGit/arc-neuro/actions/runs/47051058422) na HEAD `9b9e2ff852485f9a65a40c5cad980ba210fd3a31`: oba zadania head i merge PASS, w tym testy manuskryptów i kompilacja. Kryterium dokumentacyjne T01 spełnione; decyzja GO wyłącznie dla T02.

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

### T02 — potwierdzone wykonanie audytu i HC3 (2026-12-03)

W istniejącym izolowanym katalogu sprawdzono lokalne git hash-object: design.py 6a5e9a6ca2b7c8ade41b4ca8667a9874f71436b5, audit_design.py 3c00a11afe764d324682923c51cf423c1479f9a8 (zgodne z API dla HEAD 2699bab4af840febd007a2895a3edc6cb25a434f); ponadto h1_power.py 28ac5871bdccab0c5118ea9b5f7c2119bf29fc89, choice_power.py cef6cd43f967a9fdbe51513e63603ffc4ab5f2ef, statistical.py fa91e40a1de00d0d09b2f3978d78aeec28ecbf8c, synthetic.py 5d52e314bb70a5df2c1bed027d8f192b05ed3b4d, mixed_models.py ab8cb41bf58b38c6d77b035baac29e397481b76f, test_h1_power.py b60d34caad847ba75a44190fdc5c4f10c3c17254 (zgodne z wcześniej odczytanymi blobami). Python 3.13.5; NumPy 2.3.5, SciPy 1.17.0, pandas 2.2.3, statsmodels 0.14.6.

Rzeczywisty proces `python -B audit_design.py --count 32`: exit 0, passed 32/32, failures [], ziarna 0–31, wersja bodźców 0.4.2. Switch/repeat: liczba przejść 94/94, powtórzenia bodźca 12/12, kongruencja 46–48/46–48, powtórzenia odpowiedzi 46–48/46–48, bodźce 11–14/10–14, wskazówki 15–31/17–30, klawisze 46–48/45–49, reguły 46–48/38–56. To kontrola tolerancji generatora, nie walidacja psychometryczna.

Przy OPENBLAS_NUM_THREADS=OMP_NUM_THREADS=MKL_NUM_THREADS=1 wykonano `python -B -m unittest -v test_h1_power.H1PowerTests.test_trial_pipeline_reproducibility test_h1_power.H1PowerTests.test_no_valid_trials_counted`: 2/2 OK, 0,771 s, exit 0. GLMM nie uruchamiano. Następnie `python -B h1_power.py --recruited N --beta-ms 10 --seed 42 --repetitions 5` dla N=300,444,600, każdy exit 0. Rzeczywisty stdout JSON: data_origin=synthetic, attrition=.2, between_sd=35, trial_sd=90, heteroskedasticity=.15, invalid_probability=.03, error_probability=.06, gad_reliability=1, alpha=.05.

| N | Replikacje | Średnie N kwalifikowane | Średnia beta | Mediana SE | Mediana szerokości CI95 | Empiryczne SD | Nominalne RMSE | Nieudane dopasowania | Odrzucenia H0 | Pokrycie nominalnej beta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 300 | 5 | 234,8 | 12,0529 | 4,6697 | 18,4074 | 6,2346 | 5,9423 | 0/5 | 3/5 | 4/5 |
| 444 | 5 | 354,0 | 7,9504 | 3,8875 | 15,2941 | 8,4122 | 7,7982 | 0/5 | 2/5 | 3/5 |
| 600 | 5 | 478,0 | 12,0676 | 3,4010 | 13,3660 | 2,1459 | 2,8211 | 0/5 | 5/5 | 5/5 |

Jednostka metryk efektu: ms/5 pkt GAD-7. Ten zapis zastępuje wcześniejszy brak dowodu wykonania audytu i HC3; liczby potwierdzono bezpośrednim wykonaniem w bieżącym etapie. Pięć replikacji nie wystarcza do kalibracji mocy lub pokrycia; nominalna beta nie musi odpowiadać estymandowi po QA. T02 IN_PROGRESS do odbioru E5; konkretne formularze, pełna kalibracja, timing i zgody nadal wymagają rozstrzygnięcia. Bez rekrutacji i bez scalenia.

### T02 — dobór formularzy i kryterium błędu pomiarowego (2026-12-03)

[Protokół v0.1.1](pilot-protocol.md), commit [3a6e9bf519a15751e1e467fe320f533861876e16](https://github.com/MatPomGit/arc-neuro/commit/3a6e9bf519a15751e1e467fe320f533861876e16): wskazano konkretne kopie polskich formularzy, zweryfikowano ich wygląd, punktację i deklarację praw, dodano wektory odbioru oraz warunki przed zamrożeniem. Opracowano dokładną zależność między błędem kosztu przełączania a obciążeniem beta H1; przykład syntetyczny Python/NumPy, trzy asercje PASS, exit 0. Nie jest to walidacja aplikacji ani urządzenia. T02 IN_PROGRESS: pełna kalibracja HC3, hash źródłowych formularzy, ich implementacja, timing i zgody nadal niepotwierdzone. T03 BLOCKED. Bez rekrutacji i bez zmiany IDEA_REVIEW.

Decyzja 2026-12-13: zachowano r=0,15 i 355 analizowalnych; 460 rekrutowanych po zaokrągleniu 444, pilotaż 40. H1 HC3, H2/H3 odrębna kwalifikacja; nie zamrażać N i PHQ-9 bez spełnienia warunków bezpieczeństwa. [Preregistracja](preregistration.md).


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T05; warunkowy związek GAD-7 z kosztem przełączania; drugorzędowe wybory bez przyczynowości. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
