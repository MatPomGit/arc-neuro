# T04. Kalibracja projektowa bez uczestników (2026-12-09)

Zakres: techniczne sprawdzenie identyfikowalności H1 oraz wstępna analiza precyzji. Nie jest to pilotaż empiryczny, kalibracja psychometryczna ani zatwierdzenie protokołu. Podstawa: HEAD `c96fd5d471aacae299312bb164e80ac48deb46df`, study.md, study.yaml, protocol/simulator.py (funkcja allocation). Brak zmiany hipotez, zgód i statusu naukowego.

## Przydział i identyfikowalność

Osiem slotów (cztery sekwencje Williamsa × dwie rotacje scenariuszy), cztery próby na slot. Macierz efektów stałych dla bazowej konfiguracji: wyraz wolny, A, złożoność, interakcja A × złożoność, trzy wskaźniki okresu, trzy wskaźniki sekwencji, dwa kontrasty tożsamości scenariusza wewnątrz poziomu złożoności. Rząd 12/12, 32 wiersze. Kontrasty scenariuszy wewnątrz poziomu pierwotnie służyły kontroli projektowej. Decyzją z 13.12.2026 przyjęto je jako efekty stałe w modelu podstawowym, z kodowaniem sumowym i bez losowego efektu scenariusza. Pełny zestaw wskaźników scenariuszy obejmowałby złożoność i byłby współliniowy. Nie dublować numeru próby i okresu. Doświadczenie uczestników i braki obserwacji nie są reprezentowane w tej macierzy; przed akwizycją sprawdzić ostateczny plan, a po akwizycji rzeczywistą macierz, bez selekcji na podstawie wyników. Cztery scenariusze ograniczają identyfikację wariancji losowej scenariusza; przyjęto kontrasty stałe wewnątrz poziomu, bez rozszerzania wnioskowania poza zestaw scenariuszy.

## Wstępna precyzja H1

Dla kompletnego schematu definiujemy kontrast uczestnika D = [(A_proste−S_proste)+(A_złożone−S_złożone)]/2. Przy zrównoważonych slotach i kompletnych obserwacjach średnia D jest prostym estymatorem marginalnego kontrastu dla czterech scenariuszy. Wstępne planowanie na podstawie przedziału t dla średniej D, przy niezależnych normalnych kontrastach uczestników i hipotetycznym SD 10, 15, 20 punktów. Symulacja wariancji próby przez rozkład chi-kwadrat; nie generowano pozorowanych danych uczestników. Liczebności wielokrotności ośmiu, 20 000 iteracji na kombinację, seed 20261209. Tabela: mediana / 90. percentyl połowy szerokości 95% CI (punkty Mental Demand).

| N kompletne | SD 10 | SD 15 | SD 20 |
| --- | --- | --- | --- |
| 16 | 5.21 / 6.52 | 7.80 / 9.76 | 10.41 / 13.04 |
| 24 | 4.16 / 4.98 | 6.24 / 7.48 | 8.32 / 9.97 |
| 32 | 3.57 / 4.17 | 5.35 / 6.26 | 7.15 / 8.34 |
| 40 | 3.17 / 3.64 | 4.76 / 5.47 | 6.36 / 7.30 |
| 48 | 2.88 / 3.28 | 4.32 / 4.91 | 5.76 / 6.55 |
| 64 | 2.48 / 2.78 | 3.73 / 4.16 | 4.97 / 5.55 |

Przykład warunkowy: dla SD 15 i celu połowy szerokości CI ≤5 pkt w co najmniej 90% powtórzeń wariant N=48 kompletnych obserwacji uczestników spełnia kryterium w modelu uproszczonym. Dla SD 20 żaden z rozpatrywanych wariantów nie spełnia tego kryterium. Próg 5 pkt jest ilustracyjny, nie minimalną istotną klinicznie różnicą. Nie wnioskować o mocy, skuteczności, wielkości efektu ani liczebności zatwierdzonej. Plan nie obejmuje braków, losowej zmienności scenariuszy, różnic sekwencji i błędów pomiaru; weryfikacja docelowego modelu mieszanego i symulacja z parametrami kalibracyjnymi są nadal wymagane.

## Reprodukcja

Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, izolowane obliczenie. PASS: asercja rzędu i wymiarów, wygenerowano 18 kombinacji. W i C poniżej to jawne odwzorowanie przypiętych stałych WILLIAMS i CONDITIONS oraz reguły allocation (S=0, A=1). Kod odtworzenia wykonanych obliczeń:

