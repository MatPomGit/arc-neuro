# ROADMAP — MSC-FAT-P01

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zweryfikować prospekt main.tex, operacjonalizację zmęczenia i czasową dynamikę uwagi oraz kontroli wykonawczej. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | PARTIAL: kwalifikacja dokumentacyjna, odbiór GO naukowego otwarty |
| T02 | Wybrać narzędzia i zaplanować model powtarzanych pomiarów, rozdzielając zmęczenie od praktyki; symulować moc. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | PARTIAL: kontrast i symulacja wykonane, walidacja aparatury/protokołu otwarta |
| T03 | Ustalić tolerancję sesji, pilotaż i zgodę etyczną; nie rozpoczynać akwizycji bez GO. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | BLOCKED |
| T04 | Oszacować trajektorie i niepewność oraz wrażliwość na kolejność, braki i kompromis szybkość–dokładność. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: niezależny odbiór T01/T02 i uzgodnienie estymandu oraz wiarygodnych profili planowania przed zatwierdzeniem pilotażu i liczebności. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: Pilotaż 20, 6 bloków SART, trend czasu jako główny cel, 5 pp jako scenariusz planowania. Szczegóły main.tex i study.yaml. Bez nowej walidacji, zamrożenia i zgód; T01 do odbioru.


## Kwalifikacja źródeł i metodologii 2026-12-23

| Źródło pierwotne | Lokalizator pełnego tekstu / metoda | Uzasadnione zastosowanie i ograniczenie |
| --- | --- | --- |
| Boksem et al. (2005), [DOI](https://doi.org/10.1016/j.cogbrainres.2005.04.011) | [PDF](https://www.boksem.nl/pdf/boksem2005cbr.pdf), §§2.1–2.3, wyniki i dyskusja | 17 osób, 3 h selekcji wzrokowej i EEG. Uzasadnia rozdzielenie zachowania i samooceny, nie efekt krótszego SART. |
| Robertson et al. (1997), [DOI](https://doi.org/10.1016/S0028-3932(97)00015-8) | [PDF](https://scienceofbehaviorchange.org/wp-content/uploads/2017/10/robertson_etal_1997-1.pdf), Experiment 1, Discussion, Fig. 2 | Rzadkie no-go; powiązanie błędów z wcześniejszym RT. Wariant online nie jest identyczną kwalifikacją. |
| Seli et al. (2013), [DOI](https://doi.org/10.3758/s13428-012-0266-1) | [PDF wydawcy](https://link.springer.com/content/pdf/10.3758%2Fs13428-012-0266-1.pdf), Method/Results | Manipulacja opóźnieniem odpowiedzi wpływa na komisje; nie przypisywać samych błędów wyłącznie uwadze. |
| Anwyl-Irvine et al. (2021), [DOI](https://doi.org/10.3758/s13428-020-01501-5) | [Pełny tekst wydawcy](https://link.springer.com/article/10.3758/s13428-020-01501-5), Methods/visual duration accuracy, response logging | Niezależny pomiar czasu w rozmaitych konfiguracjach; nie stanowi walidacji planowanego narzędzia. |

**Decyzja prospektywna:** zaproponowano prosty liniowy kontrast ryzyka jako główny estymand, GLMM jako wrażliwość. Zachowano H1–H3 i zakres populacji, bez zamrożenia lub awansu stanu. [Kod](analysis/sart_design.py), [wyniki](analysis/design_results.csv) i [testy](analysis/test_sart_design.py): 156 × 2000 replik, 6 testów, ziarno 20261223, Python 3.12.16/NumPy 2.3.5/SciPy 1.17.0. Wariant warunkowy 140 sesji (referencyjny), ochronny 220 (MCAR); przy MNAR brak rozwiązania przez wzrost N w testowanej siatce. Pilot pozostaje 20 osób, nie obejmuje danych używanych do dobierania efektu. Jest to kwalifikacja estymatora, nie dowód wykonania eksperymentu, diagnozy ani mocy GLMM. Wymagane: niezależna weryfikacja kodu i źródeł, odbiór estymandu, aparatury i walidacja procedury przed rekrutacją.

## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T05; trajektorie zmęczenia i wrażliwość na kolejność, braki i kompromis szybkość–dokładność. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
