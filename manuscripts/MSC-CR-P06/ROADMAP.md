# ROADMAP — MSC-CR-P06 — Krótka edukacja o AI a niezależność poznawcza

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Przed realizacją odczytaj aktualny protokół, istniejące Issues i dowody; nie duplikuj prac. Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-CR-P06 | Macierz dowodów i GO/NO-GO | brak | PASS (GO do T02) |
| T02 | Zdefiniować krótką interwencję edukacyjną o AI, aktywną kontrolę i niezależny test. | Jawne definicje, estymand i protokół | T01 GO | PARTIAL |
| T03 | Przygotować materiały o wyrównanym czasie, ocenę wierności interwencji i symulację mocy. | Reprodukowalna procedura lub kod Python i testy | T02 | BLOCKED |
| T04 | Po zgodach przeprowadzić randomizację z odroczonym pomiarem transferu. | Raport wykonalności, wymagane zgody i manifest dowodów | T03 | BLOCKED |
| T05 | Oszacować efekt edukacji na samodzielny osąd i kalibrację polegania na AI. | Wyniki z niepewnością i ograniczeniami | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T02. Wykorzystać istniejące definicje i projekt prerejestracji; uzupełnić wyłącznie luki protokołu. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01. Macierz dowodów i decyzja, 2026-12-04

Rewizja źródeł: `59e83d8b729e53931060f8678d70f183a674a112` (gałąź robocza); bazowy main: `0f233e6c86fc40b7ca2685b80d4e49c821415030`. Ryzyko R0 dla audytu dokumentacji; akwizycja pozostaje odrębną decyzją.

