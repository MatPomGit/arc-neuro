# Rejestr decyzji programu ARC Neuro

Poniższe decyzje opisują aktualną konfigurację repozytorium. Nie stanowią akceptacji metodologii badań ani zezwolenia na publikację danych.

| Data | Decyzja | Uzasadnienie | Odpowiedzialność |
| --- | --- | --- | --- |
| 2026-11-19 | Pięć linii badawczych: NDD, affect, cognition, social i psychometrics | Klasyfikacja według głównej hipotezy, bez dublowania manuskryptów | Właściciel naukowy |
| 2026-11-19 | Rejestry projektów i publikacji początkowo puste | Jedynie indywidualnie zatwierdzone metadane mogą trafić do publicznego repozytorium | Właściciel naukowy |
| 2026-11-19 | Licencja MIT dla autorskiego kodu i dokumentacji repozytorium | Jawne warunki ponownego użycia bez obejmowania praw osób trzecich i danych uczestników | Właściciel repozytorium |
| 2026-11-19 | GitHub Pages pozostaje nieaktywne | Wdrożenie wymaga osobnej zgody i przeglądu zawartości | Właściciel naukowy |
| 2026-11-19 | Liczniki i metadane stanu muszą być zgodne z rejestrami | Odrębne pliki JSON i YAML mogą się rozjechać podczas dalszych zmian | Utrzymujący repozytorium |

| 2026-11-19 | Publiczny wpis wymaga odrębnego zatwierdzenia i zgodnego SHA-256 metadanych | Flaga `public_listing` nie jest dowodem decyzji właściciela | Właściciel naukowy |

Aktualny stan wdrożenia znajduje się w `PROJECT_STATE.yaml`; dowodem wykonania testów są wyniki CI na konkretnym SHA.


## Decyzje właściciela z 2026-12-24 (D01–D07)

Właściciel naukowy: Mateusz Pomianek. Źródło: bezpośrednia dyspozycja właściciela z 2026-12-24. Identyfikatory dotyczą programu, nie lokalnych decyzji metodologicznych manuskryptów.

| ID | Status | Zakres dopuszczony | Bramka pozostająca w mocy |
| --- | --- | --- | --- |
| D01 | GO przygotowawcze (decyzja 2027-01-01) | MSC-ATTACH-P03: wykorzystanie istniejących skal; [kanoniczny plan](../manuscripts/MSC-ATTACH-P03/article.yaml) | Nowa pełna skala poza zakresem; prawa, kwalifikacja metod, protokół, niezależna etyka; bez rekrutacji |
| D02 | DEFER | MSC-ATTACH-P04: audyt legalnych danych wtórnych i wykonalności ([#76](https://github.com/MatPomGit/arc-neuro/issues/76), [#78](https://github.com/MatPomGit/arc-neuro/issues/78)) | Ponowna decyzja po audycie; bez nowego ESM i rekrutacji |
| D03 | GO przygotowawcze | ADHD: przygotowanie protokołów, planów analiz i dokumentacji etycznej ([#45](https://github.com/MatPomGit/arc-neuro/issues/45)) | Formalne zgody przed kontaktem, rekrutacją i akwizycją |
| D04 | GO przygotowawcze | Kinematyka dłoni: najpierw walidacja techniczna ([#63](https://github.com/MatPomGit/arc-neuro/issues/63)) | Potwierdzony dostęp do urządzeń; osobne zgody na pomiary uczestników |
| D05 | GO ograniczone | MSC-ZAH-P02–P04: rozwój teoretyczny i obliczeniowy ([#20](https://github.com/MatPomGit/arc-neuro/issues/20)) | HOLD dla prac empirycznych; bez automatycznej zmiany statusu naukowego |
| D06 | GO warunkowe | Przygotowanie katalogu PDF po odbiorze plików ([#110](https://github.com/MatPomGit/arc-neuro/issues/110)) | Kontrola praw, prywatności, allowlisty i odrębna autoryzacja wdrożenia Pages |
| D07 | GO | Konfiguracja obowiązkowego CI bez obligatoryjnej ręcznej recenzji PR ([#7](https://github.com/MatPomGit/arc-neuro/issues/7)) | Zachować ochronę main, pozytywne CI na exact HEAD i rewizji merge; bez bypassu; wykonanie administracyjne wymaga odpowiednich uprawnień |

Agent kontynuuje pierwsze dopuszczalne zadanie z kanonicznej roadmapy, dokumentuje dowody i omija wyłącznie zablokowany zakres. DEFER nie blokuje przygotowań. GO nie jest dowodem wykonania, zgody etycznej, zamrożenia protokołu, uzyskania danych ani publikacji. Nie zmieniać zamrożonych analiz, statusów naukowych ani niezależnych bramek. Zachować zero-spend, limity WIP i politykę AGENTS.md. Zgłoszenie publikacji i wdrożenie Pages wymagają osobnych decyzji. Rejestr jest źródłem decyzji programu; roadmapy i Issues powinny odsyłać do niego bez powielania treści.
