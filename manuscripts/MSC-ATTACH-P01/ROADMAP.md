# ROADMAP — MSC-ATTACH-P01

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues tylko dla konkretnych usterek, blokad i wspólnych zależności. Nie przyznaje nowych zgód.

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zmienia statusu naukowego ani zgód. Powiązany [plan programu](../../ROADMAP.md#attachment-dynamics), nie stanowi dowodu ani zezwolenia. Przed realizacją uzgodnić aktualne Issues i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt teorii i źródeł, matryca twierdzeń, porównanie konkurencyjnych modeli regulacji przywiązania. Zachować zamrożoną wersję zgłoszeniową; potwierdzić stan redakcyjny. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | PARTIAL |
| T02 | Opracować propozycje falsyfikowalnych przewidywań i mapę dowodów; analiza danych wtórnych tylko przy potwierdzonych prawach. | Jawny protokół, metryka i plan analizy; kod Python, jeśli dotyczy | T01 GO | BLOCKED |
| T03 | Przygotować wersjonowany rejestr uwag i odpowiedzi recenzenckich; nie zmieniać zgłoszonej wersji bez decyzji autora. | Raport z dowodami, niepewnością i ograniczeniami | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: domknąć T01 na podstawie [macierzy dowodów 0.1.0](T01-evidence-review.md) (GO dla przygotowania teoretycznego, DEFER dla odbioru T01). Zweryfikować pełne teksty oznaczone A oraz status i rewizję zgłoszenia; zachować manuskrypt zamrożony. Statusy nie cofają potwierdzonych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Kryteria szczegółowe i bramki (status i dowody w roadmapie)

### Etap szczegółowy — [literature] [P0] MSC-ATTACH-P01: M01 source and novelty review
- [ ] Check verified submission status, full-text references, competing dynamic/control-system attachment accounts and novelty matrix.
- [ ] Audit all central claims against primary sources; record unsupported or overstrong statements without changing the submitted version.
- [ ] Prepare a versioned reviewer-response evidence matrix and clearly separate current manuscript from proposed revisions.

### Definition of Done
Source-by-claim matrix with DOI/metadata provenance, outstanding access blockers and editorial change suggestions; no edit of frozen/submitted version.

### [#76](https://github.com/MatPomGit/arc-neuro/issues/76) — [dataset] [P0] Attachment Dynamics: legally reusable longitudinal relationship datasets
- [ ] Search candidate longitudinal/ESM relationship datasets and document original constructs, timings, population, licensing and access.
- [ ] Assess whether H1 comparable-lag dyadic inference and M04 coupling are identifiable from each dataset.
- [ ] Prepare GO/DEFER/NO-GO comparison, extraction plan and authorized-data-only codebook without importing personal records.

### Definition of Done
Provenance-backed feasibility matrix with sample/interval suitability, access restrictions and explicit no-go when incompatible.


## Decyzja audytu 2026-12-13

Decyzja naukowa w granicach wersji zamrożonej: pozostawić ARC jako porównawczą, falsyfikowalną operacjonalizację istniejących teorii sprzężenia zwrotnego, nie nowy udowodniony mechanizm ani identyfikację PID u ludzi. Preferować test współczynników H1-P1 i H1-P2 z ustalonym SESOI i Holm nad selekcją modeli wyłącznie przez RMSE; M0/M1 i nieograniczony M2 pozostają konkurentami, M3 ograniczeniem do podpisanej rozbieżności, M4 wrażliwością asymetrii. Nie wymuszać M3, jeśli ograniczenia niezgodne z danymi. Zachować H2 jako moderację kanału działania, H3 jako warunkowy przyrost informacji o recovery, H4/H5 jako odrębne testy, nie wnioski kliniczne. Priorytet przyszłej rewizji: przyjąć istniejące propozycje R01–R06 z T01-evidence-review.md po odrębnej autoryzacji redakcyjnej; nie edytować zamrożonego LaTeX ani bibliografii. Nie zmieniać 50 000 replikacji porównywalnego lagu ani kryteriów; finalne N po istniejącej rekalibracji. Do planu rekrutacji zaokrąglać liczbę osób do wielokrotności 20 z zachowaniem całych par i oddzielnego bufora retencji; nie zaokrąglać w dół liczby par wymaganej przez symulację. Decyzja GO dla porównawczego wkładu teoretycznego w przygotowaniu; odbiór źródeł i status zgłoszenia nadal wymagają weryfikacji. Nie zastępuje niezależnej recenzji.


## Ścieżka publikacyjna do zgłoszenia

**Punkt wyjścia:** wcześniejszą wersję zachowano w Git. Autor 28.12.2026 zaakceptował przygotowanie nowej rewizji dla JSPR; szczegóły redakcyjne pozostają poza publicznym repozytorium. Zob. [wybór czasopisma](journal-targets.md). Nie zmieniać zamrożonych protokołów ani wcześniejszego preprintu.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować dokładną wersję zgłoszoną, identyfikator, czasopismo i status na podstawie dowodu autora/systemu; jeśli nie złożono, ustalić docelowe czasopismo. | T01, PARTIAL (wybór JSPR potwierdzony; dokładny poprzedni plik do weryfikacji) |
| PUB2 | Po decyzji autora przygotować rewizję teoretyczną; sprawdzić źródła, wymagania JSPR, limit 9000 słów, PDF i granice twierdzeń. T02–T04 nadal dotyczą przyszłych badań; brak danych ludzkich nie blokuje syntezy teoretycznej. | PUB1, PARTIAL (rewizja 0.2.3 po recenzji przedzgłoszeniowej, odbiór oczekuje) |
| PUB3 | Autor zatwierdza i składa dokładną wersję z potwierdzonymi deklaracjami i DOI preprintu; zachować faktyczne potwierdzenie i identyfikator. | PUB2, BLOCKED |
