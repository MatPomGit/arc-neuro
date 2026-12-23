# ROADMAP — MSC-ATTACH-P03

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues tylko dla konkretnych usterek, blokad i wspólnych zależności. Nie przyznaje nowych zgód.

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zmienia statusu naukowego ani zgód. Powiązany [plan programu](../../ROADMAP.md#attachment-dynamics), nie stanowi dowodu ani zezwolenia. Przed realizacją uzgodnić aktualne Issues i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Ustalić mapę konstruktu, pulę pozycji, zagrożenia procesu odpowiedzi i odrębne próby EFA/CFA. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | PASS (GO dla przygotowawczego T02; DEFER dla badań z ludźmi) |
| T02 | Symulować precyzję, zaplanować wywiady poznawcze, ocenę ekspercką i osobną decyzję GO/DEFER/STOP; rekrutacja dopiero po zgodach. | Jawny protokół, metryka i plan analizy; kod Python, jeśli dotyczy | T01 GO | PARTIAL |
| T03 | Po zatwierdzeniu protokołu ocenić strukturę, rzetelność i trafność na niezależnych próbach, z raportem obciążenia uczestników. | Raport z dowodami, niepewnością i ograniczeniami | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: T02, symulacja precyzji i przygotowanie protokołu; bez rekrutacji. Statusy nie cofają potwierdzonych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Kryteria szczegółowe i bramki (status i dowody w roadmapie)

### Etap szczegółowy — [validate] [P1] MSC-ATTACH-P03: M03 psychometric design and ethical gate
- [ ] AI: inventory items, construct map, cognitive response threats and independent EFA/CFA sample-size/power simulations.
- [ ] AI: prepare separate protocol, data dictionary, consent and anonymization plan; quantify anticipated respondent burden.
- [ ] Human gate: decide whether new human psychometric validation is scientifically necessary and obtain ethics/governance determination before contacting anyone.
- [ ] AI after approval: freeze reproducible preregistration and analysis plan, leaving recruitment unstarted.

### Definition of Done
Explicit GO/DEFER/STOP, prospective independent development/confirmation datasets specified, written authorization evidence only when real.

## T01: macierz dowodów i decyzja (2026-12-03)

Wersja 0.1.0; podstawa źródłowa: SHA `3f9efe646c56a592b64122154b27516d96a33d83`. Weryfikacja dotyczy projektu pomiarowego, nie trafności empirycznej. Pula 30 oryginalnych, niezwalidowanych pozycji w [planie pomiarowym](human_study/measurement_plan.md) pozostaje jedynym źródłem brzmienia pozycji. Kontrola identyfikatorów: 30/30 unikatowych, po 5 w każdej z sześciu warstw.

| Warstwa / ID | Intencjonalna próba zmiany | Najbliższe alternatywne wyjaśnienie i zagrożenie odpowiedzi |
| --- | --- | --- |
| B01–B05 | Natężenie i forma bliskości | Utrzymanie relacji, lęk/unikanie; kierunek zmiany i okazja do kontaktu; B01/O01 możliwa redundancja |
| D01–D05 | Dostępność i czas kontaktu | Proces wpływu, tolerancja niepewności, kontrola przymusowa; praca i rozłąka determinują okazje; D01/I01 możliwa redundancja |
| A01–A05 | Autonomia, prywatność i granice | Asertywność, sprawczość, dominacja; propozycja vs narzucenie ograniczeń; A04/O03 możliwa redundancja |
| K01–K05 | Organizacja rozmów o sporach | Radzenie sobie w parze, asertywność, komunikacja; brak konfliktu to brak okazji, nie niska cecha |
| I01–I05 | Obieg informacji i sygnalizowanie potrzeb | Utrzymanie relacji, regulacja emocji, asertywność; potrzeby emocjonalne vs zmiana reguł przekazu |
| O01–O05 | Organizacja wspólnych działań i decyzji | Władza relacyjna, negocjacje, podział obowiązków; okazje zależne od kohabitacji i trybu życia |

Dodatkowe źródła porównawcze sprawdzone 2026-12-03 (metadane, abstrakty, dostępny opis konstruktu; nie pełny audyt wszystkich chronionych pozycji):

| Komparator / źródło | Ocena zagrożenia i rozróżnienie |
| --- | --- |
| Relationship Power Inventory, Farrell, Simpson i Rothman (2015), [DOI](https://doi.org/10.1111/pere.12072); przegląd Junkins i in. (2026), [DOI](https://doi.org/10.1111/jftr.70019), online 2025 | Bardzo wysokie: obejmuje proces wpływu i jego wynik, również inicjowanie spraw. Rozróżnienie: bezwzględna częstość prób zmiany przy okazji vs względna przewaga nad partnerem i skuteczność. RPI, szczególnie wymiar procesu, obowiązkowy kandydat do bezpośredniego porównania; nie wystarcza sam ECR-R. |
| Asertywność, Rathus (1973), [DOI](https://doi.org/10.1016/S0005-7894(73)80120-0) | Wysokie: inicjowanie rozmów i wyrażanie potrzeb; odróżnić wyrażenie stanowiska od próby zmiany ustaleń relacyjnych. |
| Sprawczość, Tapal i in. (2017), [DOI](https://doi.org/10.3389/fpsyg.2017.01552) | Umiarkowane: subiektywna kontrola własnych działań vs kontekstowe próby zmiany relacji. |
| Potrzeba kontroli, Burger i Cooper (1979), [DOI](https://doi.org/10.1007/BF00994052) | Wysokie: preferencja kontroli vs obserwowalny samoopis częstości prób. |
| Nietolerancja niepewności, Carleton i in. (2007), [DOI](https://doi.org/10.1016/j.janxdis.2006.03.014) | Umiarkowane: motyw ograniczenia niepewności nie jest warunkiem definicyjnym działania. |
| Kontrola i dominacja, Pulerwitz i in. (2000), [DOI](https://doi.org/10.1023/A:1007051506972); Graham-Kevan i Archer (2009), [DOI](https://doi.org/10.1016/j.evolhumbehav.2009.06.007) | Wysokie: władza decyzyjna i kontrola partnera; rozdzielić inicjację, przymus, zgodę i skutek. SRPS ma specyficzny kontekst seksualny i nie jest automatycznie uniwersalnym komparatorem. |
| Radzenie sobie w parze, DCI, Xu i in. (2016), [DOI](https://doi.org/10.1037/pas0000329) | Wysokie dla K/I: wspólne radzenie sobie ze stresem vs zmiana warunków interakcji niezależnie od stresora. |

Wcześniejszy audyt Stafford, Hofmann, Williams i Fraley pozostaje w planie pomiarowym. Nie kopiowano pozycji komparatorów. Dostępność autoryzowanych polskich wersji, prawa do użycia i adekwatność populacyjna pozostają niezweryfikowane. RPI może wyeliminować potrzebę opracowania osobnej skali: jeśli treść i wynik procesu wpływu wyjaśnią tę samą informację, należy ograniczyć projekt do adaptacji istniejącego pomiaru lub zakończyć prace nad nowym konstruktem.

Proces odpowiedzi: cztery tygodnie i bieżący związek, odrębna okazja i częstość próby; brak okazji, nieadekwatność i odmowa nie są zerem. Kotwice porządkowe nie są dokładnymi licznikami; kategorie okazji i działania wymagają sprawdzenia spójności (np. jedna okazja vs bardzo częste działanie). Nie wyznaczać latentnej cechy ze stosunku dwóch ordinalnych odpowiedzi. Pula reprezentuje głównie jawne inicjowanie zmian, a nie wszystkie formy wpływu; nie poszerzać konstruktu po obejrzeniu danych potwierdzających. Wywiady mają sprawdzić celowość, pamięć, znaczenie propozycji, społecznie pożądaną odpowiedź, zachowania rutynowe i ryzyko niejednoznacznych kotwic.

Próby: niezależne kohorty rozwojowa EFA i potwierdzająca CFA, oddzielne wersje formularza; brak przenoszenia uczestników i strojenia CFA na jej danych. Retest nie jest trzecią niezależną próbą. Domyślna rekrutacja pojedynczych osób bez identyfikatorów partnera nie gwarantuje wykrycia dwóch członków pary; przed akwizycją zatwierdzić procedurę ograniczenia ponownego udziału i ryzyka zależności, bez dodatkowych identyfikatorów lub nieautoryzowanego łączenia par. Liczebności i metryki precyzji pozostają zadaniem T02.

**Decyzja T01: GO** wyłącznie dla T02 w zakresie obliczeń syntetycznych i przygotowania protokołu, pod warunkiem zachowania RPI jako bezpośredniego konkurenta. **DEFER** dla decyzji o naukowej konieczności nowej skali i wszystkich kontaktów z uczestnikami: potrzebna analiza porównawcza pełnych autoryzowanych narzędzi, ocena ekspercka/poznawcza po właściwej zgodzie, decyzja właściciela, domknięcie P01–P09 oraz rozliczenie źródłowej zależności M02 wskazanej w [Issue #77](https://github.com/MatPomGit/arc-neuro/issues/77). **STOP** dla deklarowania nowości, odrębności lub trafności klinicznej na podstawie puli albo symulacji. T01 przyjęto jako projekt i macierz dowodów, a nie potwierdzenie psychometryczne. T02 nie jest zgodą na rekrutację, zamrożenie ani publikację.

## T02: obliczeniowy punkt odniesienia dla precyzji (2026-12-10)

[Skrypt](human_study/t02_precision.py), [PR #127](https://github.com/MatPomGit/arc-neuro/pull/127), rewizja skryptu `da4722a364ff4eec7062bcf385ce8b1fea6085da`. Polecenie z katalogu repozytorium: `python manuscripts/MSC-ATTACH-P03/human_study/t02_precision.py`. Dwa lokalne uruchomienia z NumPy 2.3.5 i SciPy 1.17.0 dały identyczne 20 wierszy, po 1000 replikacji na scenariusz, z ziarnem 20261210. Dla obserwowanej korelacji w modelu generującym ρ=0,80 cały przedział Fishera mieścił się pomiędzy −0,85 i 0,85 w 930/1000 replikacji przy n=500 oraz 976/1000 przy n=600. Przy ρ=0,85 odsetek wyniósł odpowiednio 2,8% i 2,7%. To scenariusze syntetyczne dla dwóch obserwowanych zmiennych normalnych; nie wybierają liczebności EFA/CFA dla pozycji porządkowych i nie stanowią dowodu trafności skali. Kolejny krok: osobne scenariusze EFA/CFA, projekt wywiadów poznawczych, ocena ekspercka i decyzja opisana w [Issue #77](https://github.com/MatPomGit/arc-neuro/issues/77). T03 pozostaje BLOCKED.

Decyzja projektowa 2026-12-13: warunkowo rozwijać własną miarę tylko przy odrębności treści od RPI-process; scenariusz 400 EFA + 400 CFA + 20 wywiadów, retest 120 z CFA; cel przyrostu R² 0,02 i granica różnicowania 0,85. [Plan pomiaru](human_study/measurement_plan.md). T02 PARTIAL; kwalifikacja ordinalna, symulacja, prawa i zgody nadal wymagane.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** psychometria. Bramka wejściowa: T04; kwalifikacja pozycji, oddzielone walidacje, rzetelność i niepewność bez przedwczesnego wyniku łącznego. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
