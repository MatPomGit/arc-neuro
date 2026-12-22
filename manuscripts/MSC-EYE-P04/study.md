# MSC-EYE-P04 — Kiedy adaptacyjny interfejs powinien podpowiadać? Ostrożna adaptacja 2D oparta na jakości spojrzenia

**Program:** `arc-neuro` · **obszar:** `cognition` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_DEFINED`.

## Projekt badania

**Przedmiot:** Kiedy adaptacyjny interfejs powinien podpowiadać? Ostrożna adaptacja 2D oparta na jakości spojrzenia.

- **Proponowany wynik główny:** Różnica odsetków zbędnych podpowiedzi wśród wszystkich zaplanowanych punktów kontrolnych (bramka minus reaktywna), równe wagi osób; wynik uzupełniający H2 dotyczy ukończenia względem statycznej.
- **Zakres i odrębność:** Analiza polityk decyzji, odrębna od klasyfikacji ROI EYE-P03; AFFECT-P06 (arc-ai) dotyczy regulacji trudności do celu skuteczności okienkowej, nie decyzji o podpowiedzi. Porównanie zakresów i źródłowy commit odnotowano w ROADMAP.md.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-EYE-P03`, `MSC-AFFECT-P06`.

## Analiza obliczeniowa 1.1.0

[Model i kod](analysis/policy_benchmark.py) oraz [wyniki](results/policy-benchmark.json) potwierdzają wynik matematyczny: same H1/H2 są spełnialne przez całkowitą abstencję. W 60 syntetycznych konfiguracjach porównano statyczną, reaktywną, dwa progi bramki (jeden wybrany niezależnie), prostą politykę czasową i referencyjną. Zależność jakości od potrzeby wpływała na pominięcia i ukończenie; kierunek kontrastu względem reaktywnej zmieniał się. Nie zmieniono protokołu empirycznego ani jego statusu. Kwalifikacja P02/P03, ocena wykonalności na jednym urządzeniu oraz kalibracja planu analizy pozostają kolejnymi krokami.

## Stanowisko badawcze

**`ST-02`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-2d-mobile`** (`APP-ARC-01M`): rola `PRIMARY`, decyzja `MVP`; status repozytorium `PLANNED_NOT_CREATED`.
- **`app-eye-mobile`** (`APP-ARC-04`): rola `SIGNAL_SOURCE`, decyzja `CROSS_PLATFORM`; status repozytorium `PLANNED_NOT_CREATED`.
- **`app-eye-desktop`** (`APP-ARC-05`): rola `COMPARATOR`, decyzja `CROSS_PLATFORM`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-2d-mobile`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-2d-mobile`, `app-eye-mobile`, `app-eye-desktop`. Brak potwierdzonej integracji.
- **`lib-eye`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-2d-mobile`, `app-eye-mobile`, `app-eye-desktop`. Brak potwierdzonej integracji.
- **`lib-study`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-2d-mobile`. Brak potwierdzonej integracji.
- **`lib-vis`**: status `RENAMED_ARCHITECTURE_ONLY`, proponowana zależność przez `app-2d-mobile`, `app-eye-mobile`, `app-eye-desktop`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Źródłowe materiały rozwija publiczny projekt [`arc-xr`](https://github.com/MatPomGit/arc-xr); oryginalny identyfikator `GAZE-EXPERIMENT`.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

E4.0 R04: wspólny stały harmonogram K punktów niezależny od polityki, także po ukończeniu/przerwaniu; znany brak wydania = 0, nieznany zapis = brak; skrajne granice 0/1 i bootstrap osób w stratach kolejności, H1 bramka−reaktywna (górna granica <0), H2 bramka−statyczna (dolna >−0,05). Pominięcie potrzebnych podpowiedzi ma oddzielny mianownik; brak wniosku o NI względem reaktywnej. Szczegóły: [plan analizy](main.tex).
