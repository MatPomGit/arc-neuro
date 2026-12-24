# ROADMAP — MSC-CR-P09

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zmienia statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować odpowiedzialność, rodzaj porady AI i scenariusze rówieśnicze; ustalić wynik niezależny od deklarowanego zaufania. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | GO |
| T02 | Przygotować równoważne winiety, klucz kodowania i pilotaż zrozumiałości; zapewnić ochronę małoletnich. | Jawny protokół, metryka i plan analizy; kod Python, jeśli dotyczy | T01 GO | PARTIAL |
| T03 | Po zgodach oszacować kontrasty odpowiedzialności i decyzji społecznych, kontrolując bodźce i uczestników. | Raport z dowodami, niepewnością i ograniczeniami | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

## T01. Macierz dowodów (2026-12-13)

Celowy przegląd źródeł, nie przegląd systematyczny. Zweryfikowano metadane DOI i dostępne streszczenia/opisy wydawców. Nie ekstrapolowano wielkości efektów na młodzież.

| Źródło | Dowód i ograniczenie | Decyzja dla P09 |
| --- | --- | --- |
| Krügel, Ostermaier i Uhl (2023), Scientific Reports 13, 4569, [DOI](https://doi.org/10.1038/s41598-023-31341-0) | Eksperymentalny wpływ rad ChatGPT na osąd moralny; deklarowana świadomość wpływu nie odzwierciedla całego efektu. Dylematy moralne nie są relacjami rówieśniczymi. | Oddzielić wybór działania od deklaracji zaufania. |
| Flanagan, Georgiou, Scassellati i Kushnir (2024), Cognition 249, 105814, [DOI](https://doi.org/10.1016/j.cognition.2024.105814) | Porównanie dzieci 4–7 lat i dorosłych w zadaniu uczenia się słów od człowieka lub robota; różnice rozwojowe w zaufaniu. Nie dotyczy nastolatków ani odpowiedzialności moralnej. | Nie przenosić efektów między grupami wiekowymi; sprawdzić rozumienie etykiety źródła. |
| Leib, Köbis i Soraperra (2025), Computers in Human Behavior 171, 108709, [DOI](https://doi.org/10.1016/j.chb.2025.108709) | Prerejestrowany eksperyment: po egoistycznym zachowaniu przypisana odpowiedzialność różniła się między radą AI i człowieka, natomiast kosztowna kara nie. | Najbliższe badanie; rozdzielić przypisanie odpowiedzialności od wyboru reakcji relacyjnej. |
| Salatino, Prével, Caspar i Lo Bue (2025), Scientific Reports 15, 12329, [DOI](https://doi.org/10.1038/s41598-025-95587-6) | W próbie wojskowej wsparcie AI zmieniało decyzje moralne i obniżało deklarowaną odpowiedzialność. Kontekst odległy od szkoły. | Manipulować źródłem i ramą odpowiedzialności niezależnie; nie zakładać kierunku interakcji. |
| Crick i Dodge (1994), Psychological Bulletin 115(1), 74–101, [DOI](https://doi.org/10.1037/0033-2909.115.1.74) | Model przetwarzania informacji społecznych u dzieci; odrębne etapy oceny i wyboru reakcji. Nie bada AI. | Stosować sytuacje rówieśnicze i rozdzielić ocenę od wyboru. |

### Operacjonalizacja

Pytanie: czy etykieta źródła identycznej rady (AI vs człowiek) i rama odpowiedzialności (decyzja własna vs podkreślony udział doradcy) wpływają na przypisywanie odpowiedzialności decydentowi oraz wybór reakcji rówieśniczej? Schemat 2 × 2, winiety fikcyjne, randomizacja warunku; rama udziału doradcy nie oznacza przeniesienia prawnej odpowiedzialności. Źródło jest manipulacją etykiety, nie porównaniem jakości rzeczywistych modeli. Treść rady, konsekwencje i opcje odpowiedzi identyczne między czterema wersjami tej samej winiety. Bez generowania porad na żywo.

Odpowiedzialność oznacza ocenę udziału osoby podejmującej decyzję w jej następstwach. Wynik główny: liczba z 10 punktów odpowiedzialności przypisana decydentowi (pozostałe punkty doradcy), Y = punkty / 10, zakres 0–1. To ocena atrybucji, nie skala zaufania, sprawstwa ani odpowiedzialności prawnej. Jednostka obserwacji: uczestnik × winieta. Wynik wtórny: wybór reakcji wspierającej naprawę relacji spośród z góry zakodowanych opcji; oddzielnie przyjęcie rady, zaufanie przed ekspozycją oraz sprawdzenie manipulacji. Wybór hipotetyczny, nie zaobserwowane zachowanie w realnej relacji.

Estymand główny: różnica różnic średniej Y między ramami odpowiedzialności dla etykiet AI i człowiek, z równą wagą winiet i warunków; obustronny 95% CI. Kontrasty główne czynników i wynik relacyjny są wtórne. Zaufanie przed ekspozycją wyłącznie w analizie dodatkowej; nie kontrolować zaufania po ekspozycji w estymacji całkowitego efektu. Kierunek interakcji pozostaje otwarty. T02 ustali randomizację, estymator z uwzględnieniem zależności po uczestniku, braki, precyzję i kryteria pilotażu przed danymi.

Neutralne domeny: podział zadań w grupie, wybór wspólnej aktywności, uzgadnianie kolejności, wyjaśnianie drobnego nieporozumienia. Bez realnych nazwisk, przemocy, wykluczenia, danych identyfikujących lub rzeczywistej interwencji w relacje. Proponowana populacja 12–17 lat, do potwierdzenia po ocenie rozumienia i etyki; żadnych kontaktów z małoletnimi bez wymaganych zgód. Własne scenariusze, bez kopiowania narzędzi innych autorów.

### Decyzja

GO metodologiczne do T02: wartość stanowi kontekstowa replikacja/rozszerzenie eksperymentów nad odpowiedzialnością i radą, w neutralnych relacjach rówieśniczych, z niezależną manipulacją ramy odpowiedzialności i pomiarem wyboru reakcji. Nie twierdzimy, że efekt jest nowy lub występuje u młodzieży. Odrębność od MSC-CR-P08: wynik P09 to atrybucja odpowiedzialności i wybór reakcji, nie jakość promptów ani ich uzasadnień. GO nie jest zgodą na pilotaż z uczestnikami, rekrutację, pomiary, publikację ani zamrożeniem protokołu. Status danych empirycznych: niedostępne. W T02 zsynchronizować study.md, study.yaml, main.tex i bibliografię z przyjętą hierarchią wyników.

## T02. Protokół i walidacja techniczna (2026-12-13)

- [Protokół](protocol/t02.md): 8 winiet, 32 warianty, szablon i kodowanie, zrównoważona randomizacja blokowa, kryteria oceny eksperckiej i pilotażu poznawczego, ochrona małoletnich oraz plan analizy i braków.
- [Kod](analysis/t02.py) i [testy](analysis/test_t02.py): Python 3.13.5, standardowa biblioteka, seed 909. Polecenie z katalogu analysis: python -m unittest -v. Wynik 5/5 PASS lokalnie na blobach kodu 8c56d4be441b213001e8b510e35dcc3168d0aea7 i testów cbdbf52cb45d351468035e869b07d1ac2d8f40e7, potwierdzonych odczytem GitHub.
- Wyłącznie syntetyczny przykład (3 bloki, 12 fikcyjnych osób, 96 obserwacji): D=0,2000, SE=0,05774, normalny CI 95% [0,08684; 0,31316]; wartość zadana D=0,20. Testy obejmują równowagę, kolejność danych, braki, nieprawidłowe dane i zerową wariancję. To dowód poprawności implementacji, nie wynik badania ani kalibracja pokrycia CI.
- Zsynchronizowano study.md, study.yaml, main.tex (0.2.0) i references.bib; odczyt zdalny zgodny z zapisem. Pięć cytowań odpowiada pięciu wpisom DOI. Pełne CI i kompilacja niepotwierdzone.
- Stan PARTIAL: brak empirycznej oceny zrozumiałości i oceny eksperckiej; protokół niezamrożony, liczebność główna nieustalona. Dozwolone dalsze prace bez uczestników: walidacja techniczna banku, analiza wrażliwości na braki oraz planowanie precyzji. Nie podnosić statusu badań na podstawie syntetycznych testów.

### T02: dodatkowe dowody (2026-12-13)

Kod [t02_checks.py](analysis/t02_checks.py), [testy](analysis/test_t02_checks.py): Python 3.13.5, 6/6 PASS (python -m unittest -v test_t02_checks, katalog analysis), bez ponawiania poprzednich 5 testów. Bloby zgodne z lokalnymi: dc0fcea19f8e28b8c799d9129f13868074a0d4ee i 663b36fc4b02c44e81f2967b9c7124fe41ba8330. Walidacja 32/32 wariantów na odczytanym fragmencie banku: unikalność, kompletność, niezmienność treści i opcji poza S/R. To nie ocena semantyczna.

Granice braków (syntetyczne, seed 909): 96/96 odpowiedzi [0,20; 0,20]; 3/96 braków [0,1375; 0,2625]; cały dodatkowy brakujący blok 32/128 [-0,35; 0,65]. Granice ostre dla zrealizowanego kontrastu, nie CI. Test pełnego przeszukania 8 przypisań skrajnych PASS; ledger obejmuje całkowicie nieobserwowane bloki.

Plan precyzji: półprzedział 0,10, minimum 30 pełnych bloków; hipotetyczne 20% utraty bloków. SD 0,10/0,20/0,30/0,50/1,00/2,00: odpowiednio 30/30/35/97/385/1537 pełnych bloków, 152/152/176/488/1928/7688 osób alokowanych. Założenia, nie wyniki; próba główna nadal nieustalona.

Bibliografia: 5 DOI potwierdzone w źródłach wydawców/instytucji; uzupełniono Salatino i in., 12329 oraz tytuł Leib i in. Kompilacja 0.2.1: latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex, PASS (3 strony, bez ostrzeżeń o nierozwiązanych cytowaniach). Dodano csquotes i angielskie mapowanie APA z powodu braku polish-apa.lbx. Bloby main.tex 61d7b8cb01ac030ffe5f074792a844325447008a i references.bib 6533abbee5c78ea6fa71167fb83eb96ce4fbbb7e zgodne z lokalnymi. Nie zastępuje pełnego CI.

T02 pozostaje PARTIAL: ocena ekspercka, pilotaż, zgody i zamrożenie protokołu niepotwierdzone. T03 wymaga odrębnej autoryzacji.

Decyzja projektowa 2026-12-13: Decyzja projektowa: pilotaż poznawczy 40 osób, po 20 w każdej grupie wieku (pięć pełnych bloków czteroosobowych na grupę). Próba główna: co najmniej 30 kompletnych bloków, docelowa połowa szerokości CI kontrastu 0,10; po uwzględnieniu ryzyka niekompletnych bloków wybrać najmniejszą wystarczającą wielokrotność pięciu bloków (20 uczestników). Kalibracja wariancji blokowej i pokrycia CI przed zamrożeniem; bez uznawania 120 osób za potwierdzone minimum mocy. Zgody pozostają warunkiem. Bez wykonania nowej symulacji, zamrożenia protokołu ani zmiany statusu.


### T02: kalibracja precyzji i retencji (0.3.0)

- [Kod](analysis/precision_benchmark.py) i [wyniki](results/precision-benchmark.json): 12 konfiguracji × 2000 niezależnych syntetycznych prób × 5 sparowanych mechanizmów braków. NumPy 2.3.5; uruchomienie z katalogu manuskryptu: `python analysis/precision_benchmark.py --out results/precision-benchmark.json`.
- 5% braków niezależnych wierszy: p kompletności 0,193711; 5% utraty osób: 0,814506; 5% utraty bloków: 0,95. Warunkowa liczebność dla 30 bloków i 90% szans retencji: odpowiednio 760, 180, 140 osób. Nie są to rekomendowane liczebności.
- Pokrycie normalnego CI: bez braków 93,45–95,15%, selektywna utrata bloków 82,35–87,95%; ostre granice kontrastu zrealizowanego objęły prawdę w 120 000/120 000 powtórzeniach (nie CI populacyjny).
- 15 testów jednostkowych PASS i odtworzenie identycznego JSON. Prosty estymator średnich dostępnych odpowiedzi z blokowym SE: przy 5% niezależnych braków pokrycie 93,75–95,0%, przy selekcji 82,2–87,7%; kwalifikacja empiryczna nadal potrzebna. T02 nadal PARTIAL: ocena treści, pilotaż, zgody, kalibracja na rzeczywistych brakach i zamrożenie protokołu pozostają otwarte. Jeśli pełne bloki okażą się niewykonalne, przed zamrożeniem należy zakwalifikować estymator niekompletnych bloków, nie zwiększać automatycznie N.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T04; kontrasty odpowiedzialności i decyzji społecznych; nie utożsamiać symulacji braków z zachowaniem uczniów. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

**Odbiór zgodności z roadmapą (2026-12-24):** T02: [protokół](protocol/t02.md) i [testy](analysis/test_t02_checks.py): 8 winiet, 32 warianty, izolowane ramy i źródła, równoważność pozostałej treści. Usunięto przeciek instrukcji S1, 22/22 testów P09 PASS w obu jobach. PARTIAL; następnie niezależne oceny równoważności, pilotaż zrozumiałości i kwalifikacja precyzji, bez zmiany H1 ani 23 bramek. [CI 51546075664](https://github.com/MatPomGit/arc-neuro/actions/runs/51546075664), HEAD `80fa81378f8cfcaa84252b586aa7129df4579013`: oba zadania HEAD/merge i kompilacja PDF PASS; dowód dotyczy rewizji przed aktualizacją roadmapy.
