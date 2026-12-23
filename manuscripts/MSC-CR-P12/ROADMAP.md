# ROADMAP — MSC-CR-P12

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Odczytać novelty.md i protocol.md; utrzymać IDEA_REVIEW, zweryfikować odrębność wobec P01/P06 i uzyskać GO. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Zachować proponowany estymand: różnica zmian d′ od baseline do dnia 14, uśredniona po dwóch nietrenowanych dziedzinach; zweryfikować plan randomizacji i mocy. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | BLOCKED |
| T03 | Walidować równoważność bodźców, pomiar d′ i brak przecieku między domenami; pomiary dopiero po zgodach. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | BLOCKED |
| T04 | Analizować zgodnie z protocol.md, raportować niepewność, odchylenia i brak transferu, jeśli wystąpi. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: Decyzja projektowa: 20 wywiadów poznawczych, odrębny pilotaż 80 osób. Efekt planistyczny 0,20 d′; N=640 wyłącznie scenariusz do kwalifikacji, gdyż historyczne obliczenia nie gwarantują mocy 0,80 w całym zakresie. Przed zamrożeniem wybrać najmniejsze N podzielne przez 20 zapewniające moc co najmniej 0,80 w uprzednio określonych wiarygodnych warunkach, przy skalibrowanym błędzie I rodzaju i estymatorze właściwego modelu probitowego; zachować istniejące kryteria diagnostyczne. Pilotaż nie służy do wybierania efektu na podstawie obserwowanej różnicy ramion. Bez wykonania nowej symulacji, zamrożenia protokołu ani zmiany statusu.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T05; równoważność bodźców, d′, niepewność i brak transferu, jeśli wystąpi. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

## Uzupełnienie koncepcyjne 23.12.2026

[Analiza skali](analysis_sdt_scale.py) i [testy](test_sdt_scale.py): 36 komórek ilustracyjnych, rozdzielenie kontrastu warunkowego od marginalnego, kontrprzykład H3. Benjamin, Diaz i Wee (2009), [tekst pełny, teoria i eksperyment pamięciowy](https://pmc.ncbi.nlm.nih.gov/articles/PMC2862236/), DOI 10.1037/a0014351. Nie zamyka T01 ani kwalifikacji modelu; T02–T05 pozostają BLOCKED, brak danych i decyzji GO.
