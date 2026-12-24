# ROADMAP — MSC-EEG-P01

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: PROPOSED; bez zmiany statusu ani zgód. Przed realizacją uzgodnić aktualne Issues, protokół i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zweryfikować nowość publikacji metod oprogramowania i istniejące dowody zgodności PSD/mocy alfa ze SciPy w 18 syntetycznych przypadkach. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | GO |
| T02 | Przypiąć wersje, parametry i tolerancje testów; rozszerzyć przypadki graniczne bez zmiany pierwotnego benchmarku. | Jawny protokół, mierzalne kryteria, reprodukowalny kod Python i testy | T01 GO | NOT_VERIFIED |
| T03 | Odtworzyć benchmark na niezależnym środowisku, raportować błędy i ograniczenia; nie deklarować kwalifikacji urządzeń, która należy do P02. | Raport dowodów, niepewności i ograniczeń; wymagane zgody | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: T02 — odbiór protokołu i przypiętych zależności. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: utrzymać walidację oprogramowania i istniejący benchmark 18 przypadków; odrębna rozszerzona kontrola granic i niezależny replay/eksport BIDS. [Manuskrypt](main.tex). T01 do odbioru; nie odtwarzano benchmarku w tej iteracji ani nie kwalifikowano sprzętu.

22.12.2026: T01 częściowa dokumentacyjna ocena: przypięty kod welch_psd, compare_resting_alpha i historyczny CSV potwierdzają zakres porównania z SciPy, bez deklaracji nowego algorytmu. Zweryfikowany alias app-eeg-neurolyze, ten sam identyfikator repozytorium i commit. Rozwinięto formalizację, granice FFT/nieregularności i trzy osobne kontrakty walidacji. Nieskończony względny wynik dla EO=0 wymaga odrębnej kwalifikacji raportowania. Nie odtworzono deterministycznego benchmarku ani nie zweryfikowano eksportu BIDS; T01 NOT_VERIFIED, T02/T03 bez zmiany.

22.12.2026: rzeczywisty replay przypiętego źródła fb9191f, Python 3.12.16/NumPy 2.3.5/SciPy 1.17.0: 18/18 identyczny CSV; 4/4 testy brzegowe (36 nowych przypadków DFT i Parsevala), 9/9 widmowe i 3/3 integracja EO/EC. Maks. błąd PSD 3.375077995e−14 µV²/Hz, pełna moc 8.881784197e−15 µV². Zawężenie do artykułu o oprogramowaniu bez grupy badawczej; P02 tylko jako demonstracja lub odrębny istotny wkład. Udokumentowane kryteria obliczeniowe wykonane; pełne T01/T02/T03 wymagają odbioru odrębnego zakresu i wydania. Nie deklarowano walidacji urządzenia.
22.12.2026: rzeczywisty pełny przepływ EEGZ → raport → BIDS: 4 × 1152 próbek, 128 Hz, 4 zgodne zdarzenia w events.tsv, maks. błąd odczytu BrainVision 7.566563482e−7 µV, niezmienione archiwum; BIDS Validator 3.1.1 schema 2.0.1: 0 błędów, 50 ostrzeżeń; źródłowe test_bids.py 4/4 i nowy test end-to-end 1/1 PASS. Metadane zalecane i ograniczenia eksportu jawne. Minimalna publikacja programowa ma dowód obliczeniowy, archiwalny i syntetycznego eksportu. Kolejny etap: redakcja publikacyjna, licencja/wydanie, wybór czasopisma; nie wymaga grupy badawczej ani fizycznego EEG dla tych twierdzeń.

22.12.2026: rzeczywisty benchmark na 2 legalnie dostępnych EDF PhysioNet, 128 par widm (32 896 binów), zgodność MNE przy identycznym wejściu i ustawieniach; maks PSD 2.7284841053187847e−12 µV²/Hz. Kontrola semantyczna na syntetycznym BIDS: 3/3 błędy wykryte względem źródła, 0/3 błędów zgłoszonych przez walidator schematu, niezmieniona kontrola PASS. Wkład dotyczy uzupełniającej kontroli, nie nowej funkcji biblioteki i nie generalizuje czułości. Następne: angielska redakcja artykułu JNM, wersja, odtwarzalność i przegląd naukowy; bez rekrutacji.

22.12.2026: angielska redakcja metod, wyników, ograniczeń i dostępności kodu/danych według docelowego czasopisma; tytuł spójny z katalogiem, 4 highlights. Kolejny krok: odbiór PDF, weryfikacja naukowa odrębności i wydania źródła, decyzja autora o zgłoszeniu.

22.12.2026: faktyczny PDF 7 stron A4, Tectonic 0.17.0/BibTeX; render 7/7 obejrzany, bez overfull i nierozwiązanych cytowań. Wstępny odbiór techniczny GO; naukowy i redakcyjny REVISE: ocena pełnego wkładu wobec Delorme i in. (2021), potwierdzenie przez autora oraz przypięcie wydania oprogramowania przed ewentualnym zgłoszeniem. Nie publikowano Pages ani nie składano artykułu.