```python
import numpy as np
from scipy.stats import t
import hashlib

W = ((0,1,3,2),(1,2,0,3),(2,3,1,0),(3,0,2,1))
C = ((0,0),(1,0),(0,1),(1,1))
X = []
for i in range(8):
    for period, j in enumerate(W[i % 4]):
        a, c = C[j]
        scenario = (a + i // 4) % 2
        X.append([1,a,c,a*c,
                  *[int(period == p) for p in (1,2,3)],
                  *[int(i % 4 == p) for p in (1,2,3)],
                  scenario*(1-c), scenario*c])
assert np.linalg.matrix_rank(X) == 12 and np.shape(X) == (32,12)
rng = np.random.default_rng(20261209)
lines = ['rank 12/12; 32 rows']
for n in [16,24,32,40,48,64]:
    vals = []
    for sd in [10,15,20]:
        half = t.ppf(.975,n-1)*sd*np.sqrt(
            rng.chisquare(n-1,20000)/(n-1))/np.sqrt(n)
        vals.append(f'{np.median(half):.2f}/{np.quantile(half,.9):.2f}')
    lines.append(f'{n} ' + ' '.join(vals))
out = '\n'.join(lines) + '\n'
print(out, end='')
print(hashlib.sha256(out.encode()).hexdigest())
```

SHA-256 tekstowego wyniku (łącznie z końcowym LF): `b9c341be6a96e1777b17d1b7dbef51c88f8197a3511d11944a5eb183744da141`.

## Historyczna decyzja o precyzji i liczebności (2026-12-13; zastąpiona w zakresie N przez decyzję 2026-12-20 poniżej)

Przyjąć 5 pkt Mental Demand jako roboczą najmniejszą praktycznie interesującą różnicę projektową (nie MCID) i cel połowy szerokości 95% CI ≤5 pkt w co najmniej 90% powtórzeń. Pilotaż N=20 (2–3 osoby/slot, 80 zaplanowanych prób), niezależny od badania głównego. N=48 kompletnych uczestników stanowi plan odniesienia przy hipotetycznym SD kontrastu 15 pkt (p90 4,91 pkt); rekrutacja planistyczna 60 osób (7 pełnych bloków i blok 4, bufor 12). Nie usuwać uczestników z niekompletnymi danymi.

Przed zamrożeniem obliczyć SD kontrastu D z pilotażu i użyć co najmniej 15 pkt jako konserwatywnego minimum planistycznego. Przeprowadzić symulację docelowego LMM zgodnego z article.yaml (study.description) z brakami, efektami okresu i ustalonych scenariuszy, z uwzględnieniem niepewności parametrów. Wybrać liczebność rekrutowanych w wielokrotnościach 20 spełniającą kryterium precyzji; przy reszcie 4 po pełnych blokach 8 wylosować z góry jeden slot na każdą sekwencję i po dwa na rotację; uwzględnić ten schemat w symulacji LMM; jeśli potrzeba więcej niż 48 kompletnych, zwiększyć plan przed badaniem i uwzględnić braki w liczbie rekrutowanych. Jeżeli zasoby na to nie pozwolą, przed rekrutacją jawnie zmienić cel precyzji lub zakres wnioskowania. Nie używać średniego efektu pilotażu do wyznaczania N, nie zatrzymywać według p-value. 48/60 to liczebności planistyczne, nie finalnie zatwierdzona próba. Wyniki pilotażu nie służą potwierdzeniu H1.

## Pozostałe warunki odbioru T04

- technicznie: gotowy interfejs 2D (identyczna geometria, dostępność kontrolek i ścieżki S/A), kontrola wyróżnienia oraz resetu; weryfikacja procedury pomiaru, logowania, kodów zakończeń i limitu czasu;
- metodologicznie: ocena porównywalności scenariuszy, języka i kotwic skali, wariancji kontrastu i docelowej precyzji zgodnie z przyjętymi decyzjami; ostateczna liczebność i zamrożenie protokołu po pilotażu;
- organizacyjnie: kwalifikacja stanowiska, decyzja etyczna i zgoda właściciela na pilotaż/rekrutację; przed badaniem głównym zamrożenie protokołu i manifest dowodów.

T04 pozostaje BLOCKED dla badań z uczestnikami. Bez twierdzeń o równoważności psychometrycznej, bez danych empirycznych i bez zgód. Nie odblokowuje T05 i T06. Pełne CI i kompilacja osobno; audit-live UNAVAILABLE w tym środowisku.

Aktualizacja decyzji: 20/60 zastępuje plan rekrutacji 16/56 w celu stosowania wielokrotności 20; historyczna siatka precyzji i odniesienie 48 kompletnych pozostają niezmienione. Nie zakłada się pełnego zrównoważenia wszystkich ośmiu slotów w bloku częściowym.

