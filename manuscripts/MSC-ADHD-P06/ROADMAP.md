# Roadmap MSC-ADHD-P06

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Stan źródłowy: IDEA / DEFER. Plan proponowany, nie stanowi zamrożenia protokołu ani autoryzacji akwizycji. Właściciel naukowy: Mateusz Pomianek.

- [ ] T1: Utrzymać DEFER do oceny odrębności wobec P02/P05 oraz wykonalności synchronizacji.
- [ ] T2: Po decyzji GO zdefiniować wspólny punkt predykcji, kwalifikację epizodów i obsługę utraty obserwacji.
- [ ] T3: Zamrozić kontrast Briera ważony po osobach, modele, podziały, kalibrację i próg użyteczności; symulacja liczebności w Pythonie.
- [ ] T4: Po wymaganych zgodach i technicznym GO pilotaż multimodalny; bez dowodzenia synergii na podstawie samego projektu.
- [ ] T5: Walidacja uczestnikowa, ablacje, analiza braków, przedziały niepewności i raport APA.

Bramka końcowa: udokumentowane dowody, testy na dokładnym SHA, ocena metodologiczna i decyzja właściciela. Statusy naukowe nie zmieniają się automatycznie.

## Uzupełnienia wykonawcze

Źródła: [study.md](study.md), [main.tex](main.tex); powiązane zadania programu: [MSC-ADHD-P02](../MSC-ADHD-P02/ROADMAP.md), [MSC-ADHD-P05](../MSC-ADHD-P05/ROADMAP.md).

Po GO w T2 zdefiniować recovery niezależnie od predyktorów; w T3 porównać modele unimodalne i fuzję z maskami jakości, bez przecieku między osobami. Symulacja awarii modalności nie zastępuje walidacji empirycznej. W T5 raportować kalibrację i przyrost trafności względem samej telemetrii.

Przed wykonaniem ustalić pierwsze nieukończone zadanie z dostępnych dowodów. Zachować bramki i kolejność T1–T5; nie powielać kolejki Issues. Przed zgłoszeniem artykułu przeprowadzić audyt redakcyjny, kompilację i weryfikację zgodności wniosków z dowodami. Zgłoszenie wymaga odrębnej decyzji.

## Ustalenia wstępne T01/T1 (2026-11-30/12-01)

Potencjalna odrębność od P05 wynika z predykcji wznowienia i wymaga wykazania dodatkowej wartości fuzji EEG, mimiki i telemetrii. Odrębność oceniono jedynie częściowo; wykonalność synchronizacji i kwalifikacja aparatury pozostają niepotwierdzone. Offset, dryf, jitter i artefakty ruchowe wymagają weryfikacji. T1 otwarte, T2–T5 niedostępne bez GO; IDEA/DEFER bez zmian.

Zachowano wyłącznie dostępne streszczenie wcześniejszego przeglądu dokumentacyjnego. Pełna macierz dowodów i pierwotne materiały nie są dostępne; aktualny audyt źródeł i testy nie zostały wykonane. Notatka nie zmienia kryteriów odbioru, statusu naukowego ani zgód.


## Ocena dokumentacyjna T1 (2026-12-02)

Źródła odczytano na HEAD PR #112 3dfe60dab629603afcc13bfc032fc9441f5f587a, baza main 13a51a9e9018313f85d8d7fdb938a6e1acff3009. T1: PARTIAL; IDEA / DEFER utrzymane.

| Projekt | Punkt końcowy i kontrast | Granica względem P06 |
|---|---|---|
| [P02](../MSC-ADHD-P02/sections/04_analysis.tex) | Samoopis nadmiernej trudności bloku przy zaplanowanym check-in; sparowany kontrast log-loss po dzieciach, model bez kamery wobec rozszerzenia kamerowego. | Inna etykieta, punkt predykcji i miara główna. |
| [P05](../MSC-ADHD-P05/sections/02_measurement_model.tex) | Odległość widmowa EEG od referencji reguły docelowej i czas stabilnego powrotu; reguły jakości i cenzorowania. | Inny punkt końcowy, neurofizjologiczny, nie prognoza binarnego wznowienia zadania. |
| [P06](main.tex) | Predykcja poprawnego wznowienia w [5,30] s na podstawie informacji z [0,5) s, w epizodach bez wcześniejszego wznowienia; kontrast Briera ważony jednakowo po osobach. | Odrębność koncepcyjna, lecz nie dowód zewnętrznej nowości ani empirycznej synergii. |

