# MSC-PAIN-P06 — Model agentowy karania i współczucia w sieciach społecznych

**Program:** `arc-neuro` · **obszar:** `social` · **rodzaj:** `MANUSCRIPT` · **etap katalogowy:** `SYNTHETIC_ONLY`.

Właściciel naukowy (scientific_owner): Mateusz Pomianek.

## Projekt badania

**Przedmiot:** Model agentowy karania i współczucia w sieciach społecznych.

- **Wynik główny:** mapa warunkowych częstości odrębnych polityk: szkody niewinnych, sankcji sprawcy, pomocy i naprawy w sieciach syntetycznych.
- **Zakres i odrębność:** [protokół](protocol.yaml), [ODD](ODD.md) i prototypy sieciowe. P09 odpowiada za kontrasty intencji, szkody i naprawy w planowanych winietach; nie jest powtórzeniem wyników sieciowych.
- **Metodologia:** Model agentowy opisany w ODD, porównanie sześciu polityk, wspólne seedy, alternatywne sieci i ablacje; dotychczasowe wyniki eksploracyjne.
- **Powiązane MSC:** [P09](../MSC-PAIN-P09/study.md), [P01](../MSC-PAIN-P01/study.md).

## Współdzielone zasoby badawcze

Reguły polityk i ich reprodukcję dokumentują [kod agentów](../../docs/arc-pain/legacy/simulations/arc_pain/agent_model.py) i [siatka wyników syntetycznych](../../docs/arc-pain/legacy/simulations/results/m06_policy_grid.csv). [P09](../MSC-PAIN-P09/study.md) wykorzystuje reguły jako punkt odniesienia dla winiet, nie dane empiryczne. Pełna lista i pochodzenie: [zasoby wspólne](README.md#shared-research-resources).

## Stanowisko badawcze

Symulacja Python bez rekrutacji; historyczne ST-07 nie jest wymaganiem.

## Aplikacje

Nie wskazano konkretnej aplikacji w zatwierdzonej do audytu mapie APP–MSC. Implementacja wymaga odrębnej decyzji.

## Biblioteki

Nie ma udokumentowanej krawędzi APP→LIB dla tej pracy. Potrzebny przegląd potrzeb technicznych przed dodaniem zależności.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

## Stan realizacji (2026-12-05)

Prototyp sześciu polityk, 32 konteksty, sieć 12 agentów i 40 rund, roboczy ODD. Pełne ablacje i walidacja pozostają otwarte. Szczegółowy odbiór i następne zadanie: [ROADMAP.md](ROADMAP.md). Zamrożenie ODD, wieloseedowe ablacje i analiza wrażliwości. Zmiany dokumentacyjne nie zatwierdzają protokołu, rekrutacji ani publikacji.
