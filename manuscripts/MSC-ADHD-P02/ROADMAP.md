# Roadmap MSC-ADHD-P02

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Stan źródłowy: MANUSCRIPT / ACTIVE. Plan proponowany, nie stanowi zamrożenia protokołu ani autoryzacji akwizycji. Właściciel naukowy: Mateusz Pomianek.

- [x] T1: Potwierdzić zgodność z protokołem P01 i odrębność wkładu; ustalić harmonogram check-in.
- [ ] T2: Zaimplementować i testować odcięcie predyktorów przed prezentacją pytania; audyt czasu i dostępności kamery.
- [ ] T3: Zamrozić cechy, clipping, podziały grupowane, próg użyteczności i regułę GO; symulacja liczebności w Pythonie.
- [ ] T4: Po wymaganych zgodach pilotaż jakości i pokrycia; faza A bez sterowania kamerą.
- [ ] T5: Ocena sparowanej log-loss po dzieciach, kalibracji, braków i niepewności; decyzja o osobnym eksperymencie adaptacji.

Bramka końcowa: udokumentowane dowody, testy na dokładnym SHA, ocena metodologiczna i decyzja właściciela. Statusy naukowe nie zmieniają się automatycznie.

## Uzupełnienia wykonawcze

Źródła: [study.md](study.md), [main.tex](main.tex); powiązane zadania programu: niniejszy plan.

W T2–T3 uwzględnić kontrolę ruchu, brak obserwacji, testy syntetyczne, porównanie telemetrii z modelem rozszerzonym o mimikę i ochronę prywatności. W T5 zachować również wynik negatywny i analizę wrażliwości.

Zachować kolejność T1–T5. Przed zgłoszeniem: audyt redakcyjny, kompilacja, zgodność wniosków z dowodami i odrębna zgoda.

## Ustalenia wstępne T01/T1 (2026-11-30/12-01)

Ustalenia wstępne T1: check-in powinien być niezależny od predyktorów; kamera w fazie obserwacyjnej nie steruje adaptacją, a zachowanie twarzy nie jest bezpośrednią miarą emocji. Wymaga potwierdzenia zgodności z P01 oraz harmonogramu check-in. T1 nieukończone; nie potwierdzono warunków rozpoczęcia kolejnego zadania.

Historyczne streszczenie bez pełnej macierzy dowodów; aktualne dowody poniżej.

## Kryteria szczegółowe zachowane w konsolidacji

- facial behavior incremental validation: Specify privacy-preserving feature extraction, incremental validity, confounding and missingness analysis. No raw facial data publication; independent approval before participant measurement.

Stan: NOT_VERIFIED do czasu weryfikacji dowodów w odpowiednich etapach. Nie jest to dodatkowa kolejka.

## T1 E1: projekt zgodności i harmonogramu (2026-12-03)

Podstawa: [P01 study.md](../MSC-ADHD-P01/study.md), [P01 Phase 0](../MSC-ADHD-P01/contracts/docs/phase0_protocol.md), [P02 projekt](sections/03_study_design.tex), [P02 analiza](sections/04_analysis.tex), [P02 kontrakt kamery](contracts/docs/local_facial_feedback.md), study.yaml; odczyt na HEAD 80320270858bcc7ed03eca32490ca80b57d5c0b7.

| Element | P01 | P02 |
| --- | --- | --- |
| Cel | Mechanizm powrotu do kryterium zachowania po przełączeniu reguły i późniejszy efekt interwencji | Przyrost trafności predykcji deklarowanej trudności |
| Jednostka | Dziecko, kwalifikowane epizody recovery | Dziecko, sparowane okazje check-in |
| Estymand | Proponowany ograniczony czas recovery, kontrast ramion | Średnia po dzieciach różnicy log-loss bazowy minus rozszerzony |
| Kamera | Nie jest wymagana dla rdzenia | Opcjonalna, lokalna, obserwacyjna; brak wpływu na kontroler |

