# Roadmap MSC-ADHD-P05

Stan źródłowy: MANUSCRIPT / ACTIVE. Plan proponowany, nie stanowi zamrożenia protokołu ani autoryzacji akwizycji. Właściciel naukowy: Mateusz Pomianek.

- [ ] T1: E0 badania: potwierdzić dostęp do surowego EEG Muse S Athena, jednostki, utratę pakietów, synchronizację i jitter.
- [ ] T2: Zdefiniować siatkę okien, ich czas końca, progi jakości, referencję i reguły cenzorowania; uzgodnić konwencję z P01.
- [ ] T3: Zaimplementować niezależny estymator w Pythonie oraz testy na syntetycznych danych z brakami, nieregularnością i granicami.
- [ ] T4: E1 badania: po technicznym GO i wymaganych zgodach pilotaż pediatryczny, ocena wykonalności i powtarzalności.
- [ ] T5: E2 badania: po GO zamrozić metrykę inkrementalną i plan liczebności; walidacja grupowana, kontrola EMG/ruchu, raport.

Bramka końcowa: udokumentowane dowody, testy na dokładnym SHA, ocena metodologiczna i decyzja właściciela. Statusy naukowe nie zmieniają się automatycznie.

## Uzupełnienia wykonawcze

Źródła: [study.md](study.md), [main.tex](main.tex); powiązane zadania programu: [#53](https://github.com/MatPomGit/arc-neuro/issues/53).

W T1–T3 testować offset, dryf, utratę pakietów i artefakty na syntetycznym replay; kwalifikację fizycznego urządzenia oddzielić od testów syntetycznych. W T5 raportować również błąd synchronizacji i analizę jakości sygnału.

Przed wykonaniem ustalić pierwsze nieukończone zadanie z dostępnych dowodów. Zachować bramki i kolejność T1–T5; nie powielać kolejki Issues. Przed zgłoszeniem artykułu przeprowadzić audyt redakcyjny, kompilację i weryfikację zgodności wniosków z dowodami. Zgłoszenie wymaga odrębnej decyzji.
