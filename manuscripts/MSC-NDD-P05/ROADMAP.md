# ROADMAP: MSC-NDD-P05

Wersja 0.2.1, 2026-12-06. Właściciel: Mateusz Pomianek. Stan IDEA_REVIEW. [Projekt](study.md), [plan formalny](study.yaml), [manuskrypt](main.tex). Raport v1.4.0: P01 (metrologia i rzetelność), P04 (różnicowanie NDD), P10 (trafność przyrostowa). Pozostałe moduły nie rozszerzają głównego zakresu.

| ID | Zadanie | Mierzalny rezultat i kryterium odbioru | Zależność | Stan / dowód |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności | Macierz twierdzenie–źródło–populacja–wynik–ograniczenie; weryfikacja DOI i braków, porównanie NDD P01/P02; dostęp kliniczny, narzędzia, ryzyko, decyzja GO/NO-GO | brak | PARTIAL: raport v1.4.0 zintegrowany, uzupełniono sprawdzone źródła DCD i metodologii oraz wynik Zantvoort; audyt twierdzeń i GO nieukończone |
| T02 | Operacjonalizacja baterii i estymandów | Kontrakty Fitts, Go/No-Go, Flanker, pursuit; geometria, zdarzenia, licencje, słownik i rozłączne bloki cech, role narzędzi, braki strukturalne/techniczne/inne, niezależne kryterium, plan M0/M1/M1m/M2 | T01 GO | BLOCKED |
| T03 | Metrologia, prototyp i testy syntetyczne | Schemat zdarzeń, test znanej drogi i czasu, gain, efektywne interwały, luki/fokus, niezależne sprawdzenie MAD/AUC/L i RMSE, filtracja, rozdzielenie normalizacji; test braku przecieku uczestników w Pythonie | T02 | BLOCKED |
| T04 | Protokół pilotażu i etyka | Dostęp i licencje, dorośli i dzieci, zgody/assent, zasady prywatności, plan danych, kryteria tolerancji i rekrutacji, akceptacja właściciela | T03 | BLOCKED |
| T05 | Pilotaż, rzetelność i zamrożenie analizy | Dwie sesje dorosłych (20–30 orientacyjnie), ocena wykonalności u dzieci, ICC/CI, SEM/MDC, efekt sesji, odsetek ważnych prób, minimum prób dla IIV i cech warunkowych na podstawie subsamplingu, wybór cech bez danych potwierdzających, symulacja liczebności i minimalnego przyrostu, zamrożone podziały i plan niepewności, decyzja GO/NO-GO | T04 i zgody | BLOCKED |
| T06 | Badanie kliniczne i walidacja przyrostowa | Niezależne profile ADHD/ASD/DCD, grupy porównawcze i współwystępowanie, przepływ uczestników, Δ1/Δ2 z niepewnością, kalibracja, analizy wrażliwości, kontrola incorporation bias, jawny status walidacji zewnętrznej | T05 GO i zgody | BLOCKED |
| T07 | Redakcja i audyt publikacyjny | Raport wyników dodatnich/zerowych/ujemnych, zgodność twierdzeń z dowodami, odtwarzalne artefakty, audyt APA 7, kompilacja i odbiór PDF, decyzja czasopisma i właściciela | T06 | BLOCKED |

## Zasady odbioru naukowego

T01: bez GO nie rozpoczynać prototypu. T05: brak stabilności cech, niedostępność niezależnego kryterium lub niewykonalna rekrutacja skutkują NO-GO albo jawną rewizją; żadna liczebność przykładowa nie jest kalkulacją mocy. Dane pilota nie są niezależną próbą potwierdzającą. T06: brak zewnętrznej walidacji oznacza ograniczenie wniosków, nie dowód klinicznej gotowości. T07: zgłoszenie artykułu i udostępnienie materiału wymagają odrębnej decyzji.

Następne zadanie: dokończyć T01, w szczególności sprawdzić nowość i dostęp do niezależnego kryterium klinicznego. Dowody źródłowe w [study.md](study.md). Brak danych empirycznych i zatwierdzonego protokołu.

Decyzja projektowa 2026-12-13: Utrzymano 4 zadania, 20 dorosłych w dwusesyjnym pilotażu i osobny warunkowy scenariusz 20 dzieci; niezależna kwalifikacja kliniczna z drugim zaślepionym specjalistą dla niejasnych profili, bez wymuszania etykiet. Cel 0,02 nata przyrostu log-loss i dodatni dolny CI; finalne N po symulacji. T01 PARTIAL, brak zgód i kryterium klinicznego na stanowisku.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** walidacja biomarkerów cyfrowych. Bramka wejściowa: T07; odtwarzalne art. obliczeniowe i niezależna walidacja kliniczna tylko dla twierdzeń klinicznych; bez diagnozy na podstawie samego benchmarku. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T07, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