Proponowany harmonogram: jedna zaplanowana okazja po każdym wyznaczonym stacjonarnym bloku pomiarowym, lista bloków ustalona przed sesją niezależnie od predyktorów, kamery i wyniku. Nie przerywać otwartego epizodu challenge/recovery pytaniem; bloki pomiarowe wyznaczyć tak, aby pytanie przypadało na naturalną przerwę poza aktywnym epizodem. Jeżeli bezpieczeństwo lub niezamknięty epizod uniemożliwia realizację, zarejestrować planowaną okazję jako niezrealizowaną z przyczyną, bez przesuwania jej na moment zależny od wyniku. Nie wymuszać odpowiedzi. Jednolita treść: „Czy ten blok był łatwy, w sam raz, czy za trudny?”; kolejność odpowiedzi stała, pozycje i rozumienie do sprawdzenia w Phase 0. Nie zastępuje to informacji zwrotnej ani przerwania na żądanie dziecka. Dodatkowe spontaniczne i bezpieczeństwa check-in nie należą do głównego zbioru predykcyjnego. Liczba i długość bloków, dokładne polskie brzmienie i obciążenie do uzgodnienia z P01 przed zamrożeniem; nie narzucać niezweryfikowanej długości sesji. Zapis planowanej okazji, czasu faktycznej prezentacji, przyczyny pominięcia i odpowiedzi; oba modele korzystają wyłącznie z informacji dostępnych przed prezentacją. T2 ma sprawdzić również czas dostępności obliczonej cechy, nie tylko czas próbki.

Kontrakt kamery dopuszcza check-in wyzwalany zmianą twarzy oraz adaptację multimodalną; w fazie A P02 te opcje są wyłączone. Wspólna próba P01/P02 nie stanowi niezależnej replikacji; raportować współdzielenie uczestników i odrębne cele. P01 T02 nadal otwarte, więc zgodność jest dokumentacyjna i warunkowa, nie potwierdzeniem zamrożonej implementacji. T1 pozostaje otwarte do przeglądu zgodności szczegółowej i odbioru. Bez akwizycji, zgód, zmiany statusu lub publikacji. Testy NOT_RUN; audit-live UNAVAILABLE.

## T1 E2: audyt kontraktów (2026-12-03)

Odczyt na 6c4095da7a8b8d90593261b5ad99a7dc3d5e6348: P01 Phase 0 (obie części), P02 local_facial_feedback (obie części), safety_interaction_rules, core_statistical_analysis_plan i telemetry_specification. Zgodność warunkowa: Phase 0 przewiduje feedback dziecka, lecz nie wymaga kamery; P02 nie może uzależniać kwalifikacji rdzenia od zgody na kamerę. Wspólny SAP rozdziela pytania manuskryptów. Historyczny SAP P02 nie zastępuje aktualizowanej definicji recovery P01.

Rozstrzygnięcia do implementacji E3: (1) utrzymać plan okazji niezależny od kamery, odróżniać zaplanowany blok od faktycznej prezentacji, pominięcie od braku odpowiedzi; nie tworzyć okazji zastępczej po safety stop; (2) check-in wyłącznie poza otwartym recovery, bez zmiany kontekstu pomiarowego; zwykła adaptacja P01 i odpowiedź dziecka pozostają dozwolone po predykcji, nie zaś sygnał kamery; (3) używać monotonicznego czasu sesji w ms, osobno końca okna, najpóźniejszej próbki i dostępności obliczonej cechy; nie uznawać samego timestampu próbki za dowód dostępności; (4) uwzględnić obciążenie kamery jako potencjalne zakłócenie timing BYOD, kwalifikować urządzenie z aktywnym ekstraktorem oraz bez niego w T2, bez wykluczenia dziecka z P01 z powodu kamery; (5) rejestrować odmowę, wyłączenie, użycie tylnej kamery, brak śledzenia i referencji osobno; bez surowych klatek i identyfikacji. Wznowienie po zmianie profilu urządzenia wymaga ponownej kwalifikacji i sprawdzenia referencji.

Ryzyko selekcji: pominięcie check-in z powodu trwającego recovery może zależeć od trudności; raportować mianownik wszystkich planowanych okazji, osobno prezentowane, etykietowane i kwalifikowane do porównania. Estymand główny pozostaje warunkowy; nie imputować pominięć jako łatwych bloków. Dostępność kamery nie może różnicować informacji wspólnych obu modelom. Nie twierdzić, że obserwacyjny design eliminuje wszystkie zakłócenia.

E2: zgodność dokumentacyjna PASS warunkowo; szczegóły Phase 0 pozostają niezamrożone. Audit-live UNAVAILABLE; bez zgody na akwizycję.

## T1 E3 (2026-12-03)

Zsynchronizowano study.md, study.yaml, sekcję 03 i CHANGELOG.md; składnia JSON sprawdzona. Bez zmiany statusu naukowego.

E4 na 4025bbf105b2d6c67f43c75c632d79eb123df1b0: 6/8 PASS; korekta E3 sekcji 04 i 04a: koniec okna, próbka i dostępność cechy ściśle przed prezentacją; nieznany czas lub równość wykluczają cechę. Commity 0a775a640e07ff69c71b1d76fa7cfa9e633030b0 i 072aeb7abe4f1baca99e60032ccd207e7b03e251. Ponowna walidacja E4 wymagana; T1 otwarte.