Warunki dalszej kwalifikacji: (1) uzgodnić z protokołami P02/P05 definicje epizodu i początku monitorowania, populację oraz możliwość wykorzystania wspólnych danych bez podwójnego raportowania; (2) ocenić przyrost fuzji względem modeli telemetria + mimika i telemetria + EEG na identycznych epizodach, z kontrolą dostępności sygnałów; sam kontrast pełnego modelu z telemetrią nie dowodzi interakcji modalności; (3) przed GO potwierdzić autoryzowany dostęp do zegarów i strumieni EEG, kamery oraz telemetrii na ST-07.

Proponowana kontrola synchronizacji bez uczestników po uzyskaniu dostępu do aparatury: niezależny wspólny znacznik rejestrowany na początku, w trakcie i na końcu sesji, oddzielne znaczniki dopasowania i walidacji; raport mediany, P95 i maksimum bezwzględnego błędu czasowego dla każdej modalności, offsetu, dryfu, jitteru, utraty pakietów/klatek i resetów zegara. Uwzględnić niepewność znaczników i sprawdzić, czy próbki lub okna przy granicy 5 s nie przenoszą informacji z okna wyniku; przypadki niejednoznaczne oznaczać jako niekwalifikujące się do predykcji. Próg dopuszczalnego błędu wymaga uzasadnienia względem cech i granic czasowych; nie przyjmować bez weryfikacji testowej tolerancji P05 jako progu dla P06. Zależność: [dowody syntetyczne P05](../MSC-ADHD-P05/ROADMAP.md) są częściowe i nie kwalifikują fizycznej synchronizacji trzech modalności. Ruch i EMG pozostają potencjalnymi wspólnymi źródłami sygnału pozornego.

Kontrola dokumentacyjna: odczyt źródeł i zgodności punktów końcowych wykonany. Fizyczna synchronizacja, kwalifikacja ST-07 i empiryczna synergia: NOT_VERIFIED. Lokalny checkout i wymagany audit-live: UNAVAILABLE (DNS github.com); odczyt konektorem nie zastępuje audit-live ani CI. Ryzyko R1, wyłącznie dokumentacja; bez zmiany protokołu, statusu, danych, zgód lub workflow. Testy dokładnego SHA i bramka merge wymagane. T1 nadal otwarte; T2–T5 bez GO. Nie uruchamiano akwizycji ani pilotażu.

## T1: rozstrzygnięcia E1 (2026-12-03)

Przegląd na HEAD d70dfb30a0f939ba72516e95c2bc8374742f9f57, źródła: [P01 telemetria](../MSC-ADHD-P01/contracts/docs/telemetry_specification.md), [P02 study](../MSC-ADHD-P02/study.md), [P05 model](../MSC-ADHD-P05/sections/02_measurement_model.tex), study.yaml P06. F01: P01 rozdziela czas zakłócenia, początek monitorowania i potwierdzenie stabilności. P06 obecnie odnosi okna do zakłócenia; proponować odrębne przechowywanie obu znaczników i jawne rozstrzygnięcie kotwicy przed GO, bez cichej zmiany hipotezy. Poprawne wznowienie nie jest automatycznie wejściem w stabilną sekwencję P01. F02: koniec okna, ostatnia próbka i dostępność obliczonej cechy muszą poprzedzać punkt predykcji; retrospektywne potwierdzenie stabilności nie może być predyktorem. F03: P02 planuje check-in poza otwartym recovery; wspólna próba wymaga potwierdzenia populacji, zgód, zgodności protokołów i jawnego raportowania współdzielenia, nie stanowi niezależnej replikacji. F04: ST-07 niezweryfikowane, brak dowodu wspólnego zegara i dostępu do interfejsów; nominalne parametry P05 nie wystarczają. Przed GO wymagane są kwalifikacja bez uczestników, udokumentowana tolerancja błędu względem okien cech, dostępność cech w czasie rzeczywistym i decyzja właściciela. T1 PARTIAL, T2–T5 bez GO. Wyłącznie przegląd dokumentacyjny; brak testu sprzętowego, audit-live i zamrożenia protokołu.

