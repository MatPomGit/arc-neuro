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

### T02 — wykonana symulacja rozpoznawcza i audyt generatora (2026-12-03)

Źródła: HEAD `b4f4cb427ec34e0bb2f54ba53274bb2fa2a18992`. Odtworzono osiem modułów w izolowanym katalogu i sprawdzono ich blob SHA względem GitHub: design.py 6a5e9a6ca2b7c8ade41b4ca8667a9874f71436b5, audit_design.py 3c00a11afe764d324682923c51cf423c1479f9a8, synthetic.py 5d52e314bb70a5df2c1bed027d8f192b05ed3b4d, statistical.py fa91e40a1de00d0d09b2f3978d78aeec28ecbf8c, h1_power.py 28ac5871bdccab0c5118ea9b5f7c2119bf29fc89, choice_power.py cef6cd43f967a9fdbe51513e63603ffc4ab5f2ef, mixed_models.py ab8cb41bf58b38c6d77b035baac29e397481b76f, test_h1_power.py b60d34caad847ba75a44190fdc5c4f10c3c17254. Linux x86_64, Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, pandas 2.2.3, statsmodels 0.14.6; wątki BLAS/OMP/MKL ograniczone do 1 w symulacji i testach H1.

Uruchomiono w katalogu reference: `python -B audit_design.py --count 32`: PASS, 32/32 ziaren (0–31), brak naruszeń, wersja bodźców 0.4.2; po 94 przejścia i 12 powtórzeń bodźca w każdym warunku, kongruencja i powtórzenia odpowiedzi 46–48. `python -B -m unittest -v test_h1_power.H1PowerTests.test_trial_pipeline_reproducibility test_h1_power.H1PowerTests.test_no_valid_trials_counted`: 2/2 PASS, 0,657 s; test GLMM nie był częścią tego wykonania.

Uruchomiono `python -B h1_power.py --recruited N --beta-ms 10 --seed 42 --repetitions 5` oddzielnie dla N=300, 444, 600. Domyślne parametry: utrata 20%, SD międzyosobnicze 35 ms, SD prób 90 ms, heteroskedastyczność 0,15, prawdopodobieństwo nieważnej próby 0,03, błędu 0,06, rzetelność GAD 1, alfa 0,05. Wyniki wyłącznie syntetyczne, jednostka estymaty, SE, szerokości CI, SD i RMSE: ms/5 pkt GAD-7.

| N rekrutowane | Replikacje | Średnie N kwalifikowane | Średnia beta | Mediana SE | Mediana szerokości CI95 | Empiryczne SD | Nominalne RMSE | Nieudane dopasowania | Odrzucenia H0 | Pokrycie nominalnej beta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 300 | 5 | 234,8 | 12,0529 | 4,6697 | 18,4074 | 6,2346 | 5,9423 | 0/5 | 3/5 | 4/5 |
| 444 | 5 | 354,0 | 7,9504 | 3,8875 | 15,2941 | 8,4122 | 7,7982 | 0/5 | 2/5 | 3/5 |
| 600 | 5 | 478,0 | 12,0676 | 3,4010 | 13,3660 | 2,1459 | 2,8211 | 0/5 | 5/5 | 5/5 |

Mediana szerokości CI maleje wraz z N w tych scenariuszach; 5 replikacji nie pozwala na stabilne oszacowanie mocy, pokrycia ani ostateczne ustalenie N. Nominalna beta nie musi odpowiadać estymandowi po QA. Audyt generatora potwierdza jedynie sprawdzone tolerancje inżynieryjne, nie trafność psychometryczną ani timing sprzętowy. T02 wymaga odbioru i rozstrzygnięcia zgodności konkretnych polskich formularzy; pełna kalibracja przed zamrożeniem, etyka i walidacja sprzętowa pozostają otwarte. Nie uruchomiono badań z uczestnikami.
