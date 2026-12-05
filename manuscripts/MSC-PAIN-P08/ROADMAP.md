# ROADMAP — MSC-PAIN-P08

Plan i stan realizacji oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: IDEA_REVIEW; bez zmiany statusu ani zgód. Zachowano kryteria i zależności; stan zadań uwzględnia zastane dowody. Nie tworzyć duplikatów prac.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan | Dowód i pozostałe wymagania |
| --- | --- | --- | --- | --- | --- |
| T01 | Utrzymać IDEA_REVIEW, wykazać odrębność od metaanalizy P04 i zdefiniować osobne miary aktualizacji faktów i norm. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | PARTIAL | [Manuskrypt](main.tex) i [karta](study.md) definiują interakcję warunek × czas × rodzaj oceny i rozdzielenie P04/P08; GO otwarte. |
| T02 | Przygotować sparowane bodźce z korektą faktów i kontrolą, niezależnie zweryfikować zrozumiałość oraz pomiar norm. | Jawna procedura, definicje i kod Python lub macierz źródeł, zależnie od rodzaju pracy | T01 GO | BLOCKED | Brak gotowego zestawu sparowanych bodźców, walidacji skal i zamrożonego protokołu. |
| T03 | Po GO i zgodach przeprowadzić pilotaż i zatwierdzony eksperyment; kontrolować efekt kolejności i reaktancję. | Raport dowodów, testów lub syntezy, wymagane zgody jeśli dotyczy | T02 | BLOCKED | Brak pilotażu, zgody i rekrutacji. |
| T04 | Oszacować rozbieżność aktualizacji z uwzględnieniem skali pomiaru, niepewności i alternatywnych wyjaśnień. | Reprodukowalny rezultat, ograniczenia i niepewność | T03 | BLOCKED | Brak danych i estymacji. |
| T05 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T04 | PARTIAL | CI kompilacja szkicu PASS; odbiór merytoryczny pozostaje po badaniu. |

## Odbiór istniejących artefaktów (2026-12-05)

Stan: **IDEA_REVIEW; szkic badawczy bez bodźców i protokołu**. Szkic definiuje główny kontrast korekta × czas × rodzaj oceny. Brak materiałów, walidacji skal i danych; odrębny od metaanalizy P04.

Źródło: [migawka po scaleniu PR #117](https://github.com/MatPomGit/arc-neuro/tree/d43f2e3aef192fab60da59d99630e2cfd22632e6/manuscripts/MSC-PAIN-P08), [CI #47525515828](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) PASS na HEAD i merge, w tym testy manuskryptów i izolowana kompilacja LaTeX. Istniejący PDF nie jest automatycznie zgodny z najnowszym źródłem. PARTIAL oznacza istniejący rezultat cząstkowy, nie spełnienie pełnego kryterium ani GO. BLOCKED oznacza brak podstaw do wykonania kolejnego etapu. Żaden status nie upoważnia do rekrutacji lub zgłoszenia.

**Następne zadanie:** Rozliczyć T01: nowość, porównywalność metryki faktów i norm oraz projekt bodźców; dopiero po GO opracować protokół.
