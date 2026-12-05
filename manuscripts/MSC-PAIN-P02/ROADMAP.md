# ROADMAP — MSC-PAIN-P02

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan katalogowy: SYNTHETIC_ONLY; research_state: active; bez zmiany zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Zdefiniować lęk przed szczęściem, przyszłością i unikanie kosztu; rozdzielić konstrukty i audytować odrębność od P07. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [Protokół](protocol.yaml), [model](sections/03_model.tex), [odrębność P07](../MSC-PAIN-P01/PROGRAM.md); GO naukowe otwarte. |
| T02 | Zweryfikować istniejące syntetyczne scenariusze i implementację; symulować nakładanie konstruktów, zakłócenia oraz niepewność. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | PARTIAL | [TODO](TODO.md): odzyskany ledger 2304 wierszy, 36 grup, 64 seedy; stres 1728 dopasowań, 32 seedy. Historyczne odtworzenia udokumentowane. |
| T03 | Raportować identyfikowalność modeli i ograniczenia syntetycznych wyników; nie rozpoczynać badania z udziałem ludzi bez odrębnego GO. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | PARTIAL | [Audyt identyfikowalności](../MSC-PAIN-P01/all_pain_manuscripts/docs/M02_COVARIATE_STRESS_2026-10-19.md); Wykonano skończoną siatkę sześciu temperatur, analizę nieidentyfikowalności skali, generator mieszany spoza rodziny i skorelowany błąd cech. Otwarte: uzasadnienie normalizacji, szersza identyfikowalność poza siatką, pokrycie przedziałów i niezależny odbiór aktualnego wydania. |
| T04 | Opracować jawne kryteria przyszłej walidacji i zaktualizować manuskrypt bez twierdzeń empirycznych. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | PARTIAL | [Projekt modelu](sections/05_research_design.tex), [TODO](TODO.md); zamrożenie kontraktu i końcowy raport otwarte. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI testy i kompilacja PASS; pełna reprodukcja historycznych ledgerów i finalne Results/PDF otwarte. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **Eksploracyjne wyniki syntetyczne; rozwijany model**. Cztery generatory wyboru i model zerowy, istniejące audyty identyfikowalności, ledger 2304 wierszy (64 seedy) oraz stres 1728 dopasowań (32 seedy). Dowody syntetyczne, bez walidacji u ludzi.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P02), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** Rozliczyć T01 na istniejących kontrastach i źródłach; zachować wykonane audyty T02–T03, odtworzyć wymagane artefakty aktualnego wydania i uzupełnić wyłącznie brakujące kontrole. Nie powtarzać skończonej siatki jako nowej analizy.
