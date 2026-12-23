# MSC-ADHD-P10 — Wnioskowanie o czasie recovery przy cenzorowaniu i niepełnej obserwacji

**Program:** `arc-neuro` · **obszar:** `ndd` · **rodzaj:** `IDEA` · **etap źródłowy:** `DEFER`.

## Projekt badania

**Przedmiot:** Wnioskowanie o czasie recovery przy cenzorowaniu i niepełnej obserwacji.

- **Proponowany wynik główny:** Bezwzględne obciążenie estymacji CIF poprawnego powrotu do 30 s; definicja i plan poniżej.
- **Zakres i odrębność:** Wymaga odrębnego przeglądu nowości i porównania ze źródłowym protokołem.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-ADHD-P01`, `MSC-ADHD-S02`.

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-regulation-mobile`** (`APP-ARC-02`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-regulation-mobile`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-regulation-mobile`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

## T02. Projekt estymandu i plan analizy (2026-12-03)

Projekt prospektywny, niezamrożony; wyłącznie symulacja. Jednostka: kwalifikowany epizod, z początkiem ryzyka w chwili rozpoczęcia fazy powrotu do celu (t=0), określonej przez kontrakt zdarzeń S02; kliniczny próg poprawności pozostaje poza zakresem. W generatorze jeden niezależny epizod na jednostkę; dla przyszłych powtarzanych epizodów bootstrap uczestników i jawne ważenie epizodów, bez założenia niezależności wewnątrz uczestnika.

Pierwsze zdarzenie: J=1 poprawny powrót, J=2 definitywne porzucenie uniemożliwiające powrót w tym epizodzie. Przejściowa przerwa nie jest porzuceniem. Pełne okno bez zdarzenia kończy się administracyjnie w 30 s; utrata obserwacji jest osobnym mechanizmem, nie dowodem porzucenia. Zdarzenie udokumentowane dokładnie w 30 s wlicza się do wyniku. Przy nierozstrzygalnej kolejności nie przypisywać arbitralnie typu. Przedział (L,U] zachować bez imputacji punktowej w analizie głównej; znane pierwsze recovery z U<=30 rozstrzyga wynik horyzontowy, a przedział przecinający 30 s pozostaje niepewny. Brak typu zdarzenia także pozostaje niepewny.

Estymand F_R(30)=P(T<=30,J=1). Wynik główny: |średnia estymat F_R(30) minus prawda generatora|, nie średnia bezwzględnych błędów. H1 pozostaje bez zmian. Raportować też bias ze znakiem, pokrycie nominalnego 95% CI, MCSE oraz liczbę nieudanych replikacji (osobny mianownik; nie ukrywać niepowodzeń).

Minimalny generator: niezależne wykładnicze czasy ryzyk warunkowo względem binarnej kowariaty X; prawda warunkowa F_R(t|X)=lambda_R/(lambda_R+lambda_A)*(1-exp(-(lambda_R+lambda_A)*t)), marginalizacja po znanym rozkładzie X. Kandydaci parametrów do odbioru E5: P(X=1)=0.5, lambda_R=0.05 lub 0.025/s zależnie od X, lambda_A=0 lub 0.02/s; cenzorowanie wykładnicze o intensywności 0, 0.01/s lub 0.005/0.03/s zależnie od X. W scenariuszu nieobserwowanego stanu ukryć X przed estymatorem. Okna obserwacji co 5 s oraz luka obejmująca horyzont stanowią osobny scenariusz; typ i kolejność zdarzeń nie są automatycznie znane. N=200 i 500, M=1000, B=399 bootstrapów na replikację, seed=20261203; raportować MCSE, a przy niewystarczającej precyzji zwiększyć M przed interpretacją. Parametry są decyzjami projektowymi, nie danymi empirycznymi.

Porównanie 1-KM (ryzyko netto przy cenzorowaniu porzucenia), AJ (dokładne czasy i niezależne cenzorowanie), IPCW-AJ (warunkowo niezależne cenzorowanie, dodatniość, poprawny model G(t|X)). W bootstrapie ponownie dopasować model wag; raportować ekstremalne wagi i efektywną liczebność. Nie stosować AJ do imputowanych dokładnych czasów jako analizy głównej dla danych przedziałowych. Dla niepełnej obserwacji podać proste granice horyzontowe: udział rozstrzygniętych recovery do 30 s oraz ten udział powiększony o wszystkie nierozstrzygnięte epizody; granice identyfikacyjne, nie CI. Przy MNAR nie deklarować identyfikacji punktowej. Analiza wrażliwości w T05. Kontrola bez konkurencji: AJ i 1-KM powinny być zgodne na tych samych dokładnych danych. T03 implementuje kod i testy, T04 ocenia bias i pokrycie; bez nowych estymatorów i bez badań ludzi.

Doprecyzowanie E4: nominalny 95% CI wyznaczać metodą percentylową bootstrapu (kwantyle 0,025 i 0,975; ponowne dopasowanie wag). Nie raportować CI, gdy mniej niż 95% z 399 prób daje poprawną estymatę; pokrycie warunkowe liczyć wśród poprawnych CI oraz osobno podać odsetek poprawnych CI względem wszystkich zaplanowanych replikacji. MCSE pokrycia = sqrt(p*(1-p)/m), MCSE bias = SD(estymat)/sqrt(m), gdzie m jest właściwym mianownikiem. Docelowo MCSE pokrycia <=0,01 i MCSE bias <=0,005; zwiększać M przed interpretacją, jeżeli kryteria nie są spełnione. Dla porównania H1 używać tych samych replikacji dla obu estymatorów i podać różnicę bezwzględnych bias oraz jej niepewność (sparowany bootstrap replikacji Monte Carlo). Granice identyfikacyjne oceniać przez zawieranie prawdy i szerokość, nie mieszać z pokryciem CI. Gdy w warstwie X brak obserwowalnego wsparcia dla wag, zgłosić niepowodzenie, nie zastępować wag arbitralnie. Parametry i reguły są prospektywne; nie stanowią wyników.


## Decyzja audytu 2026-12-13

Choose by identification assumptions. With exact event types/times and independent observation loss, use Aalen-Johansen (AJ); if loss is conditionally independent given observed X, with adequate positivity and a qualified censoring model, use IPCW-AJ. 1-KM is a net-risk comparator only. With unobserved informative loss report horizon bounds and explicit sensitivity assumptions, not an identified point; with interval/gap data use existing horizon bounds, never midpoint imputation. With S02 rates, analytic CIF is 0.5191750127 versus 0.6522516436 for hypothetical marginal risk if abandonment is removed (difference 0.1330766308, Python direct evaluation); the latter is not necessarily the marginal limit of 1-KM under heterogeneous risks. Thus the estimands differ before Monte Carlo comparison. Retain H1 and paired absolute-bias contrast. Complete the checkpoint grid without duplicating valid batches; report empirical coverage with failed fits in denominator separately, MCSE and positivity diagnostics. Existing incomplete checkpoints do not establish benchmark PASS; 30 s inclusive endpoint here is distinct from the strict confirmation boundary in P01.


## Wyniki syntetyczne 0.2.0

[Kanoniczny benchmark](results/T04-summary.json), [rozszerzenie precyzji](results/precision-extension/summary.json) i [analiza horyzontowa](results/horizon-audit.json). Ukończono 12 000/12 000 prób, sprawdzono 30 000 rekordów, dodatkowo 500 replikacji S03 N200. AJ ma niższe bezwzględne obciążenie względem CIF w ośmiu konfiguracjach z konkurencją; 1-KM jest komparatorem innego estymandu. IPCW ogranicza błąd przy adekwatnym modelu obserwowanej kowariaty, nie identyfikuje ukrytej utraty. Granice dla zrealizowanego odsetka pokryły 8000/8000 odtworzonych prawd próby; nie są PU populacji. Status DEFER dla danych ludzi i kwalifikacji klinicznej bez zmian.