## Partia projektowa LMM-01 (2026-12-14)

[Procedura Python](precision_lmm.py), [wynik JSON](T04_precision_batch01.json). N=60, po 20 replikacji na trzy warianty braków, seed 20261214. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, statsmodels 0.14.6; OPENBLAS_NUM_THREADS=1. Podstawa przydziału: main c12b8232d636cf45b60ac387959f4cf346fd4dfc; lokalnie odtworzono funkcje i stałe przydziału z odczytu źródła, nie pełny checkout. Kod i JSON zweryfikowane względem lokalnych Git blob SHA 05734df3376b69454bb6898ac4b2d74352c0572a oraz c4b953d4c392b5de1f5ff315fc50d386764deb48. SHA-256 JSON: 3a57c50a7b5e336bc447b919b4b3995f8f471a6bb12b043f02eff299f6258598.

Parametry wyłącznie hipotetyczne: SD interceptu 8, niezależnego nachylenia A 8, reszt sqrt(161), SD(D)=15 przed zaokrągleniem do 5 pkt i obcięciem do 0–100; doświadczenie Bernoulli(0,5), efekt złożoności 10 pkt, efekt A zero, niezależne braki MCAR. Model zawiera 13 efektów stałych (w tym doświadczenie) i losowy intercept oraz niezależne nachylenie A; fallback do interceptu przy niepowodzeniu. Przedziały normalne Walda, nie docelowe Satterthwaite/bootstrap. Mediana połowy CI i p90 tylko w dopasowaniach udanych, nieudane liczone jako nieosiągnięcie celu.

| Brak całych osób / ocen | Udane dopasowania | Mediana kompletnych | Mediana / p90 połowy CI | CI ≤5 pkt / wszystkie |
| --- | ---: | ---: | ---: | ---: |
| 0 / 0 | 19/20 | 60 | 3,818 / 4,218 | 19/20 |
| 20% / 0 | 20/20 | 47,5 | 4,436 / 4,915 | 18/20 |
| 10% / 3% | 19/20 | 48 | 4,094 / 4,565 | 19/20 |

Odtworzenie: OPENBLAS_NUM_THREADS=1 python manuscripts/MSC-AAL-P02/protocol/precision_lmm.py --n 60 --reps 20 --seed 20261214. Nie sumować próby technicznej 5 replikacji ani przerwanego przebiegu 100 replikacji z partią 01. Wynik wstępny potwierdza wykonalność procedury, nie kryterium doboru N. Małe B, dwa nieudane dopasowania, brak parametrów pilotażowych, ograniczenie do MCAR i przedziałów Walda. Przed finalnym N wymagana kalibracja po pilotażu, ocena niepewności parametrów i docelowa metoda CI. Nie powtarzać tej partii dla uzyskania większego B; następne partie powinny mieć odrębne ziarna i zachować checkpointy. T04 nadal nieukończone; bez zmiany statusu, zgód i hipotez.


## T04. Analiza wrażliwości precyzji GLS-01 (2026-12-20)

Celem jest ocena, czy plan 20/60 pozostaje realistyczny przy większej hipotetycznej zmienności i utracie ocen. To pomocniczy benchmark projektowy przed pilotażem, a nie zastąpienie estymacji REML, wybór ostatecznego N ani weryfikacja H1. Zachowano hierarchię hipotez, estymand i status protokołu.

Wykorzystano dokładnie macierz efektów stałych i generator przydziału z partii LMM-01. Dla każdej osoby i maski dostępnych obserwacji obliczono informację X_iᵀ V_i⁻¹ X_i, z macierzami ograniczonymi do dostępnych okresów. Założono niezależne efekty losowe interceptu i nachylenia A (SD=8 i 8) oraz reszty o wariancji 161 pkt². Macierz V = 64·11ᵀ + 64·aaᵀ + 161·I odtwarza SD kontrastu D równy 15 pkt przed zaokrągleniem i obcięciem skali. Dla SD 20 i 25 wszystkie składniki wariancji pomnożono przez (SD/15)²; proporcje pozostają stałe. Połowa szerokości normalnego 95% CI to 1,96·sqrt(hᵀ (Σ X_iᵀ V_i⁻¹ X_i)⁻¹ h), gdzie h definiuje kontrast H1. Macierz ma obejmować okres, sekwencję, doświadczenie i dwa kontrasty scenariuszy; przy braku zmienności doświadczenia pomija się wyłącznie tę kolumnę. Nie generowano ocen uczestników. Wartości średnich efektów nie mają wpływu na informację w tym modelu, lecz nie wolno przenosić tej własności na ograniczoną skalę lub nieignorowalne braki.

