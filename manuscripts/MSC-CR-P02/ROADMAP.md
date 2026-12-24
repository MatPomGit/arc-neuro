# ROADMAP — MSC-CR-P02 — Podłużny transfer samodzielnego osądu u dorosłych po korzystaniu z AI

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Przed realizacją odczytaj aktualny protokół, istniejące Issues i dowody; nie duplikuj prac. Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-CR-P02 | Macierz dowodów i GO/NO-GO | brak | PASS (GO projektowe) |
| T02 | Zdefiniować transfer samodzielnego osądu do zadań bez AI i horyzont odroczony. | Jawne definicje, estymand i protokół | T01 GO | READY |
| T03 | Opracować równoważne zestawy zadań, komparator ekspozycji i symulację efektów praktyki. | Reprodukowalna procedura lub kod Python i testy | T02 | BLOCKED |
| T04 | Przygotować podłużny protokół z pomiarem wyjściowym, retencją i zgodami. | Raport wykonalności, wymagane zgody i manifest dowodów | T03 | BLOCKED |
| T05 | Oszacować różnicę zmian i wpływ rezygnacji; rozdzielić wydajność z AI od transferu. | Wyniki z niepewnością i ograniczeniami | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T02, zdefiniować transfer i estymand; bez rozpoczęcia badania. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01. Macierz dowodów i decyzja (2026-12-03)

Stan źródłowy: main `0f233e6c86fc40b7ca2685b80d4e49c821415030`, gałąź robocza przed zmianą `86e14e2767ad7d439b73ad76453be389ee0d614b`. Odczytano study.md, study.yaml, main.tex, references.bib, AGENTS.md i karty P01, P03, P10. W wyszukaniu Issues dla MSC-CR-P02 nie zwrócono zgłoszeń. Nie jest to dowód braku innych zależności.