22.12.2026 (1.5.0): odpowiedź na recenzję #185. Rozszerzony replay EDF i BIDS: 32 896 binów i 128 mocy alfa w tolerancji, ENBW 0.752351 Hz, siedem wykrytych usterek, trzy zaakceptowane kontrole. Dwa replays każdego podzbioru identyczne bajtowo. Nie jest to estymacja czułości/specyficzności ani kwalifikacja zegara lub Muse. T01/T04 naukowy odbiór i decyzja o zgłoszeniu nadal odrębne.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** metody oprogramowania. Bramka wejściowa: T04; przypięta wersja, odtworzony EDF/BIDS i semantyka, równoważność numeryczna zamiast trafności fizjologicznej; bez obowiązku rekrutacji. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować Journal of Neuroscience Methods (warunkowy kandydat z istniejącego planu; ponowna weryfikacja): zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

## Odbiór T01 — 24.12.2026

Podstawa: `a7a6e2f5827d72950f629c5c98f7ea66f1b57eaa`. Kontrola statyczna CSV: 18 unikatowych konfiguracji (3 częstotliwości × 2 długości × 3 sygnały), maks. różnica PSD 3.979039320e−13, sześć zerowych przypadków z zerowym PSD i mocą alfa. Historyczny replay 22.12 opisany powyżej; nie wykonywano nowego replay. CSV nie zawiera osobnej kolumny błędu alfa.

| Źródło | Zakres | Odrębność |
| --- | --- | --- |
| Welch (1967) | Estymacja PSD | Weryfikacja implementacji, nie nowy estymator |
| Pernet i in. (2019) | EEG-BIDS | Wierność względem archiwum źródłowego |
| Appelhoff i in. (2019) | MNE-BIDS | Kontrola eksportu względem źródła |
| Delorme i in. (2021), DOI 10.1109/NER49283.2021.9441399 | Jakość i spójność EEG-BIDS | Porównanie próbek i treści zdarzeń ze źródłem; kontrolowane usterki |

Dowody uzupełniające: [EDF](real-eeg-benchmark.json) — 32896 binów i 128 mocy alfa bez przekroczeń tolerancji; [BIDS](bids-semantics.json) — 7/7 usterek, 3/3 kontroli, 6 usterek bez błędów walidatora. Decyzja T01: GO dla przyrostowego wkładu metodologicznego, bez twierdzenia o absolutnej nowości. Ocena Delorme oparta na dostępnych opisach bibliograficznych i istniejącym manuskrypcie, bez niezależnego pełnotekstowego odbioru. Status PROPOSED, odbiór autora, wydanie źródła, T02–T04 i bramki publikacyjne pozostają odrębne.


## T02 — niezależny odbiór techniczny BIDS (24.12.2026)

Rewizja ARC `69b50418cd46c49da46e0fb1e06da40997131f9d`, źródło Neurolyze `fb9191f2710f642f91b2de60adfaba527a239496`. W odrębnym izolowanym środowisku cloud wykonano dokładne zmodyfikowane testy, Python 3.12.16, zależności z requirements-benchmark.txt (pip check PASS):

- `python -B -m unittest -v test_bids_workflow`: 1/1 PASS, 4 kanały × 1152 próbek, 4 zdarzenia, maks. błąd 7.566563482e−7 µV; validator 3.1.1: 0 błędów i 50 ostrzeżeń;
- `python -B test_bids_semantics.py`: exit 0, 7/7 wykrytych usterek i 3/3 zaakceptowanych kontroli. Wynik JSON identyczny bajtowo z zachowanym [bids-semantics.json](bids-semantics.json), SHA-256 `1698cdca214946843c4741c3c95ddca9f1759f07749c9e3f9389c771fb078adf`.

Dokładne SHA-256 źródeł (potwierdzone niezależnie na blobach z Git): test_bids_workflow.py `855d2d54542fec27712e303187ccdc2d3300f9c7628c149abd0bc369fd982712`; test_bids_semantics.py `5f0de360938a2313261784cb2cababbdf26eff41837302cd705e9bf601fe796f`; requirements-benchmark.txt `f5a8add21329362f2919b56075d4c9b56f2610eac39d168374fc3faf4e299f5b`. Nie wykonywano nowego EDF ani badań fizjologicznych.

CI [51505657817](https://github.com/MatPomGit/arc-neuro/actions/runs/51505657817): oba zadania zgłosiły `UNAVAILABLE: manuscripts/MSC-EEG-P01 (eeg_athenalyze)`; merge `66abe3faab9722a7f5c1d2ade507ed23c17e992d` zakończony sukcesem, PDF PASS (job 159174730498), HEAD anulowany podczas kompilacji, MkDocs pominięty (job 159174730877). Odrębny rzeczywisty replay nie zastępuje wymaganego CI obu rewizji. Nie rozszerzać globalnego CI o instalację historycznego locku z otwartym alertem bezpieczeństwa bez izolowanej oceny zależności; potrzeba ukierunkowanego, odtwarzalnego testu BIDS w CI pozostaje jawna. T02 NOT_VERIFIED, T03/T04 BLOCKED, PROPOSED bez zmian.
