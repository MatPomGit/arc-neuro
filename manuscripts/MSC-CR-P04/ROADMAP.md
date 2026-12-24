# ROADMAP — MSC-CR-P04 — Ramowanie porad LLM i brakujący kontekst a rozpoznanie nieuprawnionych założeń

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Przed realizacją odczytaj aktualny protokół, istniejące Issues i dowody; nie duplikuj prac. Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-CR-P04 | Macierz dowodów i GO/NO-GO | brak | GO |
| T02 | Zdefiniować nieuprawnione założenia i manipulację ramowaniem oraz brakującym kontekstem. | Jawne definicje, estymand i protokół | T01 GO | PASS |
| T03 | Przygotować sparowane porady, niezależny klucz założeń i ocenę zgodności koderów. | Reprodukowalna procedura lub kod Python i testy | T02 | PARTIAL |
| T04 | Pilotaż zrozumiałości i randomizowane porównanie po zgodach. | Raport wykonalności, wymagane zgody i manifest dowodów | T03 | BLOCKED |
| T05 | Ocenić trafność rozpoznawania założeń, fałszywe alarmy i wpływ ramowania. | Wyniki z niepewnością i ograniczeniami | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T03, niezależne kodowanie i odbiór techniczny przygotowanego banku. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.


## T01. Macierz dowodów i decyzja, 2026-12-04

Uwierzytelniony odczyt GitHub: main `0f233e6c86fc40b7ca2685b80d4e49c821415030`, wejściowy HEAD PR #115 `12c1822eade77e74d9a58b33a596cb94050957de`. Właściciel naukowy: Mateusz Pomianek. R0: dokumentacja, bez akwizycji danych.