| Dowód | Znaczenie dla P02 | Ograniczenie |
| --- | --- | --- |
| [Barnett i Ceci (2002)](https://doi.org/10.1037/0033-2909.128.4.612), PMID 12081085 | Transfer trzeba określić względem treści, kontekstu i czasu; zadania testowe muszą różnić się od treningowych. | Ramy teoretyczne, nie dowód efektu AI. |
| [Bastani i in. (2025)](https://doi.org/10.1073/pnas.2422633122), PMID 40560616 | Randomizowane badanie matematyki szkolnej rozróżnia wykonanie wspomagane i egzamin bez AI; uzasadnia osobny pomiar bez narzędzia. | Uczniowie i matematyka; nie wolno ekstrapolować efektu na samodzielny osąd dorosłych. |
| [Buçinca i in. (2021)](https://doi.org/10.1145/3449287) | Praca nad ograniczaniem nadmiernego polegania na AI podczas decyzji uzasadnia kontrolę trybu ekspozycji. | Trafność decyzji podczas współpracy z AI nie jest miarą odroczonego transferu. |
| [Contractor i Reyes (2026), IZA DP 18792](https://docs.iza.org/dp18792.pdf) | Pełny tekst zweryfikowany 24.12: sek. 2–3, tabela 4 (s. 38). RCT uczenia studentów, testy bez AI z przydziałem: +6,7 p.p. (SE 3,2; N=211), po tygodniu +5,1 p.p. (SE 2,3; N=204). P02 mierzy osąd na nowych zadaniach, nie wiedzę o tym samym temacie. | Wstępny working paper; strategie używania AI obserwowane po przydziale. Nie traktować wielkości efektu jako oszacowania P02 ani nie twierdzić, że odroczony pomiar bez AI jest nowy. |
| study.md i study.yaml P02 | Dorośli, naturalne prompty, nowe zadania bez AI w dwóch terminach; brak danych i zamrożonego protokołu. | Brak potwierdzonej gotowości rekrutacyjnej, aparaturowej i liczebności. |
| study.md P01, P03, P10 | P01: kontrast dowód–retoryka; P03: dyfuzja norm językowych; P10: potencjalna moderacja przez etap edukacji. P02: efekt ekspozycji na późniejszy samodzielny osąd dorosłych. | P10 nie może być uznany za odrębną publikację wyłącznie na podstawie zmiany wieku; odrębna hipoteza moderacji i moc wymagane. P02 nie rozstrzyga tych hipotez. |

Decyzja: **GO dla dalszego projektowania T02–T03; NO-GO dla rekrutacji, akwizycji i publikacji bez osobnych bramek.** Uzasadnienie: pytanie o transfer w nowych zadaniach bez AI jest operacyjnie rozróżnialne od wydajności z AI i od kontrastu P01; wykonalny jest projekt z losowym przydziałem dorosłych do ekspozycji z AI lub bez AI i powtarzanymi pomiarami bez AI. Nie wymaga to specjalistycznego EEG ani budowy aplikacji; opcjonalne oprogramowanie nie jest warunkiem projektowania. Należy zapewnić porównywalną treść i czas uczenia, niezależne zestawy zadań, zaślepione punktowanie, pomiar wyjściowy, kontrolę praktyki i braków danych. Potwierdzenie praw do bodźców, ochrony danych, zgód, dostępności narzędzi oraz próby należy do T03–T04. Źródła niepubliczne, pełna proweniencja i audit-live: UNAVAILABLE; nie przypisano im żadnego wyniku. Nie stwierdza się absolutnej nowości ani gotowości empirycznej. Przegląd ukierunkowany, nie systematyczny.

Kryterium T01: macierz i decyzja GO/NO-GO spełnione w zakresie dostępnych źródeł i projektowania; status naukowy PROSPECTIVE bez zmian. T02 odblokowane do opracowania protokołu, nie do rozpoczęcia badania.

Decyzja projektowa T02 (2026-12-13): estymand i model doprecyzowano w main.tex oraz study.yaml. Wymagane niezależna kwalifikacja, plan/symulacja i odbiór przed zamrożeniem; bez danych, zgód i nowego wyniku.

2026-12-22: rozwinięto konstrukty, H1 dwustronną, model ANCOVA, kandydackie formy, kontrolę MAR/MNAR i plan symulacji. T02 READY do odbioru po pełnej kwalifikacji; T03 wymaga rzeczywistych materiałów i testów. Bez wyników i zmian zgód.


2026-12-24: T02 — częściowa realizacja potwierdzona w PR #214, commit `0007bfc9fedf2f95a0e6c9b2270c3f407ea34588`. W main.tex, study.md i study.yaml zapisano regułę kompletności 24 pozycji (brak techniczny oznacza brak wyniku sesji), wtórny kontrast czasu i przydziału z wariancją klastrowaną według uczestnika oraz rozróżnienie marginalnego estymandu od estymatora ANCOVA. Potwierdzono zdalny odczyt trzech plików i parsowanie study.yaml jako JSON. Reguła kompletności jest kandydacka i wymaga oceny w T03. Niezależna kwalifikacja, kompilacja i końcowy odbiór pozostają niepotwierdzone. T02 READY, T03 BLOCKED, PROSPECTIVE; bez zamrożenia i badań.

2026-12-24: ponowna kwalifikacja statyczna T02 na HEAD `192655ec8f037ab7df384169791ee8ffdf60ad61` (PR #214): ujednolicono marginalny estymand i ANCOVA oraz rozróżniono jawną rezygnację (0), odpowiedź ocenianą według klucza i brak niezarejestrowanej odpowiedzi (brak wyniku sesji). Zdalny odczyt main.tex, study.md i study.yaml potwierdzony; JSON poprawny. Kontrola własna, nie niezależny odbiór. Kompilacja niepotwierdzona; CI wymaga sprawdzenia dla końcowego HEAD. T02 READY, T03 BLOCKED, PROSPECTIVE; protokół niezamrożony.

2026-12-24: odbiór techniczny historycznego HEAD `f4004349190239ce54567af82283b08161452033`, [CI 51493285188](https://github.com/MatPomGit/arc-neuro/actions/runs/51493285188): HEAD i merge `230c6f56b0ee2e6fbc0a9dfcb2f53923ed227de9` SUCCESS, logi obu jobów potwierdziły PASS PDF P02. Uzupełniono pełnotekstowy przegląd Contractor i Reyes (2026) oraz odrębność estymandu. T02 READY, T03 BLOCKED; nowy HEAD wymaga CI; bez zamrożenia i badań.

## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T06; różnica zmian i rezygnacja; oddzielić wydajność z AI od transferu. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

2026-12-24: exact CI 51499478646 PASS. Rachunek niezależnych braków 24 pozycji: q=0,5/1/2% daje 11,33/21,43/38,42% braków wyniku sesji. Python potwierdził wartości. Osobno modelować odpływ wizyt i ubytki pozycji; brak oszacowania rzeczywistej utraty lub mocy. T02 READY, T03 BLOCKED.

### T02: kandydacka punktacja i kontrbalansowanie (2026-12-24)

[Implementacja](analysis/session_qa.py), [testy](analysis/test_session_qa.py). Punktacja wymaga 24 pozycji z niezależnym kluczem: odróżnia nieobecną wizytę, brak techniczny, jawną rezygnację (0) i odpowiedź „nierozstrzygalne” (według klucza); nieznane ID/opcje odrzucane. Kontrola identyfikatorów wymaga 3 rozłącznych form po 24 pozycje, nie dowodzi ich równoważności treściowej. Kandydacki plan offline przed T0 rotuje dwie trójki sekwencji łacińskich; po zakończeniu T0 (nie wymaga wyniku kompletnego) losuje pary w uprzednio ustalonych warstwach i sekwencjach, wyrównując pozostałe nieparzyste komórki globalnie. Bez użycia T1/T2; algorytm nie jest usługą ukrytej alokacji podczas rekrutacji.

Python: 10/10 testów PASS; 480 syntetycznych planów (12 ziaren × N=1–40), 48 przydziałów (12 × N=20/40/60/100), różnice liczebności form w terminach i sekwencji ≤1, ramiona 1:1, nierównowaga komórki warstwa × sekwencja ≤1. Przykład N=20 (ziarna 20261224/20261225): T0 7/6/7, T1 7/7/6, T2 6/7/7 (A/B/C); po 10 na ramię. Odróżnienie kompletności wizyt od pozycji sprawdzone syntetycznie. Kod nie zatwierdza materiału badawczego, warstw, tajności przydziału, mocy ani liczebności. T02 READY; T03 BLOCKED do odbioru protokołu, rzeczywistych materiałów i niezależnej kwalifikacji. Następnie symulacja praktyki, nierównoważności form oraz MAR/MNAR, bez zamrożenia i badań.

## Decyzja metodologiczna i ścieżka niskokosztowa (2026-12-24)

**Wybór: dwuramienne badanie online dorosłych, dwie krótkie wizyty.** T0+uczenie+T1 w jednej sesji, T2 po 7 dniach, bez EEG, bez dodatkowego sprzętu; zamrozić jeden lokalny model o potwierdzonej licencji/wersji, nie zastępować dialogu statyczną poradą (inny efekt). Alternatywa: analiza wtórna tylko przy dostępności legalnych danych o nowych zadaniach; samo wykonanie wspomagane nie mierzy transferu. Wspólny materiał i czas, trzy równoważne rotowane formy 24 pozycji, jedna miara główna ANCOVA HC3 z T0, MAR/delta-MNAR. Najpierw autosave i wznowienie sesji; 1% braku pojedynczej pozycji implikuje 21,43% braku wyniku przy niezależności. Pilotaż 20 uczestników sprawdza logistykę i formy, nie skuteczność; N główne wielokrotność 20 po symulacji dla uzasadnionego najmniejszego efektu oraz odpływu. Brak wymuszonej dużej próby; jeśli informatywnie niewykonalne, artykuł wykonalności lub odroczenie, bez twierdzeń o transferze. [Lakens](https://doi.org/10.1525/collabra.33267), [Eldridge i wsp.](https://www.bmj.com/content/355/bmj.i5239).

Rewizja 0.2.0: main.tex, study.md, study.yaml. T02 READY, T03 BLOCKED; statusy i zgody bez zmian. Koszt publikacji: PUB1.

**Recenzja 24.12 — #230:** T02: sekwencyjna ukryta kolejka 4/6 w sześciu warstwach sekwencji, wydanie po indywidualnym T0, także niekompletnym; niepełne bloki bez korekt. Offline QA zachowane. Dwa moderowane spotkania (15/20/15 min, 15 min T2), oczekiwanie LLM w budżecie, niezależne klucze i samoopis odstępstw; bez nadzoru. 50 imputacji FCS-PMM/20 cykli, 5 dawców/ramię, ANCOVA HC3 + Rubin/Barnard–Rubin, delta-MNAR. Kandydacki SESOI 0,10; 0,05 wrażliwość; połowa szerokości PU mediana ≤0,05, progi Wilsona zob. main.tex. T02 READY/T03 BLOCKED, brak danych i zgód. W T03 kwalifikować dokładny algorytm sekwencyjny i imputację, nie ekstrapolować testów kohortowych offline.