E5 na 271a841f41012529f0d5dbf3b0611cc21c35fdc3: odbiór koncepcji T1 bez zasadniczych zastrzeżeń; CI run 47001707386 FAIL w obu rewizjach, test_p02_cutoff wymagał zachowania frazy kontraktowej (208 testów: 205 PASS, 1 FAIL, 2 SKIPPED). E3: przywrócono frazę bez osłabienia odcięcia dostępności cechy (0c57c8e2f7316daa0d3e1489d429aea1e7280cce), poprawiono polecenie enquote (ef5393b04a1f56868a412450f1d63b2b1f02bd03). Testów nie zmieniono. Ponowna walidacja E4 wymagana; T1 otwarte, bez zamrożenia i akwizycji.

T1: odbiór dokumentacyjny PASS (CI 47002018964, f3f0517d7934273cfd0a2a8cac026aef28985492), integracja PR #113 zweryfikowana. Parametry bloków do walidacji Phase 0; bez zamrożenia.

## T2 E3 (2026-12-03)

[Kod](analysis/prediction_cutoff.py), [testy](tests/test_prediction_cutoff.py), [audyt](analysis/timing_audit.md), SHA 9f36747e864280fb2012deed119bea2c4785d228. E5: PARTIAL (epoka zegara i czas predykcji); E3: poprawki kodu, 9 testów i audytu na b341ab746f2a8ca2238f6ac22703e756c3f20b44. E4/E5: 9/9 PASS, PDF PASS na 0f233e6c86fc40b7ca2685b80d4e49c821415030 (CI 47110148554); odbiór referencji PASS, sprzęt NOT_VERIFIED. Uściślono kryteria audytu sprzętowego. T2 PARTIAL; brak pomiarów i zamrożenia progów.

13.12: kontrola pary predykcji i 4 nowe testy, [dowód](analysis/timing_audit.md). E4/CI NOT_RUN; T2 PARTIAL.

Decyzja projektowa 2026-12-13: minimalny przyrost log-loss 0,02 nata/okazję jako cel praktyczny; dolny 95% CI >0, estymata >=0,02, pokrycie >=90% wśród zgadzających się na kamerę, zaprezentowanych i kwalifikowanych bazowo okazji (pełne mianowniki osobno); kontrola availability-only. Preferować ridge logistic. [Analiza](sections/04_analysis.tex). T2 nadal PARTIAL, brak kalibracji, sprzętu, N i zamrożenia.

14.12 T2: PR #139 historycznie scalony, CI 49104675296 PASS (HEAD/merge). Dodano [porównanie par przebiegów BYOD](analysis/timing_benchmark.py), siedem testów syntetycznych i [opis](analysis/timing_audit.md). E4/CI nowych zmian NOT_RUN. T2 PARTIAL; kwalifikacja urządzeń, źródłowy rejestr i progi nadal NOT_VERIFIED/UNSET.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** badanie lub walidacja metodologiczna zgodnie z zakresem zaakceptowanych dowodów. Bramka wejściowa: T1–T5 i końcowy odbiór; wartość inkrementalna sygnału twarzy względem telemetrii, rozdzielenie prób technicznych i ludzi. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T1–T5 i końcowy odbiór, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

## T2 E4 – dowód CI (2026-12-24)

[CI 51464458453](https://github.com/MatPomGit/arc-neuro/actions/runs/51464458453/job/159037768484), exact checkout `74e3a5bec97a7c505c0cdd1a78bfacf5767f1a2b`: logi potwierdzają 20/20 testów syntetycznych PASS (9 odcięcia, 4 par predykcji, 7 benchmarku), kompilacja PDF PASS. Bloby na tej rewizji: prediction_cutoff.py `30e9e3c6559d2f9d7b4598ccd3694ae1eb5fde63`, test_prediction_cutoff.py `6a5064a0058758ab790f33ee99fe5e046444fdc2`, timing_benchmark.py `2d6f730897b7118586407a34b37927fbe0ad0d5f`, test_timing_benchmark.py `7fdb7d1a221d5891062a597a47df0ca38e5cb799`. Dowód historyczny dla wskazanej rewizji, nie CI nowego HEAD. T2 PARTIAL; kwalifikacja sprzętu i proweniencja czasów NOT_VERIFIED, progi UNSET. Bez akwizycji.
