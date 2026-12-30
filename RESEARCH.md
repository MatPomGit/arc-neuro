# Program naukowy ARC Neuro

**Właściciel:** Mateusz Pomianek.

ARC Neuro obejmuje hipotezy o procesach poznawczych, emocjach, regulacji zachowania, relacjach społecznych, neuroróżnorodności oraz o trafności i rzetelności pomiaru psychologicznego i psychofizjologicznego.

## Granice programów

O przynależności projektu decydują główna hipoteza, zmienne zależne i rodzaj naukowego wkładu. Nowa metoda obliczeniowa może należeć do ARC AI, przestrzenne interfejsy do ARC XR, a percepcja i działanie robotów do ARC Robo. Badania interdyscyplinarne mogą wskazywać programy powiązane, ale każdy manuskrypt ma dokładnie jednego kanonicznego właściciela.

## Własność materiałów

Manuskrypt, zamrożony protokół, prerejestracja, plan analiz, dane i rejestr dowodów należą do repozytorium projektu. ARC utrzymuje tylko dozwolone metadane i odnośniki. Prywatne projekty i ich SHA nie są zapisywane w repozytorium publicznym bez odrębnego zatwierdzenia. Statusy wyników, recenzji i publikacji wymagają wiarygodnego potwierdzenia.

Syntetyczne dane i testy oprogramowania nie są dowodem empirycznej skuteczności metody u człowieka. Projekt badawczy spełnia własne wymogi etyczne, metodologiczne i prawne.

## Psychiatria obliczeniowa (kierunek przekrojowy)

Kandydackie rozszerzenia symulacyjne zapisano w `study.description` istniejących kart artykułów, bez tworzenia dodatkowego programu ARC ani zmiany właścicieli, statusów naukowych i zamrożonych protokołów. Priorytety do oceny wykonalności:

- Dynamika samoregulacji w ADHD: [MSC-ADHD-P01](manuscripts/MSC-ADHD-P01/article.yaml), P05–P10; model mechanistyczny, polityki regulacyjne i wiarygodność obserwacji.
- Dynamika przywiązania i podatność na psychopatologię: [MSC-ATTACH-P01](manuscripts/MSC-ATTACH-P01/article.yaml), P02–P06; identyfikowalność modeli, psychometria i proces obserwacji.
- Lęk i decyzje przy niepewności: [MSC-ANX-P01](manuscripts/MSC-ANX-P01/article.yaml), MSC-PAIN-P01/P02; konkurencyjne generatory wyboru i czasu reakcji.
- Regulacja emocji z udziałem AI: [MSC-AR-P16](manuscripts/MSC-AR-P16/article.yaml), [MSC-AR-P24](manuscripts/MSC-AR-P24/article.yaml); odrębne mechanizmy ulgi, uczenia i samodzielności.
- Kontekstowe modele obserwacji: [MSC-NDD-P01](manuscripts/MSC-NDD-P01/article.yaml), P02–P04; fuzja i błędy pomiaru.

