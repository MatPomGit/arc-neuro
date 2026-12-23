# MSC-PAIN-P09 — Polityki decyzyjne zależne od odpowiedzialności sprawcy

**Program:** `arc-neuro` · **obszar:** `social` · **rodzaj:** `IDEA` · **etap katalogowy:** `IDEA_REVIEW`.

Właściciel naukowy (scientific_owner): Mateusz Pomianek.

## Projekt badania

**Przedmiot:** Polityki decyzyjne zależne od odpowiedzialności sprawcy.

- **Wynik główny:** różnica prawdopodobieństw wyboru sankcji dla intencji umyślnej i nieumyślnej przy tej samej szkodzie (H1).
- **Zakres i odrębność:** [P06](../MSC-PAIN-P06/study.md) bada sieci syntetyczne, P09 decyzje ludzi zależne od odpowiedzialności; [P03](../MSC-PAIN-P03/study.md) syntetyzuje religijność i delegowanie sankcji.
- **Metodologia:** Najpierw symulacyjna ocena rozróżnialności polityk; następnie warunkowy eksperyment intencja × szkoda × naprawa, po GO i zgodach. Sankcję, naprawę i współczucie mierzyć oddzielnie. Status IDEA_REVIEW, bez zatwierdzonego protokołu, zgód i wyników.
- **Powiązane MSC:** `MSC-PAIN-P06` (reguły polityk), `MSC-PAIN-P03` (kontekst teoretyczny).

## Współdzielone zasoby badawcze

[Opis ODD P06](../MSC-PAIN-P06/ODD.md) stanowi punkt odniesienia dla porównania polityk. [Karta P03](../MSC-PAIN-P03/study.md) dostarcza kontekstu ról moralnych; żaden z tych zasobów nie jest wynikiem symulacji P09 ani danymi uczestników P09. Pełna lista i pochodzenie: [zasoby wspólne](README.md#shared-research-resources).

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-study-web`** (`APP-ARC-06`): rola `OPTIONAL`, historyczna decyzja dotycząca propozycji narzędzia `RESEARCH_GO` (nie GO badania); status źródłowy repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.
- **`lib-study`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

## Stan realizacji (2026-12-05)

Szkic winiet intencja × szkoda × naprawa; brak osobnej symulacji P09 oraz gotowych materiałów. Wyniki P06 są odrębne. Szczegółowy odbiór i następne zadanie: [ROADMAP.md](ROADMAP.md). Rozróżnialność polityk w symulacji, następnie decyzja o winietach. Zmiany dokumentacyjne nie zatwierdzają protokołu, rekrutacji ani publikacji.

## Doprecyzowanie koncepcyjne (2026-12-22)

[Manuskrypt](main.tex) określa model wyboru wielomianowego z maską opcji, cztery konkurencyjne polityki, warunek nierozróżnialności, zrównoważony projekt winiet i formalną marginalną różnicę ryzyka sankcji. Kandydackie parametry symulacji i liczba rodzin winiet wymagają zamrożenia po kwalifikacji. H1/H2, stan IDEA_REVIEW, zależności T01–T05 i brak zgód/wyników pozostają bez zmian.


## 2026-12-23: kwalifikacja strukturalna T01
Wyprowadzono niezmienność warunkowych szans względem braku działania przy samej zmianie menu, równoważność dwóch parametrów naprawy (identyfikowalna tylko ich suma) oraz kontrprzykład H2: różnica 1/35 przy stałej wartości naprawy. Osiem dokładnych komórek w main.tex; nie jest to benchmark T02 ani wynik empiryczny. Modele mieszane wymagają oddzielnej kontroli heterogeniczności. H1/H2, N, IDEA_REVIEW, bramki T01–T05 i decyzja GO pozostają niezmienione.