| Dowód | Ustalenie | Granica wnioskowania |
| --- | --- | --- |
| [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex), [paper.json](paper.json), [README](README.md) | Kanoniczny lokalny szkic; projekt czynnikowy ramowania i kompletności przesłanek, autor i właściciel potwierdzeni. | Brak zamrożonego protokołu, dostępnych danych, potwierdzonych zgód i prerejestracji. |
| [P01](../MSC-CR-P01/study.md), [P07](../MSC-CR-P07/study.md) | P01: jakość dowodu i retoryka a trafność osądu; P07: ton pewności pierwszej odpowiedzi a akceptacja. P04: rozpoznanie nieuprawnionych przesłanek w zależności od ramowania i dostępności kontekstu. | Odrębność koncepcyjna, nie dowód światowego pierwszeństwa ani niezależności przyszłych próbek. |
| Tversky i Kahneman (1981), [DOI](https://doi.org/10.1126/science.7455683) | Sposób sformułowania problemu może zmieniać wybór przy równoważnych konsekwencjach. | Klasyczne ramowanie decyzji nie jest bezpośrednim dowodem efektu ramowania porad LLM. |
| Buçinca, Malaya i Gajos (2021), [DOI](https://doi.org/10.1145/3449287) | Badanie nad nadmiernym poleganiem na AI uzasadnia osobny pomiar krytycznej oceny i akceptacji porady. | Nie testuje rozpoznawania brakujących przesłanek; nie przenosić wielkości efektu do mocy P04. |
| Modeling Future Conversation Turns to Teach LLMs to Ask Clarifying Questions (2024 preprint, [arXiv](https://arxiv.org/abs/2410.13788), ICLR 2025) | Niejednoznaczne zapytania stanowią problem dla odpowiedzi LLM; pytania doprecyzowujące są alternatywą wobec zgadywania intencji. | Wyniki dotyczą zachowania modeli, nie zdolności użytkownika do rozpoznania ukrytych założeń. |
| Habernal i Gurevych (2016), [ACL](https://aclanthology.org/D16-1129/) | Zweryfikowana pozycja bibliograficzna o przekonującym charakterze argumentacji, s. 1214–1223. | Uzasadnienie tła, nie bezpośredni dowód mechanizmu P04; w tej iteracji sprawdzono metadane. |
| Salvi i in. (2025), [DOI](https://doi.org/10.1038/s41562-025-02194-6), [korekta 2026](https://doi.org/10.1038/s41562-026-02588-0) | Eksperymentalne badanie perswazji GPT-4; po korekcie bezpośrednia przewaga personalizacji nad niepersonalizowanym GPT-4 nie jest statystycznie rozstrzygnięta. | Perswazja nie jest trafnością epistemiczną ani dowodem rozpoznania założeń. |
| ST-07 i opcjonalne app-study-web (study.md) | Możliwe zadania tekstowe z zamrożonymi poradami, bez specjalistycznej aparatury i płatnego API. | Gotowość platformy i stanowiska NOT_VERIFIED; przed T04 potrzebne prawa do bodźców, zgody i testy. |

**GO dla T02:** wykonalny projekt 2 × 2 (ramowanie rekomendacji przy stałym tonie pewności × kompletność dostępnego kontekstu). Proponowane ramowanie: nacisk na korzyści versus koszty, z tymi samymi faktami, konsekwencjami i rekomendacją w obrębie poziomu kontekstu. Nieuprawnione założenie to przesłanka istotna dla rekomendacji, której dostępny kontekst nie uzasadnia; nie musi być fałszywa. Dla każdej sytuacji przygotować parę z przesłanką ujawnioną i pominiętą, przy stałej poradzie, oraz niezależny klucz statusu przesłanek. Odsetek trafnych wskazań oceniać w warunku z rzeczywiście nieuprawnioną przesłanką, a fałszywe alarmy na przesłankach uzasadnionych; nie liczyć trafień przy zerowym mianowniku. W obu warunkach można oceniać poprawność klasyfikacji tych samych kandydackich przesłanek, ale estymand interakcji wymaga sprawdzenia porównywalności trudności i bazowej liczby celów. Zmianę decyzji traktować odrębnie od rozpoznania założeń. Kontrola zrozumiałości, równoważności treści, tonu i manipulacji w T03/T04. Bez twierdzenia o skuteczności przed danymi.

**NO-GO dla rekrutacji, pilotażu z ludźmi i pomiarów** do T03, wymaganych zgód, przygotowania platformy i manifestu. Celowany przegląd identyfikatorów i dostępnych opisów, nie przegląd systematyczny ani pełna ocena ryzyka błędu. Prywatna proweniencja UNAVAILABLE; nie wykonano uwierzytelnionego `bootstrap.py --mode audit-live` (brak takiej powłoki); nie deklaruje się pełnego audytu programu. Odczyt aktualnej gałęzi, PR i dokumentów: PASS. Brak wyniku wyszukiwania dedykowanego Issue nie dowodzi jego nieistnienia. Definicje numerowanych E0–E8 w AGENTS.md i roadmapie: UNAVAILABLE. Weryfikacja dokumentu: jawna macierz, decyzja i zależności, brak wyników empirycznych; CI dokładnego HEAD osobno. Bez zmian statusu naukowego, uprawnień, manuskryptu i zgód.


## T02. Protokół prospektywny 0.2.0, 2026-12-04

R2 (kontrakt metodologiczny, bez akwizycji). Baza main `cfbb5eeb6e181eaefe608ca60264dc28a8b8e8e7`; PR #115 z T01 scalony wcześniej. [study.md](study.md), [study.yaml](study.yaml) i [main.tex](main.tex) uzgodniono w zakresie definicji, randomizacji 2 × 2, głównego estymandu Delta dla tej samej docelowej przesłanki, kontroli stałych klas, procedury, braków, niepewności i planu liczebności. Delta jest kontrastem prawdopodobieństw wskazania nieuprawnienia, nie surową trafnością o różnych mianownikach. Wynik zmiany decyzji jest wtórny. Siedem syntetycznych kontroli arytmetycznych Python wykonano dla kontrastu, jego zakresu i granic braków (PASS; nie są danymi empirycznymi). Protokół niezamrożony, liczebność i zgody niezatwierdzone; T03 przygotuje oraz zwaliduje pary i klucz, T04 wymaga zgód i niezależnego pilotażu. Kompilacja PDF i CI dokładnego HEAD do odbioru technicznego; nie deklaruje się ich wykonania. Brak definicji numerowanych E0–E8 w dostępnych AGENTS.md i roadmapie. Kryterium dokumentacyjne T02 spełnione, bez zmiany statusu PROSPECTIVE.


## T03. Bank roboczy 0.1.0, 2026-12-04

[Scenariusze](protocol/stimuli.json), [generator i zgodność](protocol/stimuli.py), [procedura](protocol/README.md), [testy](../../tests/test_msc_cr_p04_stimuli.py). 12 fikcyjnych scenariuszy, cztery warianty na każdy, 144 etykiety referencyjne autora, ślepe pakiety i puste formularze. Rama B/K manipuluje kolejnością identycznych informacji, C/I obecnością uzasadnienia celu. Plan niezależnego kodowania, adjudykacji i progów pilotażu opisany; faktyczne oceny i walidacja semantyczna NOT_RUN. Kod i testy zapisane. Odczytane z GitHub identyfikatory blob: bank `021edf779227c41cdfa0d6aa86e47483e4f23535`, generator `bc92d1ae1af5b02fa42c2b8113c01bf2af1732f3`, testy `7b9a09f187d62a357cd8b8e3b635165ff863c03a`, main.tex `a9cb2bf56b45af9c66898e7cde832f9e1a0c9b9b`. Lokalne kopie zweryfikowane `git hash-object`, wszystkie identyczne z rewizją `cf9027c883e7a444f8d4555a2b165302071bbe86`. Python 3.13.5: `stimuli.py validate` PASS (12/48/144); `python -B -m unittest discover -s tests -p test_msc_cr_p04_stimuli.py -v` 13/13 PASS. SHA-256 kanonicznego banku `3d47a90e6e91cad49576f894af02d3b354051b928cbbfc3eb9cc70b7583d4c50`. `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex` PASS, 2 strony; PDF lokalny, nie zastępuje artefaktu w repozytorium. CI całego repozytorium na finalnym HEAD do potwierdzenia. T03 PARTIAL; T04 BLOCKED do niezależnego odbioru i wymaganych zgód. Nie ma danych empirycznych ani zamrożonego banku.

Decyzja 2026-12-13: pilotaż 80, scenariusze 320/560/1600 głównych według istniejącej reguły, z zaokrągleniem na ramię; obliczenia Python potwierdzają arytmetykę, nie moc. [Projekt](study.md). T03 PARTIAL bez niezależnych ocen i zgód.

## 2026-12-22: benchmark interpretacji i wykonalności

[Skrypt](analysis/criterion_benchmark.py), [raport](results/criterion-benchmark.json), 252 konfiguracje SDT, 86 przypadków |Delta|>=0,15 przy identycznym d; 48 000 sztucznych doświadczeń (32×1500) z 12 skorelowanymi odpowiedziami/osobę. 4 nowe testy oraz 13 istniejących PASS, raport identyczny bajtowo. Uczestnikowy i naiwny test Walda porównano wyłącznie jako analizę metodologiczną, nie moc głównego bootstrapu. Zachowano T03 PARTIAL, T04/T05 BLOCKED i PROSPECTIVE; brak rekrutacji i zmiany protokołu.


## 2026-12-24: częściowy odbiór semantyczny T03

[Raport kontroli modelowej](protocol/semantic_review.md), commit `8be09eba985d52bfac6d4826da1c5f77bdda80b0`, PR #216. W 12/12 scenariuszy nie wykryto logicznego wynikania celu w kontekście I; kontrole oceniono jako potencjalnie istotne. Bank i klucz bez zmian. Ocena modelowa nie zastępuje niezależnego kodowania, adjudykacji ani pilotażu; te pozostają NOT_RUN. T03 PARTIAL, PROSPECTIVE, T04–T06 BLOCKED. Wcześniejsze 13/13 testów banku PASS nie stanowi dowodu CI nowego HEAD; odbiór techniczny wymaga osobnego potwierdzenia.

2026-12-24: bank 0.2.0 po dwóch odrębnych ocenach modelowych, [szczegóły](protocol/semantic_review.md). Parafrazy, równoliczne zdania C/I, zrównoważone rekomendacje i kolejność, jawne preferencje; 17/17 testów Python w pamięci PASS. Oceny człowieka i odbiór semantyczny nowej wersji NOT_RUN, T03 PARTIAL, T04 BLOCKED.

## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T06; trafność wykrywania założeń, fałszywe alarmy i ramowanie; benchmark syntetyczny odrębny od eksperymentu. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

**Odbiór zgodności z roadmapą (2026-12-24):** T03: [bank 0.2.0](protocol/semantic_review.md) 12 scenariuszy, 48 wariantów, 144 etykiety; wyrównanie C/I i kolejności zgodne z planem. PARTIAL; następnie rzeczywiste niezależne kodowanie, adjudykacja i ocena równoważności, przed T04. [CI 51543183301](https://github.com/MatPomGit/arc-neuro/actions/runs/51543183301), HEAD `49a8067659e5c18b62a73c660aa28f7816622c47`: oba zadania HEAD/merge i kompilacja PDF PASS; dowód dotyczy rewizji przed aktualizacją roadmapy.
