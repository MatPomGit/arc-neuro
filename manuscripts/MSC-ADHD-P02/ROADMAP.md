# Roadmap MSC-ADHD-P02

Stan źródłowy: MANUSCRIPT / ACTIVE. Plan proponowany, nie stanowi zamrożenia protokołu ani autoryzacji akwizycji. Właściciel naukowy: Mateusz Pomianek.

- [ ] T1: Potwierdzić zgodność z protokołem P01 i odrębność wkładu; ustalić harmonogram check-in.
- [ ] T2: Zaimplementować i testować odcięcie predyktorów przed prezentacją pytania; audyt czasu i dostępności kamery.
- [ ] T3: Zamrozić cechy, clipping, podziały grupowane, próg użyteczności i regułę GO; symulacja liczebności w Pythonie.
- [ ] T4: Po wymaganych zgodach pilotaż jakości i pokrycia; faza A bez sterowania kamerą.
- [ ] T5: Ocena sparowanej log-loss po dzieciach, kalibracji, braków i niepewności; decyzja o osobnym eksperymencie adaptacji.

Bramka końcowa: udokumentowane dowody, testy na dokładnym SHA, ocena metodologiczna i decyzja właściciela. Statusy naukowe nie zmieniają się automatycznie.

## Uzupełnienia wykonawcze

Źródła: [study.md](study.md), [main.tex](main.tex); powiązane zadania programu: [#51](https://github.com/MatPomGit/arc-neuro/issues/51).

W T2–T3 uwzględnić kontrolę ruchu, brak obserwacji, testy syntetyczne, porównanie telemetrii z modelem rozszerzonym o mimikę i ochronę prywatności. W T5 zachować również wynik negatywny i analizę wrażliwości.

Przed wykonaniem ustalić pierwsze nieukończone zadanie z dostępnych dowodów. Zachować bramki i kolejność T1–T5; nie powielać kolejki Issues. Przed zgłoszeniem artykułu przeprowadzić audyt redakcyjny, kompilację i weryfikację zgodności wniosków z dowodami. Zgłoszenie wymaga odrębnej decyzji.
