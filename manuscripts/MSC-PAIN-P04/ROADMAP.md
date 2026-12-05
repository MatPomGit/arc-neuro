# ROADMAP — MSC-PAIN-P04

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: CONDITIONAL; bez zmiany statusu ani zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Przeprowadzić scoping i ocenić odrębność od P08; zdefiniować aktualizację faktów i norm oraz porównywalny kontrast. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [Bramka wykonalności](feasibility_gate.md) definiuje kontrast; brak wykonanego scoping i GO. |
| T02 | Przygotować protokół wyszukiwania, niezależnej kwalifikacji, kodowania efektów, ryzyka błędu i zależności efektów. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | PARTIAL | [Protokół](protocol.yaml), [schemat ekstrakcji](extraction_schema.csv) z samym nagłówkiem; brak zweryfikowanych par efektów. |
| T03 | Przeprowadzić metaanalizę tylko po potwierdzeniu wystarczającej porównywalności; w przeciwnym razie synteza narracyjna lub NO-GO. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | BLOCKED | Brak kwalifikowanych, porównywalnych efektów i decyzji GO. |
| T04 | Raportować heterogeniczność, przedziały niepewności, wrażliwość i ograniczenia dostępnych badań. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | BLOCKED | Brak estymacji, heterogeniczności i analizy wrażliwości; przy NO-GO synteza jakościowa. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI kompilacja szkicu PASS; brak analizy i końcowego odbioru. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **Protokół metaanalizy warunkowej; bez zbioru efektów**. Protokół i bramka wykonalności dostępne, schemat ekstrakcji nie zawiera danych. Metaanaliza pozostaje warunkowa, brak efektów zbiorczych.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P04), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** Wykonać bramkę wykonalności, znaleźć kwalifikowane pary efektów i zdecydować GO lub synteza jakościowa/STOP; nie dublować P08.
