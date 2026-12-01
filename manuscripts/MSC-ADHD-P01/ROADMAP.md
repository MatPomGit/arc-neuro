# ROADMAP — MSC-ADHD-P01 — Gra zamkniętej pętli: wyzwanie, regulacja i powrót do celu u dzieci z ADHD

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: [#45](https://github.com/MatPomGit/arc-neuro/issues/45), niniejszy plan. Sprawdź bieżący stan i dowody przed wykonaniem; nie powielaj Issues. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P01 | Macierz dowodów i GO/NO-GO | brak | NOT_VERIFIED |
| T02 | Zdefiniować kwalifikowane epizody wyzwania, okna referencyjne i recovery; zamrozić miarę i zasady cenzorowania. | Zapisane definicje, estymand i plan analizy | T01 GO | BLOCKED |
| T03 | Zbudować deterministyczny replay gry i testy zgodności pomiaru; oddzielić kalibrację od efektu interwencji. | Reprodukowalny kod Python, konfiguracja i testy | T02 | BLOCKED |
| T04 | Opracować protokół współprojektowania i wykonalności; po zgodach przeprowadzić pilotaż z randomizacją i komparatorem. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | BLOCKED |
| T05 | Oszacować efekt według zamrożonego estymandu; oddzielić wynik pilotażu od ewentualnego badania potwierdzającego. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Ustalenia wstępne T01/T1 (2026-11-30/12-01)

Wstępnie rozpatrywano adaptacyjną grę zamkniętej pętli dla dzieci w wieku 8–12 lat, Signal Gate jako mechanizm pomiarowy i EDI Reactivity jako kandydacki wynik. Polska walidacja narzędzia, zamrożenie protokołu i wyniki empiryczne nie zostały potwierdzone. Do zamknięcia T01 konieczna weryfikacja nowości i zależności wobec P04. GO dla prac koncepcyjnych i metodologicznych, NO-GO dla rekrutacji, pomiarów i wniosków o skuteczności klinicznej.

Zachowano wyłącznie dostępne streszczenie wcześniejszego przeglądu dokumentacyjnego. Pełna macierz dowodów i pierwotne materiały nie są dostępne; aktualny audyt źródeł i testy nie zostały wykonane. Notatka nie zmienia kryteriów odbioru, statusu naukowego ani zgód.

## Kryteria szczegółowe zachowane w konsolidacji

- Core measurement and endpoint freeze: Specify eligible challenge events, matching reference windows, recovery feature candidates, invalid/missing/censored observations and external endpoint psychometrics. Freeze only after measurement calibration and rights clearance.
- Phase 0 and co-design protocol: Prepare measurement-only calibration and child-centered co-design protocol, eligibility, stopping rules and analysis. Obtain required approvals before participant contact; preserve negative results.
- Core feasibility study: Define feasibility endpoints, recruitment and retention criteria, safety and GO/AMEND/STOP rules. Conduct only after approvals and device acceptance; record actual evidence.
- randomized pilot and analysis: Specify comparator, allocation, fidelity, estimands, missingness and reproducible analysis; conduct only after feasibility and ethics gates.
- confirmatory trial protocol: Develop a separately gated confirmatory protocol, primary endpoint, sample-size justification and analysis plan informed by feasibility evidence, not synthetic efficacy claims.

Stan: NOT_VERIFIED do czasu weryfikacji dowodów w odpowiednich etapach. Nie jest to dodatkowa kolejka.