Siatka: N rekrutowanych 40, 60, 80, 100, 120; SD(D) 15, 20, 25 pkt; niezależna utrata całej osoby 0%, 20%, 10%, 20% oraz ocen wśród pozostałych uczestników 0%, 0%, 3%, 5% odpowiednio. Na każdą parę N i mechanizmu braków losowano 2000 projektów (łącznie 40 000), z odrębnymi losowaniami przydziału i doświadczeniem Bernoulli(0,5). Te same maski stosowano dla trzech SD, aby uzyskać porównywalną analizę wrażliwości. Nieudana identyfikacja kontrastu oznacza nieosiągnięcie celu. W 40 000 losowaniach nie stwierdzono deficytu rzędu. Kryterium: połowa CI ≤5 pkt w co najmniej 90% replikacji (w rekordach również 95% przedział Wilsona dla niepewności Monte Carlo).

Najmniejsze N w badanej siatce osiągające kryterium w modelu o znanej kowariancji (nie finalne N):

| Brak osób / ocen | SD 15 | SD 20 | SD 25 |
| --- | ---: | ---: | ---: |
| 0% / 0% | 40 | 80 | 100 |
| 20% / 0% | 60 | 100 | >120 |
| 10% / 3% | 60 | 80 | 120 |
| 20% / 5% | 60 | 100 | >120 |

W przypadku 20% utraty osób i 5% utraty pojedynczych ocen przy N=60 p90 połowy CI wyniosły 4,59; 6,12; 7,65 pkt dla SD 15, 20, 25. Dla SD 20, N=80 cel osiągnięto w 791/2000, a N=100 w 2000/2000 replikacjach. Dla SD 25, N=120 cel osiągnięto tylko w 228/2000. Wniosek: 60 rekrutowanych stanowi roboczy punkt odniesienia jedynie w zakresie mniejszej zmienności. W większej zmienności rozważyć rozszerzenie rekrutacji, zmianę projektu lub jawne ograniczenie celu precyzji przed badaniem głównym. Warunki T04 bez zmian.

Model zna prawdziwą kowariancję, pomija jej estymację, zaokrąglenie i ograniczenie ocen 0–100 oraz braki MAR/MNAR. Nie stanowi gwarantowanej dolnej granicy empirycznej szerokości CI. Przed ustaleniem N wymagane są SD i rozkład ocen z niezależnego pilotażu, symulacja docelowego REML z niepewnością parametrów, weryfikacja pokrycia CI i braki zależne od obserwowanych danych oraz analiza wrażliwości MNAR. Niezależnie od wyniku nie zmieniać liczebności na podstawie istotności H1.

Reprodukcja (Python 3.12.16; NumPy 2.3.5; SciPy 1.17.0; bez statsmodels w tym trybie):
```sh
OPENBLAS_NUM_THREADS=1 python manuscripts/MSC-AAL-P02/protocol/precision_lmm.py --oracle-grid --reps 2000 --seed 20261220 > /tmp/aal-oracle.json
```
[Pełne wyniki](T04_precision_oracle01.json), SHA-256 `5d3fe5412997ea2d04fd965dab9eed07b0dec4e4a822a2eef78fbaac12f39d1b`. Odczyt kodu bazowego na SHA `2d52cf69520509a3c412d040b99ba5f75415a611`; sprawdzono 240 niepustych macierzy informacji względem bezpośredniego XᵀV⁻¹X, osobliwość i stałe doświadczenie, kontrast z bezpośredniego odwrócenia pełnej macierzy, deterministyczność małej partii i kompletność 60 komórek: PASS. Historycznej partii REML nie powtarzano (statsmodels niedostępny lokalnie).


## Wiążąca decyzja projektowa o liczebności (2026-12-20)

N=60 rekrutowanych w badaniu głównym (240 planowanych prób), pilotaż 20 niezależnych osób (80 planowanych prób). Zastępuje wcześniejszą regułę wyboru N po pilotażu, w tym sugestię zwiększenia rekrutacji z GLS-01. Bez ponownej optymalizacji, zastępowania braków lub adaptacyjnego zatrzymywania. Zachować dostępne oceny częściowo obserwowanych uczestników. Hipotezy, estymand, model, blokowanie i kryteria pilotażu bez zmian. Wcześniejsze analizy pozostają historycznym materiałem opisującym niepewność przy założeniach projektowych; nie gwarantują precyzji przy stałym N. Pilotaż służy wykonalności, pomiarowi i opisowi niepewności. Nie powtarzano symulacji liczebności. ST-06, zgody, pilotaż i zamrożenie protokołu nadal konieczne; NO-GO dla rekrutacji i pomiarów.
