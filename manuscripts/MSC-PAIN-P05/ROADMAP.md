# ROADMAP — MSC-PAIN-P05

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: PLAN; bez zmiany statusu ani zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Zdefiniować zakres neuronaukowych twierdzeń o krzywdzie oraz warunki uzasadnionego wnioskowania odwrotnego. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [Protokół](protocol.yaml), [model](sections/03_model.tex) definiują zakres; GO i odrębność wobec P10 otwarte. |
| T02 | Zbudować macierz twierdzenie–dowód–alternatywna interpretacja; uwzględnić swoistość, prawdopodobieństwa bazowe i ograniczenia metod. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | PARTIAL | [evidence_matrix.csv](evidence_matrix.csv) ma tylko nagłówek: przygotowano strukturę, ale ekstrakcja źródeł do macierzy pozostaje niewykonana; PARTIAL dotyczy przygotowania schematu. |
| T03 | Porównać konkurencyjne mechanizmy na podstawie źródeł; rozdzielić aktywację korelacyjną od dowodów przyczynowych. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | PARTIAL | [Szkic](main.tex) zawiera szkic argumentacji, nie odebraną analizę kontrastów; T03 wymaga wypełnionej i zweryfikowanej macierzy T02. |
| T04 | Opracować krytyczną syntezę i reguły ograniczania wniosków; rozdzielić wkład od audytu P10. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | PARTIAL | [Dyskusja](sections/06_discussion.tex) i [program](../MSC-PAIN-P01/PROGRAM.md) rozdzielają zakres P05/P10 i stanowią szkic reguł interpretacji; końcowa synteza zależy od T02–T03. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI kompilacja PASS; kontrola źródeł, nowość i PDF otwarte. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **Szkic krytycznej syntezy; macierz źródeł do wypełnienia**. Krytyczny szkic neuronaukowy i protokół istnieją; macierz dowodowa ma tylko nagłówek. Brak własnych EEG/fMRI i zakończonej syntezy.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P05), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** Rozliczyć T01 i wypełnić rzeczywistą macierz kontrast × konstrukt na podstawie zweryfikowanych publikacji; niezależność wobec P10.
