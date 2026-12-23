# MSC-PAIN-P08 — Rozbieżność aktualizacji faktów i norm moralnych

**Program:** `arc-neuro` · **obszar:** `social` · **rodzaj:** `IDEA` · **etap katalogowy:** `IDEA_REVIEW`.

Właściciel naukowy (scientific_owner): Mateusz Pomianek.

## Projekt badania

**Przedmiot:** Rozbieżność aktualizacji faktów i norm moralnych.

- **Wynik główny:** interakcja warunku korekty, czasu i rodzaju oceny.
- **Zakres i odrębność:** jedyny prospektywny eksperyment korekty w programie; [P04](../MSC-PAIN-P04/study.md) analizuje dane zastane. [Historyczna opcja P04](../MSC-PAIN-P04/ONLINE_CORRECTION_STUDY_OPTION.md) dostarcza materiału projektowego.
- **Metodologia:** Pomiar przed i po korekcie względem neutralnej kontroli. Przed zamrożeniem uzasadnić wspólną metrykę zmian, rzetelność i efekty sufitowe; zgodnie z [manuskryptem](main.tex). Status IDEA_REVIEW, bez zatwierdzonego protokołu, zgód i wyników.
- **Powiązane MSC:** `MSC-PAIN-P04`.

## Analiza metodologiczna (1.1.0)

[Wyniki](results/measurement-benchmark.json) i [kod](analysis/measurement_benchmark.py): 1200 dokładnych konfiguracji, 4000 syntetycznych prób z bootstrapem, 3500 estymowalnych. Równa rozpiętość i standaryzacja nie gwarantują równości latentnej; 230/400 przypadków równych zmian różniło się o ≥0,10 w jednostkach SD, 92/800 miało odwrócony znak. Warunkowa redukcja liczebności przez wielopozycyjny pomiar zależy od korelacji błędów. Kandydaci do czterech par bodźców znajdują się w manuskrypcie, wymagają niezależnej kontroli. Bez zmiany H1 i statusu IDEA_REVIEW, bez danych empirycznych.

## Współdzielone zasoby badawcze

Źródłem projektu jest [historyczna opcja P04](../MSC-PAIN-P04/ONLINE_CORRECTION_STUDY_OPTION.md); [macierz literatury](../../docs/arc-pain/legacy/docs/LITERATURE_REVIEW_2026-10-08_M04_M06_MATRIX.md) stanowi kontekst doboru bodźców. Nie zastępuje walidacji skal, pilotażu ani danych P08. Pełna lista i pochodzenie: [zasoby wspólne](README.md#shared-research-resources).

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

Szkic eksperymentu korekta × czas × rodzaj oceny; bez przygotowanych bodźców, walidacji skal, danych i zamrożenia protokołu. Szczegółowy odbiór i następne zadanie: [ROADMAP.md](ROADMAP.md). Uzasadnienie porównywalności skal i przygotowanie sparowanych bodźców. Zmiany dokumentacyjne nie zatwierdzają protokołu, rekrutacji ani publikacji.

E4.0 R03: R03: przedział percentylowy 95% z 5000 bootstrapów osób w ramionach, w każdej replice ponowne oszacowanie obu wspólnych SD T0 na wszystkich randomizowanych z ważną bazą i kontrastu zmian; reguły nieestymowalności i braków w main.tex. H1 wymaga dodatniej dolnej granicy CI; brak roszczenia o różnicę latentną.
