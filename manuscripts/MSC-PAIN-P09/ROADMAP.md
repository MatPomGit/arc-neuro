# ROADMAP — MSC-PAIN-P09

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: IDEA_REVIEW; bez zmiany statusu ani zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Utrzymać IDEA_REVIEW, wykazać odrębność od P06; zdefiniować odpowiedzialność sprawcy, koszt i polityki decyzji. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [Manuskrypt](main.tex), [karta](study.md) i [program](../MSC-PAIN-P01/PROGRAM.md) określają kontrast sankcji i odrębność P06; GO otwarte. |
| T02 | Porównać modele wrażliwe i niewrażliwe na odpowiedzialność w symulacji z kontrolą konsekwencji czynu. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | BLOCKED | Brak osobnej implementacji rozróżnialności polityk P09; P06 nie jest wynikiem P09. |
| T03 | Ocenić identyfikowalność parametrów i warunkowe GO dla empirycznych winiet; udział ludzi wyłącznie po zgodach. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | BLOCKED | Brak symulacyjnego odbioru, zamrożonych winiet i zgód. |
| T04 | Raportować różnice predykcji, niepewność i granice interpretacji moralnych motywów. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | BLOCKED | Brak wyników symulacji P09 lub danych ludzkich. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI kompilacja szkicu PASS; odbiór naukowy otwarty. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **IDEA_REVIEW; szkic badania winietowego**. Szkic obejmuje intencję, szkodę i naprawę; brak osobnej symulacji P09 i gotowych winiet. Dane P06 nie są wynikami P09.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P09), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** Rozliczyć T01, zdefiniować kontrast polityk w prostym modelu syntetycznym i zdecydować o wykonalności winiet.
