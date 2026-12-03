# Roadmap MSC-ADHD-P02

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Stan źródłowy: MANUSCRIPT / ACTIVE. Plan proponowany, nie stanowi zamrożenia protokołu ani autoryzacji akwizycji. Właściciel naukowy: Mateusz Pomianek.

- [ ] T1: Potwierdzić zgodność z protokołem P01 i odrębność wkładu; ustalić harmonogram check-in.
- [ ] T2: Zaimplementować i testować odcięcie predyktorów przed prezentacją pytania; audyt czasu i dostępności kamery.
- [ ] T3: Zamrozić cechy, clipping, podziały grupowane, próg użyteczności i regułę GO; symulacja liczebności w Pythonie.
- [ ] T4: Po wymaganych zgodach pilotaż jakości i pokrycia; faza A bez sterowania kamerą.
- [ ] T5: Ocena sparowanej log-loss po dzieciach, kalibracji, braków i niepewności; decyzja o osobnym eksperymencie adaptacji.

Bramka końcowa: udokumentowane dowody, testy na dokładnym SHA, ocena metodologiczna i decyzja właściciela. Statusy naukowe nie zmieniają się automatycznie.

## Uzupełnienia wykonawcze

Źródła: [study.md](study.md), [main.tex](main.tex); powiązane zadania programu: niniejszy plan.

W T2–T3 uwzględnić kontrolę ruchu, brak obserwacji, testy syntetyczne, porównanie telemetrii z modelem rozszerzonym o mimikę i ochronę prywatności. W T5 zachować również wynik negatywny i analizę wrażliwości.

Przed wykonaniem ustalić pierwsze nieukończone zadanie z dostępnych dowodów. Zachować bramki i kolejność T1–T5; nie powielać kolejki Issues. Przed zgłoszeniem artykułu przeprowadzić audyt redakcyjny, kompilację i weryfikację zgodności wniosków z dowodami. Zgłoszenie wymaga odrębnej decyzji.

## Ustalenia wstępne T01/T1 (2026-11-30/12-01)

Ustalenia wstępne T1: check-in powinien być niezależny od predyktorów; kamera w fazie obserwacyjnej nie steruje adaptacją, a zachowanie twarzy nie jest bezpośrednią miarą emocji. Wymaga potwierdzenia zgodności z P01 oraz harmonogramu check-in. T1 nieukończone; nie potwierdzono warunków rozpoczęcia kolejnego zadania.

Zachowano wyłącznie dostępne streszczenie wcześniejszego przeglądu dokumentacyjnego. Pełna macierz dowodów i pierwotne materiały nie są dostępne; aktualny audyt źródeł i testy nie zostały wykonane. Notatka nie zmienia kryteriów odbioru, statusu naukowego ani zgód.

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
