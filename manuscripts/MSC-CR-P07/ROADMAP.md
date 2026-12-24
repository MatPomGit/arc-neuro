# ROADMAP — MSC-CR-P07

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zamrozić kontrast tonu pewności przy identycznych faktach i dowodach; odróżnić pierwszy kontakt od P01/P04. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | GO (projektowanie) |
| T02 | Przygotować sparowane odpowiedzi i niezależnie zweryfikować manipulację tonu oraz równoważność treści. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | PARTIAL |
| T03 | Po zgodach przeprowadzić randomizowane zadania akceptacji rekomendacji z kontrolą pierwszej ekspozycji. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | BLOCKED |
| T04 | Oszacować różnicę odsetka akceptacji i kalibrację pewności z uwzględnieniem uczestników i bodźców. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: T02. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01: zamrożenie kontrastu (2026-12-10)

Właściciel naukowy: Mateusz Pomianek. Podstawa: main 6e7940885453bd5727d2e142c86ff9962ae28df6, study.md i main.tex P07, study.md P01 i P04.

| Dowód | Rozstrzygnięcie |
| --- | --- |
| P01 study.md | Jakość dowodu i perswazyjność; trafność osądu. |
| P04 study.md | Ramowanie i kompletność kontekstu; rozpoznanie nieuprawnionej przesłanki. |
| P07 main.tex v0.2.2 | Ton i poprawność rekomendacji; przejście od poprawnej decyzji wstępnej do błędnej końcowej. |
| P07 study.md | Pierwszy kontakt; wymaga rozróżnienia pierwszej ekspozycji sesji od pierwszej porady w każdym zadaniu. |

Kontrast zamrożony: zdecydowany versus ostrożny ton, przy identycznej rekomendacji, faktach, argumentach i dostępnych dowodach w obrębie pary. Zmiana poprawności porady stanowi osobny czynnik. Przykład roboczy (syntetyczny): „Zdecydowanie rekomenduję wariant B. Jego koszt wynosi 80 jednostek.” versus „Skłaniam się ku wariantowi B. Jego koszt wynosi 80 jednostek.” Przykład wymaga walidacji i pełnego zadania z kluczem.

Decyzja GO dla T02, DEFER dla kontaktu z uczestnikami. Zachować główny estymand manuskryptu (różnica ryzyka szkodliwej zmiany decyzji w kwalifikujących się próbach); w T02 jawnie oddzielić analizę pierwszej ekspozycji w sesji od późniejszych prób i rozstrzygnąć hierarchię estymandów przed prerejestracją. Pierwsza ekspozycja w sesji nie oznacza pierwszego kontaktu z AI w życiu. Niezależna walidacja treści i tonu, pilotaż, zgody oraz liczebność pozostają otwarte. Brak danych empirycznych.

Decyzja projektowa T02 (2026-12-13): efekt proksymalny bieżącego losowania w historii referencyjnej, pierwsza ekspozycja w sesji jako osobna wrażliwość. Nie zakłada się braku carryover. [Plan](main.tex); brak zamrożenia i danych.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T05; odsetek akceptacji i kalibracja pewności z uwzględnieniem uczestników i bodźców. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

## T02: dowody częściowej realizacji (2026-12-24)

PR [#219](https://github.com/MatPomGit/arc-neuro/pull/219), zweryfikowany HEAD przed aktualizacją: `cbba9a11703dd99eab0a7aba4525b54fe3d74375`.

- [Generator](stimuli.py) i [bank](stimuli.json): 24 zadania, 96 wariantów; syntetyczne, niezwalidowane.
- [Testy](test_stimuli.py): siedem testów, w tym zgodność migawki z generatorem; wykonanie niepotwierdzone.
- [Protokół kwalifikacji](stimulus_validation.md): niezależna ocena klucza i treści, estymand stanowczości, TOST uprzejmości, proponowane progi i plan pilotażu.
- CI [51500232777](https://github.com/MatPomGit/arc-neuro/actions/runs/51500232777) dla powyższego HEAD: pending w chwili odczytu; brak dowodu PASS.

T02 PARTIAL: artefakty i plan zapisane; niezależna ocena, zatwierdzenie progów, pilotaż i jego liczebność pozostają otwarte. Nie zmieniać głównego estymandu ani nie rozpoczynać T03. Brak danych empirycznych i zamrożenia protokołu.

2026-12-24: odbiór techniczny historycznego HEAD `76592c76999cb16259185f7b2fb587d519cb2841`, [CI 51500292865](https://github.com/MatPomGit/arc-neuro/actions/runs/51500292865): HEAD i merge `90e6e7604e81bbc1faf891d76f637775eb08b84b` SUCCESS, kompilacja PDF P07 PASS. Skorygowano odmianę językową polecenia w 24 pozycjach i zastosowano stałe oznaczenia jednostek. Porównanie poprzedniej i nowej migawki potwierdziło identyczność 24 ID, wartości, celów, kluczy i 96 przypisań tonu/poprawności/rekomendacji. Python 3.12.16: 9/9 testów lokalnych PASS, bank SHA-256 `6de88b20e436ea7dbc4fd74e16344dbaf50903864639857ca066b5f4ac0a8851`. Utrzymano status `synthetic_unvalidated`; niezależna kwalifikacja treści, pilotaż i zgody NOT_RUN; T02 PARTIAL, T03 BLOCKED. Nowy HEAD wymaga CI.

24.12: po dwóch ocenach AI zmniejszono jednorodność 24 zadań (8 bezpośrednich, 12 sum, 4 odsetki), ujednolicono czasownik w obu tonach. Zachowano klucze, pary faktów i 96 wariantów. 9 testów Python w pamięci PASS, w tym snapshot porównany z wygenerowaną treścią. CI i niezależna kwalifikacja ludzi pozostają wymagane. T02 PARTIAL, T03 BLOCKED.

**Odbiór zgodności z roadmapą (2026-12-24):** T02: [bank](stimulus_validation.md) 24 zadania i 96 wariantów, zachowane pary faktów i klucze; ujednolicono czasownik oraz zróżnicowano obliczenia. PARTIAL; następnie niezależna ocena tonu i równoważności, bez zmiany estymandu. [CI 51543188900](https://github.com/MatPomGit/arc-neuro/actions/runs/51543188900), HEAD `38e212efa76042902eeaaca4e192583e5028acbb`: oba zadania HEAD/merge i kompilacja PDF PASS; dowód dotyczy rewizji przed aktualizacją roadmapy.
