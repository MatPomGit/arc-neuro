# MSC-CR-P09 — Porady AI, odpowiedzialność i relacje rówieśnicze

**Program:** `arc-neuro` · **obszar:** `social` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `PROSPECTIVE`.

## Projekt badania

**Przedmiot:** Porady AI, odpowiedzialność i relacje rówieśnicze.

- **Wynik główny:** udział 10 punktów odpowiedzialności przydzielonych decydentowi (Y = punkty/10); jednostka obserwacji uczestnik × winieta.
- **Projekt:** wewnątrzosobowy 2 × 2 (etykieta AI/człowiek × rama decyzji własnej/udziału doradcy), osiem winiet, cztery osoby na zrównoważony blok. Proponowana populacja 12–17 lat.
- **Estymand:** interakcja D = (mu11-mu10)-(mu01-mu00); obustronna hipoteza D != 0, równe wagi winiet i bloków, 95% CI na poziomie bloków. Wynik wtórny: wybór reakcji naprawczej; przyjęcie rady i wyjściowe zaufanie odrębnie.
- **Zakres i odrębność:** kontekstowa replikacja/rozszerzenie badań nad atrybucją odpowiedzialności; odrębność od P08 udokumentowana w [ROADMAP.md](ROADMAP.md).
- **Metodologia:** szczegółowy [protokół T02](protocol/t02.md), bank 32 wariantów, randomizacja i [estymator](analysis/t02.py). Pilotaż zrozumiałości, ocena ekspercka, liczebność próby głównej i zgody niepotwierdzone. Protokół niezamrożony, brak wyników empirycznych.


## Analiza metodologiczna (0.3.0)

[Symulacja](analysis/precision_benchmark.py) i [wyniki](results/precision-benchmark.json) potwierdziły matematyczną zależność między rozmieszczeniem braków a kompletnością bloku. Ustalono warunkowe plany rekrutacji i wykazano nieodporność przedziału ufności na selektywną utratę. Wariant wykorzystujący częściowe bloki poprawił precyzję przy losowej utracie wierszy, nie usunął obciążenia przy selektywnej utracie. Nie jest to walidacja empiryczna ani zamrożenie planu. W pilotażu należy oszacować zarówno odsetek brakujących odpowiedzi, jak i retencję pełnych bloków, a przed zamrożeniem zdecydować, czy metoda jest wykonalna przy małej próbie.

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-study-web`** (`APP-ARC-06`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.
- **`lib-study`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
