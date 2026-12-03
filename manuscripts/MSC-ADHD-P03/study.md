# MSC-ADHD-P03 — Wpływ obustronnej stymulacji słuchowej na regulację

**Program:** `arc-neuro` · **obszar:** `ndd` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `ACTIVE`.

## Projekt badania

**Przedmiot:** Wpływ obustronnej stymulacji słuchowej na regulację.

- **Proponowany wynik główny:** Różnica ograniczonego średniego czasu recovery między warunkami A i B, ważona na poziomie uczestnika; horyzont i reguła recovery wymagają zamrożenia. Zdarzenia przerwane ze względów bezpieczeństwa i braki telemetrii mają odrębne reguły analizy.
- **Zakres i odrębność:** Wymaga odrębnego przeglądu nowości i porównania ze źródłowym protokołem.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** brak jawnego powiązania w rejestrze.


## T02. Specyfikacja projektowa (E1, 2026-12-03)

Projekt, nie zamrożony protokół ani zgoda na ekspozycję. Właściciel naukowy: Mateusz Pomianek. Zgodny z projektowymi sekcjami 02–05 manuskryptu; T02 wymaga odbioru.

- A: parzysta liczba identycznych, niepokrywających się impulsów mono s(t), naprzemiennie L/R, z losowo zrównoważoną stroną początkową.
- B: te same impulsy w tych samych chwilach w obu kanałach jednocześnie, amplituda s(t)/sqrt(2) na kanał. Przy jednakowej liczbie impulsów nominalna suma kwadratów próbek oraz energia skumulowana na kanał są równe A. Szczyt kanałowy różni się o 3,01 dB cyfrowo; nie jest to dowód równej głośności. Nie korygować niezależnie poziomów po obejrzeniu wyników.
- C: identyczne instrukcje, słuchawki i planowane okno czasu bez eksperymentalnego dźwięku. W każdym warunku identyczny kontekst pomiarowy i brak adaptacji zależnej od przydziału.
- A-B identyfikuje efekt konkretnego wzorca stereo względem B, nie izolowany mechanizm półkulowy. B-C jest kontrastem łącznym dźwięku/rytmu. Różnice lokalizacji, szczytu i saliencji należy zmierzyć oraz raportować; nie deklarować pełnego dopasowania bez T03.
- T03: niezależny pomiar kanałów, przesłuchu, fizycznych poziomów średnich i szczytowych, energii, widma i znaczników czasu; wersjonowana konfiguracja. Częstotliwość próbkowania, przebieg, obwiednia, rytm, liczba impulsów, czas ekspozycji, limity poziomu i tolerancje wymagają kwalifikacji przed zamrożeniem; brak wartości zatwierdzonych.
- Projekt crossover: sześć permutacji ABC, ACB, BAC, BCA, CAB, CBA, równomierny losowy przydział sekwencji na poziomie dziecka w blokach sześciu; generator z zapisanym seedem, ograniczenie dostępu do listy przydziałów przed rozpoczęciem sekwencji; w trzecim okresie warunek jest przewidywalny z dwóch wcześniejszych. Nie deklarować zaślepienia; kwalifikację oprzeć na jawnych kryteriach i rejestrować oczekiwania przed ujawnieniem. Kwalifikacja epizodu przed ujawnieniem bieżącego warunku. Nie zastępować opuszczonych ekspozycji według wyniku; nie wymuszać następnej ekspozycji. Zapisywać wszystkie przydziały, dostarczenie, odmowę, stop, okres i poprzedni warunek. Przydział sekwencji i selekcja późniejszych epizodów mogą być zależne od wcześniejszej ekspozycji; nie utożsamiać analizy dostępnych epizodów z pełnym efektem strategii.
- Washout: wspólny minimalny odstęp po zakończeniu poprzedniego epizodu oraz ponowna kwalifikacja behawioralna i komfortu. Czas i progi do zamrożenia po kwalifikacji; brak gotowości oznacza brak kolejnej ekspozycji, nie automatyczne skrócenie odstępu. Analiza kolejności i pierwszego okresu, bez wyboru korzystnego podzbioru.
- Bezpieczeństwo: natychmiastowy stop na życzenie dziecka/opiekuna lub przy bólu, dyskomforcie, przeciążeniu, zawrotach głowy albo awarii bezpieczeństwa. Bez kary, wymogu dokończenia i samoczynnego wznowienia. Ocena komfortu przed i po ekspozycji, rejestr odmów i przerwań. Limity dawki i kryteria akceptowalności zatwierdzić przed badaniem.
- Estymand: różnica uczestnikowo ważonego RMST A minus B, od wspólnej kotwicy monitorowania do jednego wspólnego tau dla wszystkich dzieci i warunków. Planowane okno przed monitorowaniem identyczne w A/B/C; rzeczywiste przerwania i T_pre raportować. Przerwanie bezpieczeństwa po rozpoczęciu przydzielonego okresu, również przed kotwicą monitorowania, a przed kwalifikującym recovery oznacza brak kwalifikującego recovery do tau w złożonym punkcie końcowym. Brak recovery przy pełnym monitoringu oznacza prawostronne cenzorowanie na tau; brak telemetrii pozostaje nieznany. Nie mylić tych stanów.
- Plan analizy: porównanie przypisanych warunków, nie tylko ukończonych ekspozycji; estymator RMST z równą wagą dziecka, przedział ufności z resamplingiem na poziomie dziecka, uwzględnienie okresu i sekwencji. Brakująca obserwacja: granice dla ograniczonego czasu w [0,tau], z uwzględnieniem ostatniego pewnego czasu bez recovery; przerwane sekwencje i różnicową dostępność raportować osobno. Analiza pierwszego przydzielonego okresu jako diagnostyka carryover; analiza as-delivered opisowa. B-C wtórny; A-C opisowy. Próg praktycznej użyteczności, dopuszczalna częstość stop, tau, reguła recovery oraz liczebność pozostają niezamrożone. Dla pełnych planowanych okresów kontrast obejmuje historię sekwencji; interpretacja jako efekt bezpośredni wymaga braku istotnego carryover i selekcji. Pierwszy okres daje niezależny od wcześniejszej ekspozycji kontrast randomizowany. Dla każdego planowanego okresu Y=min(T,tau): recovery obserwowane [t,t], brak recovery przez tau lub stop przed recovery [tau,tau], utrata obserwacji po ostatnim pewnym czasie t bez recovery [t,tau], okres nierozpoczęty [0,tau] jako hipotetyczny wynik, nie obserwacja; odmowę lub stop po rozpoczęciu okresu klasyfikować według reguły bezpieczeństwa, a awarię techniczną bez znanego wyniku jako brak danych. Granice średniej różnicy A-B: mean(L_A-U_B), mean(U_A-L_B) po wszystkich losowo przydzielonych dzieciach; nie zakładać, że granice identyfikują efekt bezpośredni. Przy pełnej obserwacji estymator to średnia różnic Y_A-Y_B; przy brakach raportować granice i analizę scenariuszową, nie wybierać arbitralnego punktu. Bootstrap uczestników z zachowaniem całej sekwencji, stratyfikacja według sekwencji przy wystarczającej liczebności; percentylowy bootstrap pozostaje eksploracyjny: symulacja T02 wykazała niedostateczne pokrycie dla pełnych danych. Podstawowa konserwatywna bramka niepewności: przedział [mean(L_A-U_B)-r, mean(U_A-L_B)+r] obcięty do [-tau,tau], gdzie r=tau*sqrt(2*ln(40)/n), na podstawie nierówności Hoeffdinga i sumy dwóch jednostronnych błędów po 0,025. Wymaga niezależności dzieci warunkowo względem ustalonej alokacji, wspólnego tau i równych wag; dotyczy średniego celu warunkowego dla zrealizowanego układu sekwencji. Nie gwarantuje identyfikacji efektu bezpośredniego. Małe próby opisowo; szeroki przedział oznacza niekonkluzywność. Pierwszy okres: różnica średnich między przydzielonymi A i B, z analogicznymi granicami. Nie korygować głównego kontrastu o zmienne po przydziale.


## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-regulation-mobile`** (`APP-ARC-02`): rola `PRIMARY`, decyzja `SOURCE_VALIDATION`; status repozytorium `EXISTS_NOT_VERIFIED`.

## Biblioteki

- **`lib-adapt`**: status `EXISTS_NOT_VERIFIED`, proponowana zależność przez `app-regulation-mobile`. Brak potwierdzonej integracji.
- **`lib-events`**: status `EXISTS_NOT_VERIFIED`, proponowana zależność przez `app-regulation-mobile`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Istnienie repozytoriów potwierdzono 2026-12-03; integracja, wersje wykonawcze i gotowość badawcza pozostają niezweryfikowane. Wpisy są planem zależności, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.


## Imported manuscript and scientific contracts

The complete source is [main.tex](main.tex). Prospective manuscript; not a completed study. The following contract snapshots complement the manuscript; their presence does not authorize participant recruitment.

- [contracts/docs/active_control_specification.md](contracts/docs/active_control_specification.md)
- [contracts/docs/ethics_safety_regulatory.md](contracts/docs/ethics_safety_regulatory.md)
- [contracts/docs/measurement_and_telemetry.md](contracts/docs/measurement_and_telemetry.md)
- [contracts/docs/safety_interaction_rules.md](contracts/docs/safety_interaction_rules.md)
- [contracts/docs/statistical_reporting_policy.md](contracts/docs/statistical_reporting_policy.md)
- [contracts/docs/telemetry_specification.md](contracts/docs/telemetry_specification.md)