Wspólna bramka przed zmianą zakresu: audyt literatury i odrębności wkładu, identyfikowalność konkurencyjnych generatorów, uzasadnione zakresy parametrów, odzyskiwanie parametrów i modeli, niezależne scenariusze testowe, analiza wrażliwości i reprodukowalny kod Python. Punkt odniesienia metodologicznego: [Wilson i Collins (2019), eLife, 10.7554/eLife.49547](https://doi.org/10.7554/eLife.49547). Wnioski kliniczne wymagają adekwatnej walidacji empirycznej. Następny krok: ocena wykonalności pierwszego modelu mechanistycznego przy zachowaniu istniejących bramek i rozdzielenia prac; odrębny manuskrypt tylko po potwierdzeniu samodzielnego wkładu.

### E1.0: kwalifikacja wykonalności (2026-12-30)

Ocena 22 kart `article.yaml` na SHA `63786d3543edb374e42b8ee30b5431bbd78e4f0f`, na podstawie pytań, statusów, opisów, dostępnych zapisów analiz i ograniczeń protokołów. Jest to kwalifikacja koncepcji, nie audyt aktualności zewnętrznych repozytoriów, pełny przegląd literatury ani niezależna reprodukcja. Decyzje poniżej określają wykonalność proponowanego rozszerzenia, nie zmieniają stanów formalnych ani kolejki roadmap.

- **DESIGN:** można przygotować projekt symulacji na danych syntetycznych; wykonanie dopiero po audycie wkładu, kwalifikacji modelu i właściwych bramkach.
- **REUSE:** najpierw wykorzystać istniejący benchmark lub protokół; nowe obliczenia tylko w ramach jego bramek i po wykazaniu odrębnej wartości.
- **DEFER:** rozszerzenie zależne od innej pracy, danych, identyfikowalności lub zatwierdzenia pomiaru.
- **HOLD:** nie zmieniać zakresu obecnej pracy; wymagana odrębna decyzja, rozwiązanie konfliktu zakresu lub statusu.

| MSC | Decyzja | Kandydat modelu / mierzalny rezultat | Warunek przed realizacją |
| --- | --- | --- | --- |
| ADHD-P01 | DESIGN | Model przestrzeni stanów: rozróżnienie wielkości zakłócenia i szybkości powrotu | T02 pozostaje PARTIAL; kwalifikacja Signal Gate, bez wpływu na zamrożenie miary |
| ADHD-P05 | DEFER | Model obserwacji EEG: błąd odzysku przy dryfie i artefaktach | Kwalifikacja synchronizacji i fizycznego modelu szumu; powiązanie z P01 |
| ADHD-P06 | DEFER | Fuzja stanów: przyrost predykcji i kalibracja na wspólnych maskach | P05 oraz rozdzielenie zakresu od NDD-P01 |
| ADHD-P07 | REUSE | Hierarchiczna polityka: wartość strategii na niezależnych osobach i kalibracja | Istniejące analizy Y nie kwalifikują kompozytu W; nie zmieniać DEFER |
| ADHD-P08 | DEFER | Model uczenia i zaniku: retencja a efekt ograniczony do gry | Model P01, odrębne zadanie/odroczenie 14 dni, walidacja transferu |
| ADHD-P09 | REUSE | Warstwa selekcji i równoczesnych pomiarów: błąd i granice zgodności | Benchmark 476 konfiguracji w karcie; nie powtarzać go jako nowego wkładu |
| ADHD-P10 | REUSE | Konkurencyjne przejścia: CIF oraz błąd przy cenzorowaniu | Benchmark 12 000 prób w karcie; zachować definicje i granice |
| ATTACH-P01 | HOLD | Teoretyczny model podatności: stabilność i falsyfikowalne przewidywania | Zgłoszenie 28 XII; nie zmieniać wersji zgłoszeniowej i protokołu H1 |
| ATTACH-P02 | REUSE | Identyfikowalność modeli: recovery rodzin i parametrów, strata predykcji | Najpierw niezależna kalibracja pokrycia i precyzji; nie używać starych seedów potwierdzająco |
| ATTACH-P03 | DEFER | Warstwa pomiarowa skali: odrębność parametrów i niezmienniczość | Ustalenie konstruktu i praw; empiryczna walidacja pozostaje konieczna |
| ATTACH-P04 | REUSE | Selekcja odpowiedzi: obciążenie różnicy Brier względem pełnego odniesienia | Zachować odrębność predykcji od identyfikacji mechanizmu |
| ATTACH-P05 | DEFER | Ciągły czas: odzysk tempa przejść przy informacyjnych interwałach | Brak ustalonego formalnego pytania; najpierw estymand i rozdzielenie od P04 |
| ATTACH-P06 | REUSE | Model porządkowy: predykcja odpowiedzi wspólnych i marginalnych | Wykorzystać istniejący projekt benchmarku; nie utożsamiać czynników z diagnozą |
| ANX-P01 | DESIGN | DDM i konkurencyjne generatory wyboru: odzysk progu, dryfu oraz preferencji niepewności | Pełny audyt literatury i identyfikowalność odrębnych zadań; bez zmiany przekrojowego estymandu GAD-7 |
| AR-P16 | DESIGN | Dwustanowa dynamika komfortu i umiejętności: odróżnienie ulgi od transferu | Uzasadnić rozdzielenie stanów; nie zmieniać H1/H2 ani polityk bezpieczeństwa |
| AR-P24 | DEFER | Model wyboru wsparcia: uczenie, zastępowanie i selekcja | Najpierw projekt P16 i odrębność od jego eksperymentalnego kontrastu; dzienniczek nie identyfikuje przyczyn |
| NDD-P01 | DEFER | Model ukrytego stanu z kontekstem: przyrost log-loss i kalibracja | Odrębność od ADHD-P06, wspólne maski i niezależne etykiety |
| NDD-P02 | DEFER | Model przejść zależnych od kontekstu: efekt wewnątrzosobniczy | Operacjonalizacja sytuacji, obserwowalność i prawa do materiału |
| NDD-P03 | HOLD | Hierarchiczny model rozbieżności: stan a błąd obserwatora | IDEA_HOLD; potrzebna identyfikowalność projektu krzyżowego i decyzja o zakresie |
| NDD-P04 | HOLD | Triangulacja raportów: przyrost trafności poza najlepszym źródłem | IDEA_HOLD; odrębne kryterium oraz warunki P03 |
| PAIN-P01 | HOLD | Teoria konkurencyjnych motywów: przewidywania o kosztach innych osób | Nie zastępować pracy teoretycznej symulacją P02/P06; odrębny projekt tylko po audycie |
| PAIN-P02 | REUSE | Cztery generatory wyboru: macierz pomyłek i strata na odłożonych kontekstach | Reużyć normalizację skali, model poza rodziną i niezależną kwalifikację przedziałów |

Priorytet nowego projektu: **MSC-ADHD-P01** (DESIGN). Najkrótsza ścieżka do rozwinięcia już istniejących prac obliczeniowych: ATTACH-P02 i PAIN-P02, pod warunkiem ukończenia ich aktualnych bramek, nie przez nowy wspólny manuskrypt. Kolejne koncepcje niezależne: ANX-P01, następnie AR-P16. AR-P24 pozostaje odrębny i zależny od rozróżnienia mechanizmów. Pozostałe rozszerzenia nie tworzą nowych zadań poza kanonicznymi roadmap.

#### P01: projekt minimalny do E1.1

Pytanie: czy z sekwencji poprawności i opcjonalnych poprawnych czasów GO po jawnej perturbacji można rozróżnić większą początkową dysregulację od wolniejszej regeneracji, gdy oba mechanizmy generują podobny czas do progu? Porównać konkurent zerowy (brak dynamiki po zmianie reguły), jednowymiarowy proces z ustaloną amplitudą lub szybkością oraz model z oboma parametrami. Rozważyć drugi stan tylko po wykazaniu, że model prosty nie rozstrzyga pytania. Nie interpretować stanów jako swoistych dla ADHD.

- Wejście: wyłącznie jawna zmiana A↔B po kalibracji, odrębna referencja docelowej reguły, warunkowe znaczniki czasu, perturbacja na początku okna; [kontrakt kwalifikacji](manuscripts/MSC-ADHD-P01/contracts/docs/challenge_event_operationalization.md).
- Obserwacja: generować poprawność GO/NO-GO oraz opcjonalne czasy poprawnych GO jako oddzielne kanały. Zachować cztery kandydackie modele B, B+S, B+V, B+S+V i istniejące progi oraz bramki pomiarowe; nie wybierać ich przy użyciu syntetycznej prawdy klinicznej ([rekord zamrożenia](manuscripts/MSC-ADHD-P01/contracts/docs/phase0_recovery_feature_freeze_template.md)).
- Odbiór projektu E1.1: jawne równania i skala stanu, parametry i jednostki, ograniczenia i warunki identyfikowalności (amplituda, tempo, link obserwacji), plan ADEMP, model zerowy i rywal, scenariusze z identycznym T_rec, niezależne zbiory syntetyczne, reguły niepowodzeń i MCSE. Wykluczyć dowolne kliniczne wartości parametrów bez źródeł; kwalifikacja zakresów i liczby replik poprzedza obliczenia.
- Kryterium falsyfikacji: brak odzysku amplitudy/tempa przy dopuszczonym pomiarze uzasadnia uproszczenie modelu lub ograniczenie wniosków, nawet gdy predykcja jest trafna.
- Granica: istniejący T02 jest częściowy, a T03 zablokowany. E1.1 to specyfikacja prospektywna w opisie pracy, bez uruchamiania predykcji na uczestnikach, tworzenia nowej miary, zamrażania ani przechodzenia do zablokowanego T03.

Podstawa metodyczna (screening 30 XII, nie systematyczna synteza): [Huys, Maia i Frank, 2016](https://doi.org/10.1038/nn.4238), abstrakt: modele teorii i danych; [Wilson i Collins, 2019](https://doi.org/10.7554/eLife.49547), sekcje odzyskiwania modelu i parametrów, dostępne fragmenty; [Morris, White i Crowther, 2019](https://doi.org/10.1002/sim.8086), sekcje 3–5: ADEMP i niepewność Monte Carlo. Precedens ADHD: [Karalunas i Huang-Pollock, 2013](https://doi.org/10.1007/s10802-013-9715-2), abstrakt i rekord PubMed: wykorzystanie DDM do rozdzielenia parametrów czasu reakcji; [Kofler i in., 2013](https://doi.org/10.1016/j.cpr.2013.06.001), abstrakt: zmienność czasu reakcji nie jest specyficzna dla ADHD. Nie wyprowadzano z tych źródeł zakresów parametrów nowego generatora. Pełny audyt podobnych modeli depresji, ADHD, lęku i dynamiki regulacji jest dalszą bramką.

Kontrola techniczna: CI poprzedniego HEAD `63786d3543edb374e42b8ee30b5431bbd78e4f0f` ([run 52631847400](https://github.com/MatPomGit/arc-neuro/actions/runs/52631847400)) zakończyło się FAIL na head i merge z powodu braku `CODE_OF_CONDUCT.md` w kontrakcie scaffold; plik nie występuje również na base `4bd1a2c7f655e4c802fe8ac64c7a66b4abe08f2a` (odczyt 404). Blokada zastana, nie zmieniać walidatorów ani zasad na potrzeby projektu naukowego.

## Program MSC-PAIN

[Program P01–P10](docs/arc-pain/PROGRAM.md) opisuje aktualny zakres i rozdzielenie dziesięciu lokalnych manuskryptów. Stan realizacji i dowody są w indywidualnych plikach article.yaml (roadmap, evidence), a status publikacji w publication.record. Nie jest to wpis do zatwierdzonego publicznego portfolio ani zgoda na rekrutację lub publikację.