## T1: kandydacka kwalifikacja synchronizacji E2 (2026-12-03)

Projekt techniczny, nie zatwierdzony protokół. Zegar monotoniczny telemetrii jako referencja; dla każdej modalności mapowanie t_ref=a+b*t_sensor, z oddzielną walidacją znacznikami niewykorzystanymi do dopasowania. Rejestrować znaczniki początku, środka i końca sesji oraz opóźnienie dostępności cech. Wstępny budżet inżynierski: P95 bezwzględnego błędu <=50 ms, maksimum <=100 ms, z uwzględnieniem niepewności znacznika; dodatkowo maksimum nie większe niż 10% najkrótszego okna cechy. Progi kandydackie, nie dowód ani uzasadniony klinicznie standard; zweryfikować względem rzeczywistych cech. Raportować liczbę znaczników, medianę, P95, maksimum, dryf, straty, duplikaty, resety i opóźnienia obliczeń; reset unieważnia segment do ponownej kwalifikacji. Brak danych nie jest brakiem recovery.

Dla punktu predykcji c=t0+5 s, przy górnym ograniczeniu błędu czasowego u, koniec okna i ostatnia próbka po mapowaniu powiększone o u muszą być ściśle wcześniejsze niż c; początek okna pomniejszony o u nie może poprzedzać t0. Czas rzeczywistej dostępności cechy z jego niepewnością także musi być <c. Nie używać filtracji z przyszłymi próbkami ani korekt dopasowanych do zdarzeń wynikowych; niepewne przypadki wykluczyć z kwalifikacji i raportować pokrycie. Próg P95 nie jest gwarancją dla pojedynczej próbki; wymagany konserwatywny budżet dla konkretnego segmentu. GO wymaga dowodów stanowiskowych, dostępu i decyzji właściciela. T1 PARTIAL; T2–T5 bez GO. Nie wykonano testów sprzętowych ani audit-live.

E3: [syntetyczne testy granic](tests/test_timing.py), commit a121a85b668b691a6c454e7d0899f4436febcb24. Lokalnie Python 3.13.5: 8/8 PASS przed zapisem. Wspólny budżet błędu jest założeniem; test nie kwalifikuje zegarów ani aparatury. T1 PARTIAL; CI finalnego SHA wymagane.

E4: F07, odrzucanie flag innych niż True; 8/8 PASS (Python 3.13.5), zgodny blob ad78b8b45491b0c86cc239b2247b7aa383425605. Commit a7521543c0893aa23d18ce7957026449e4ff3b55. CI wymagane.

Decyzja projektowa 2026-12-13: Wybrano kotwicę zakłócenia i cztery zagnieżdżone modele ridge logistic na wspólnych epizodach; minimalny projektowy przyrost Briera 0,01 i CI, dwa wtórne kontrasty z pojedynczymi modalnościami (Holm). Preferować prostszy model, jeśli fuzja nie daje dodatkowego przyrostu. Bez utożsamiania przyrostu z synergizmem; T1 PARTIAL i odroczenie zachowane.

22.12.2026: T1 uzupełniono dokumentacyjnie: model zegara, warunki okna i estymand formalnie opisane w main.tex; Neverova i in. (2016), DOI 10.1109/TPAMI.2015.2461544, to precedens odporności fuzji na brak sygnału, nie dowód synergii EEG. Uzupełniono porównanie z NDD-P01; konieczna kwalifikacja odrębności i sprzętu. DEFER, T1 PARTIAL, T2–T5 bez GO. Bez akwizycji, zmiany statusu ani wykonania symulacji.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** badanie lub walidacja metodologiczna zgodnie z zakresem zaakceptowanych dowodów. Bramka wejściowa: T1–T5 i końcowy odbiór; oddzielna kwalifikacja EEG, mimiki i zachowania; przyrost informacji względem prostych komparatorów. Obecne odroczenie/HOLD pozostaje w mocy; kolejne etapy możliwe tylko po dopuszczeniu odpowiedniego zakresu przez właściciela.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T1–T5 i końcowy odbiór, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
