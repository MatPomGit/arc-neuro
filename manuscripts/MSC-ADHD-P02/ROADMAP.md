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