| Obszar | Dowód i ocena |
| --- | --- |
| Własność i pytanie | [paper.json](paper.json), [study.md](study.md), [main.tex](main.tex): lokalny manuskrypt MSC-CR-P06, status planned/draft; efekt przydziału do krótkiej lekcji względem aktywnej kontroli na trafność bez AI, u dorosłych. |
| Odrębność w ARC | [P01](../MSC-CR-P01/study.md): siła dowodu i retoryka rekomendacji; [P02](../MSC-CR-P02/study.md): podłużny efekt korzystania z AI; [P10](../MSC-CR-P10/study.md): moderacja transferu przez etap edukacji. P06 manipuluje edukacją i mierzy niezależny osąd bez rekomendacji, nie duplikuje tych kontrastów. |
| Dowody zewnętrzne | [Buçinca i in. (2021)](https://doi.org/10.1145/3449287): wymuszenie namysłu w decyzji wspomaganej; [Puppart i Aru](https://arxiv.org/abs/2503.10556) (aktualizacja odnotowana w [SCALE, IX 2026](https://scale.stanford.edu/ai/repository/brief-ai-literacy-intervention-does-not-significantly-reduce-over-reliance-and-increases-under-reliance-chatgpt-randomized-study)): krótka lekcja nie zmniejszyła istotnie nadmiernego polegania, zwiększyła niedostateczne poleganie podczas zadań z AI; [Bastani i in. (2025)](https://doi.org/10.1073/pnas.2422633122): oddzielenie praktyki wspomaganej od egzaminu bez AI w matematyce. |
| Bliskie projekty zewnętrzne | [CHI 2025](https://doi.org/10.1145/3706598.3713254): krótkie filmy AI literacy u dorosłych (odczyt rekordu, pełny tekst niedostępny w tej kontroli); [IJETHE 2026](https://doi.org/10.1186/s41239-026-00614-9): porównanie trybów informacji zwrotnej w edukacji wyższej z odroczonym transferem bez AI. Nie twierdzić, że P06 jest pierwszym badaniem transferu; wkład to konkretny kontrast lekcji, aktywnej kontroli i behawioralnej trafności. Przegląd ukierunkowany, niesystematyczny. |
| Materiały i pomiar | [Bank](materials/pilot-bank.json) i [lekcje](materials/lessons.json) odczytane na wskazanym SHA: 3 × 24 pozycje, po 8 kluczy U/S/N na formę, 72 unikatowe ID, 6 uzasadnień na formę; 2 × 10 ekranów, planowany czas 900 s. Kontrola struktury PASS, nie walidacja psychometryczna ani równoważność obciążenia. Bank publiczny z kluczem nie nadaje się bez zmian do badania głównego. |
| Protokół i analiza | [Projekt prerejestracji](preregistration.md), [plan analizy](materials/analysis-plan.md) i istniejące moduły Python: główny estymand ANCOVA, plan braków, Brier i ocena argumentacji. Brak zamrożenia, ostatecznej liczebności, potwierdzenia pilotażu i nowych testów kodu w T01. |
| Wykonalność i ograniczenia | Eksperyment internetowy bez specjalistycznej aparatury jest koncepcyjnie wykonalny; aplikacja opcjonalna, gotowość infrastruktury niezweryfikowana. Wymagane: niezależna ocena pozycji, pilot, zabezpieczone nowe formy, uzasadnienie efektu minimalnego, etyka i ochrona danych. Brak potwierdzenia zgód lub rejestracji. Nie przeprowadzono uwierzytelnionego bootstrap audit-live całego programu; proweniencja niepubliczna UNAVAILABLE. |

**Decyzja: GO do T02**, nie GO do rekrutacji. Nie ma podstaw do tezy o skuteczności, dalekim transferze ani specyficznym efekcie AI względem ogólnego treningu rozumowania. T02 powinno doprecyzować procedurę przydziału i niezależności testu oraz spójność estymandu z miarami; nie tworzyć ponownie materiałów ani nie uznawać protokołu za zatwierdzony. T03 i dalsze pozostają zgodnie z zależnościami zablokowane. Definicje E0–E8 w odczytanym AGENTS.md i roadmapie: UNAVAILABLE; odbiór według kryterium T01. Bez zmiany statusu naukowego, publikacji, danych lub uprawnień.

Decyzja projektowa 2026-12-13: Decyzja projektowa: minimalny efekt H1 = 8 punktów procentowych (około dwóch pozycji z 24), bez utożsamiania go z d=0,35 przy dowolnym SD. Scenariusz rekrutacji 320 (304 zaokrąglone w górę); niezależne pilotaże 20 poznawczy i 60 ilościowy. Przed zamrożeniem sprawdzić moc dla 8 pp z rozrzutem, brakami i estymatorem ANCOVA/HC3/MI; wybrać najmniejsze wystarczające N podzielne przez 20. Nie dobierać efektu na podstawie różnicy ramion w pilotażu. Randomizacja 1:1 z uwzględnieniem form i warstw; dopuszczalne końcowe niepełne bloki, bez zmiany wcześniejszych przydziałów. Bez wykonania nowej symulacji, zamrożenia protokołu ani zmiany statusu.


## T02. Dowody częściowej realizacji, 2026-12-24

PR #218, zweryfikowany HEAD przed aktualizacją roadmapy: `7846f8b93453ca46580a48bad1f99b0803680290`.

- [Preregistracja](preregistration.md): sześć kolejek alokacji, bloki 4/8, ukrycie przydziału i deklaracja pomocy zewnętrznej.
- [Generator alokacji](materials/allocation.py) i [testy](../../tests/test_p06_allocation.py): implementacja referencyjna, nie infrastruktura produkcyjna.
- [Przegląd rozłączności](materials/stimulus-overlap-review.md): kontrola leksykalna i wstępna ocena semantyczna; [formularz](materials/expert-overlap-review.csv), [walidator](materials/overlap_review.py) i [testy](../../tests/test_p06_overlap_review.py).
- [Manuskrypt](main.tex) i [instrukcja materiałów](materials/README.md): aktualizacja opisów protokołu.
- Odbiór techniczny pozostaje otwarty: wymagane rzeczywiste wykonanie testów, kontrola zgodności dokumentów i kompilacji. Ostatni odczyt CI dla wcześniejszego SHA e5983faf713ea755b39018752407c0561b2495fb: pending, run 51498549256; nie przenosić statusu na nowszy HEAD.
- Brak ocen niezależnych ekspertów, pilotażu, zamrożenia protokołu i zgód. Nie interpretować formularzy ani danych syntetycznych jako wyników badania.

Uzupełnienie dowodów E1.21–E1.29, HEAD `2200066487fc776299c6ae0d423e57cb6df67314`:
- Statycznie potwierdzono zgodność kluczy ramion i 20 identyfikatorów ekranów z walidatorem. Dodano kontrolę dziewięciu nagłówków CSV i szerokości wierszy oraz pięć podtestów regresyjnych (brak, nadmiar, duplikat nagłówka, krótki i długi wiersz). Audyt statyczny testów nie zastępuje ich wykonania.
- [Plan analizy](materials/analysis-plan.md): poprawiono dwie ścieżki poleceń po migracji; potwierdzono istnienie skryptów. [Karta badania](study.md) i [README](materials/README.md): uzgodniono alokację, samodzielność, pilotaże 20/60, efekt 8 pp, robocze N=320 i odroczenie informacji zwrotnej do T2.
- CI dla SHA c0a99e8d166fc7a00a3b285bd679f1670d0545b0: run 51499029464, pending w chwili kontroli, brak logów zadań. Nie jest to dowód wykonania testów ani status aktualnego HEAD. Kompilacja nadal niepotwierdzona.

T02 PARTIAL; T03 i dalsze pozostają BLOCKED do odbioru T02. Następna czynność: ocena ekspercka materiałów i zgodność protokołu (zob. aktualny odbiór poniżej).

## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T06; wpływ edukacji na odroczony samodzielny osąd i kalibrację polegania na AI. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

24.12: dwie oceny AI potwierdziły 72 klucze z uwagami B11/B13/B21. Rewizja 0.1.1 poprawia te pozycje i cztery ćwiczenia kontrolne (dobór technologii), bez zmiany kluczy, domen, losowania i hipotez. Python: 72 pozycje, 2 puste formularze zgodne, 20 ekranów, 8 ćwiczeń; 1440 porównań leksykalnych bez trafień. T02 PARTIAL; niezależne oceny ludzi, pilotaż i CI nowego HEAD wymagane.

**Odbiór zgodności z roadmapą (2026-12-24):** T02: [materiały](materials/stimulus-overlap-review.md) 72 klucze, korekty B11/B13/B21 i aktywnej kontroli zgodne z definicjami; brak zmiany H1. PARTIAL; odbiór ekspercki i pilotaż, potem wyrównanie czasu, wierność i kalibracja mocy (T03 BLOCKED). [CI 51543191306](https://github.com/MatPomGit/arc-neuro/actions/runs/51543191306), HEAD `07de35181f5d9229c47e006fbab52b7c72ecd63b`: oba zadania HEAD/merge i kompilacja PDF PASS; dowód dotyczy rewizji przed aktualizacją roadmapy.
