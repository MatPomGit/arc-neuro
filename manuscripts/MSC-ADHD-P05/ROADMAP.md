# Roadmap MSC-ADHD-P05

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Stan źródłowy: MANUSCRIPT / ACTIVE. Plan proponowany, nie stanowi zamrożenia protokołu ani autoryzacji akwizycji. Właściciel naukowy: Mateusz Pomianek.

- [ ] T1: E0 badania: potwierdzić dostęp do surowego EEG Muse S Athena, jednostki, utratę pakietów, synchronizację i jitter.
- [ ] T2: Zdefiniować siatkę okien, ich czas końca, progi jakości, referencję i reguły cenzorowania; uzgodnić konwencję z P01.
- [ ] T3: Zaimplementować niezależny estymator w Pythonie oraz testy na syntetycznych danych z brakami, nieregularnością i granicami.
- [ ] T4: E1 badania: po technicznym GO i wymaganych zgodach pilotaż pediatryczny, ocena wykonalności i powtarzalności.
- [ ] T5: E2 badania: po GO zamrozić metrykę inkrementalną i plan liczebności; walidacja grupowana, kontrola EMG/ruchu, raport.

Bramka końcowa: udokumentowane dowody, testy na dokładnym SHA, ocena metodologiczna i decyzja właściciela. Statusy naukowe nie zmieniają się automatycznie.

## Uzupełnienia wykonawcze

Źródła: [study.md](study.md), [main.tex](main.tex); powiązane zadania programu: niniejszy plan.

W T1–T3 testować offset, dryf, utratę pakietów i artefakty na syntetycznym replay; kwalifikację fizycznego urządzenia oddzielić od testów syntetycznych. W T5 raportować również błąd synchronizacji i analizę jakości sygnału.

Przed wykonaniem ustalić pierwsze nieukończone zadanie z dostępnych dowodów. Zachować bramki i kolejność T1–T5; nie powielać kolejki Issues. Przed zgłoszeniem artykułu przeprowadzić audyt redakcyjny, kompilację i weryfikację zgodności wniosków z dowodami. Zgłoszenie wymaga odrębnej decyzji.

## Ustalenia wstępne T01/T1 (2026-11-30/12-01)

Wstępna kwalifikacja T1: dostęp do surowego EEG i skalowanie NOT_VERIFIED, synchronizacja PLANNED, kwalifikacja aparatury oraz pomiary jitteru i dryfu NOT_RUN. Dopuszczalna jest walidacja syntetyczna w Pythonie, ale nie zastępuje potwierdzenia fizycznej synchronizacji i dostępu do sygnału Muse S Athena. Techniczne GO pozostaje niepotwierdzone.

Zachowano wyłącznie dostępne streszczenie wcześniejszego przeglądu dokumentacyjnego. Pełna macierz dowodów i pierwotne materiały nie są dostępne; aktualny audyt źródeł i testy nie zostały wykonane. Notatka nie zmienia kryteriów odbioru, statusu naukowego ani zgód.

## Kryteria szczegółowe zachowane w konsolidacji

- EEG synchronization and artifact benchmark: Specify timestamp synchronization, artifact detection and signal-quality thresholds; separate synthetic validation from hardware and participant evidence.

Stan: NOT_VERIFIED do czasu weryfikacji dowodów w odpowiednich etapach. Nie jest to dodatkowa kolejka.
