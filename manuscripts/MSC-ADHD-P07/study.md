# MSC-ADHD-P07 — Indywidualny dobór strategii regulacji i skuteczność w kontekście

**Program:** `arc-neuro` · **obszar:** `ndd` · **rodzaj:** `IDEA` · **etap źródłowy:** `DEFER`.

## Projekt badania

Prospektywny projekt mikrorandomizowany (MRT), właściciel naukowy Mateusz Pomianek. H1 pozostaje hipotezą roboczą z main.tex: większy efekt podpowiedzi zmiany działania w kontekście naprawialnym. Szczegóły estymandu i analizy: [manuskrypt](main.tex); [formalny plan](study.yaml). Populacja, liczebność i kryterium powrotu wymagają kwalifikacji przed badaniem. Odrębność: [T01](ROADMAP.md).

| Pole | Definicja proponowana, niezwalidowana |
| --- | --- |
| I | Dostępność epizodu przed alokacją: kwalifikowany błąd, obie strategie możliwe, brak trwającego okna i przerwania bezpieczeństwa. |
| C=1 | Przed alokacją istnieje możliwość zgodna z regułami zadania naprawy skutku błędu. |
| C=0 | Skutek błędu nieodwracalny; dalsze działanie do wspólnego celu nadal możliwe. |
| A=1 | Podpowiedź wskazująca zmianę następnego działania, nie wymuszenie naprawy. |
| A=0 | Podpowiedź krótkiej pauzy; bez instrukcji zmiany działania. |
| p | Proponowana niezależna randomizacja Bernoulliego 0,5 w każdym dostępnym epizodzie; zapis faktycznego p. |
| t0 | Chwila alokacji, wspólny początek dla obu ramion; taki sam czas prezentacji podpowiedzi i blokady odpowiedzi. |
| Y | 1: pierwszy kwalifikowany powrót do wspólnego celu w 30 s od t0; 0: ważne kompletne okno bez powrotu; brak: pomiar niemożliwy lub niekompletny bez stwierdzonego powrotu. |

Kandydat kryterium powrotu: trzy kolejne poprawne działania zgodne z regułą docelową w identycznym zadaniu oceny. Oba ramiona mają taką samą liczbę i dostępność okazji odpowiedzi; naprawa skutku nie jest warunkiem sukcesu. Proponowany wspólny czas podpowiedzi i blokady: 5 s; pozostałe 25 s na ocenę w obu ramionach. Okazje oceny mają wspólny harmonogram po 5 s i do 30 s włącznie; błąd lub brak odpowiedzi resetuje sekwencję, luka techniczna bez uprzednio udokumentowanego sukcesu oznacza niepełną obserwację. Szczegóły harmonogramu i progi wymagają kalibracji. Podpowiedzi należy wyrównać co do czasu, obciążenia i informacji o regule; kontrast dotyczy pakietów podpowiedzi, nie izolowanego mechanizmu emocjonalnego. Nie randomizować ponownie przed końcem 30 s i zakończeniem ewentualnej przerwy bezpieczeństwa. Nie usuwać epizodów według wykonania strategii lub wielkości późniejszego zakłócenia.

Główny estymand: theta = Delta_1 - Delta_0, różnica efektów przydziału na skali prawdopodobieństwa między C=1 i C=0, w populacji dostępnych epizodów przy historii generowanej przez referencyjny MRT. H1 przewiduje theta > 0 i Delta_1 > 0; główny kontrast theta, Delta_1 wspierający. Pełną H1 wspierają oba dolne końce dwustronnych 95% CI powyżej zera (reguła koniunkcji). Efekt kontekstu nie jest efektem jego manipulacji. Horyzont i harmonogram okazji ustala się przed badaniem; cel to iloraz oczekiwanej sumy efektów i oczekiwanej liczby dostępnych epizodów w stracie. Brak wsparcia oznacza nieestymowalność.

Rejestrować pseudonim, sesję, kolejność i czas epizodu, historię przed alokacją, dostępność z powodem, C, A, p, faktyczne dostarczenie i wykonanie, wynik, status pomiaru, powód przerwania. Rozdzielić brak wyniku, brak powrotu, bezpieczeństwo oraz odstępstwo od przydziału. Szczegółowa analiza w main.tex; nie traktować predykcji, wyboru własnego ani przyjęcia podpowiedzi jako efektu randomizacji.

T03 ma ocenić syntetycznie błąd, pokrycie CI, moc reguły H1, scenariusze zerowe (także tylko jeden dodatni składnik H1), selekcję, carryover, MAR/MNAR, heterogeniczność i wartość polityk; raportować MCSE oraz odsetki nieestymowalnych replikacji; nie ustala skuteczności klinicznej ani nie uruchamia badania. Powiązanie: MSC-ADHD-P01 (pomiar recovery niezweryfikowany); wspólna próba nie stanowi replikacji.

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-regulation-mobile`** (`APP-ARC-02`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-regulation-mobile`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-regulation-mobile`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
