# Roadmap

| Task | Acceptance | Status |
| --- | --- | --- |
| E0.1 | Compare Man et al. (2022), DOI 10.1177/01466216221089344, with calibrated robustness proposal; verify sensor-quality concepts (DOI 10.1145/2168556.2168563 and 10.3758/s13428-012-0247-4). | Concept drafted; full comparator reproduction pending |
| E1 | Freeze generative and fitted prior, count noise family, calibration split, corruption/missingness grid, primary contrast and precision target. | Planned |
| E2 | Python implementation with normalization, gated endpoints, missingness and calibration tests. | Planned |
| E3 | Held-out paired simulation, calibration and sensitivity analysis; empirical extension requires separate design. | Planned |
| E4–E8 | Review scientific interpretation, PDF and journal fit. | Planned |

Exploratory E2/E3 subset executed: 30,240 fits, normalization/endpoints/all-missing/zero-loading/grid tests PASS; nominal ungated RMSE .4542, hard .3880, gated .3852; high corruption .5495/.4098/.3943. Inverted q and misspecified undercounts show limitations. Keep hard exclusion as practical comparator.

Next: freeze an independent confirmatory computational design and practical margin against hard exclusion; calibration transport and nonignorable missingness remain separate. GO for concept development only; no empirical validation or human study authorized.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** symulacja psychometryczna. Bramka wejściowa: E4–E8; porównanie z hard exclusion, niezależna kwalifikacja kalibracji i progów; bez interpretacji klinicznej. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | E4–E8, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
