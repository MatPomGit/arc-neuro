# ROADMAP — MSC-ADHD-R02 — Wiarygodność czasowa mobilnego i niskokanałowego EEG w pediatrycznym ADHD/NDD

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: [plan programu](../../ROADMAP.md#adhd) Przed realizacją odczytaj aktualny protokół, Issues i dowody; nie duplikuj istniejących prac. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-R02 | Macierz dowodów i GO/NO-GO | brak | GO |
| T02 | Ustalić pytanie o wiarygodność czasową mobilnego i niskokanałowego EEG oraz kryteria kwalifikacji zadań, interwencji i monitorowania stanów. | Jawne definicje i kryteria, zapisane w protokole | T01 GO | PASS |
| T03 | Przeprowadzić reprodukowalne wyszukiwanie i niezależną kwalifikację źródeł; ekstrakcja znaczników zdarzeń, zegara, błędu/dryfu, liczby kanałów, referencji i artefaktów. | Reprodukowalna procedura, źródła lub kod Python i testy | T02 | BLOCKED |
| T04 | Ocenić ryzyko błędu, porównywalność urządzeń i heterogeniczność miar; nie łączyć nieporównywalnych efektów. | Raport i dowody, wymagane zgody jeśli dotyczy | T03 | BLOCKED |
| T05 | Opracować syntezę i jawne ograniczenia dowodów klinicznych oraz technicznych. | Wyniki, niepewność i ograniczenia | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

T03: odbiór częściowy; wznowienie po uzyskaniu korpusu i niezależnej kwalifikacji. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Dowody T01 (2026-12-03, audyt częściowy)

Punkt odniesienia: HEAD `f3f625db3d73d110e232866bb1bd82c3b01022ce`, PR #113.

| Obszar | Dowód | Ocena |
| --- | --- | --- |
| Pytanie i zakres | [review_protocol.yaml](review_protocol.yaml): pediatryczne ADHD/NDD, pomiar związany z zadaniem lub zdarzeniem; deklarowane zamrożenie 2026-10-01 | PASS dla istnienia definicji, nie dla niezależnego potwierdzenia daty |
| Proweniencja wyszukiwania | [Methods](sections/02_methods.tex): deklarowane 828 rekordów, 30 kandydatów, 21 bez pełnego tekstu; nie odtworzono eksportu | PARTIAL |
| Czułość wyszukiwania | Methods wskazuje brak pozytywnego rekordu kontrolnego DOI 10.3390/jpm12050731 oraz błędną kwalifikację przeglądu DOI 10.2196/84707 | PARTIAL; wymaga kontroli źródeł |
| Bibliografia | [references.bib](references.bib) pusty w odczytanej rewizji | FAIL |
| Odrębność wewnętrzna | [R01](../MSC-ADHD-R01/study.md) dotyczy miar czasowych powrotu do regulacji; [P05](../MSC-ADHD-P05/study.md) dotyczy walidacji pomiarów EEG. R02 mapuje warunki wiarygodności pomiaru na podstawie literatury | PARTIAL; nie jest dowodem nowości globalnej |
| Odrębność zewnętrzna | DOI 10.2196/84707 jest kandydatem do porównania zakresu; wymagana weryfikacja pełnego tekstu i ekstrakcji domen | PARTIAL |
| Raportowanie | Protokół wskazuje PRISMA 2020, Methods wskazuje PRISMA-ScR; uzgodnienie wymaga udokumentowanej decyzji bez nadpisywania zamrożonej wersji | PARTIAL |
| Synteza | [Results](sections/04_results.tex) nie zawiera wyników | NOT_RUN |

**Decyzja robocza:** GO warunkowe dla dalszego audytu, nie dla zatwierdzenia T01 ani odblokowania T02. Potencjalny wkład: mapowanie proweniencji znaczników zdarzeń, walidacji synchronizacji, dryfu, artefaktów i powtarzalności w istniejącym zakresie protokołu. Nie deklarować potwierdzonej nowości ani skuteczności klinicznej. Należy zweryfikować dostępność korpusu, zakres konkurencyjnych syntez oraz bibliografię. Nie zmieniono protokołu, statusu naukowego ani zgód. `audit-live`: UNAVAILABLE; testy repozytorium: NOT_RUN na etapie zapisu.

### Odbiór T01 (2026-12-03)

Decyzja GO dla wykonalności przeglądu, nie dla potwierdzenia globalnej nowości ani gotowości publikacyjnej. Zweryfikowano źródła wydawców: [Park i wsp., 2026](https://doi.org/10.2196/84707) obejmują 64 badania, w tym 8 dotyczących oceny interwencji i 5 monitorowania zadania/stanu; pokrycie zakresu jest znaczne. [Badanie kontrolne z 2022 r.](https://doi.org/10.3390/jpm12050731) obejmuje 73 dzieci (42 ADHD i 31 kontroli) w warunkach zadania o różnych tempach. Jest kandydatem do kwalifikacji, nie zatwierdzonym rekordem ekstrakcji. Uzupełniający przegląd [Wearables in ADHD](https://doi.org/10.3390/diagnostics15182359) ma szerszy zakres modalności. R02 wymaga skoncentrowania syntezy na technicznej wiarygodności wnioskowania czasowego zgodnie z istniejącym pytaniem; nie deklaruje się pierwszeństwa. Odtworzenie korpusu oraz pełna kwalifikacja należą do T03. Brak dostępu do pierwotnego eksportu nie blokuje ponownego wyszukiwania. T02 odblokowane; protokół i status naukowy bez zmian. CI poprzedniego HEAD w toku, audit-live UNAVAILABLE; odbiór naukowy T01 nie stanowi zgody na merge.

### Dowody T02 (2026-12-03)

[Protokół](review_protocol.yaml) zawiera datowane doprecyzowania definicji, populacji i kwalifikacji, zachowujące historyczne pola pierwszej fazy wyszukiwania. [Methods](sections/02_methods.tex) i [study.yaml](study.yaml) uzgodniono z zakresem zamrożenia oraz raportowaniem PRISMA-ScR (DOI 10.7326/M18-0850). Brak nowego liczbowego progu kanałów; niejednoznaczne przypadki wymagają rozstrzygnięcia. Bibliografia była niepusta przy ponownym odczycie, więc wcześniejszy zapis FAIL nie opisuje aktualnej zawartości. Odbiór E5 i testy pozostają otwarte; T03 nadal BLOCKED.

### Odbiór T02 (2026-12-03)

PASS dla kryterium naukowego: jawne definicje i kryteria zapisano w protokole i uzgodniono z opisem metod; kontrola źródłowa na HEAD `eee7055f70de8d5cfd11d7a60ed20134fce0258c`. Zachowano pierwotne pola i datowano doprecyzowania po pierwszym wyszukiwaniu. PRISMA-ScR wskazano jako standard końcowego raportowania. Niejednoznaczne przypadki niskokanałowego EEG pozostają do rozstrzygnięcia podczas kwalifikacji; brak arbitralnego progu liczbowego. T03 odblokowane. Nie potwierdzono niezależnej kwalifikacji, kompletności źródeł ani wyników. CI na kontrolowanym HEAD w toku (run 47038099522), kompilacja LaTeX niezweryfikowana; odbiór naukowy nie jest odbiorem integracyjnym ani zgodą na merge.

### Dowody T03 (2026-12-03)

[Procedura](analysis/README.md), [pilotaż PubMed](analysis/pubmed_search.py) i [testy offline](tests/test_pubmed_search.py) dokumentują dwa warianty zapytania, kontrolę kompletności, proweniencję, deduplikację po PMID, niezależną kwalifikację i ekstrakcję z lokalizatorem dowodu. Testy i wyszukiwanie na żywo jeszcze NOT_RUN; dostęp do innych baz i niezależnej oceny niepotwierdzony. Nie przypisano żadnych rekordów do zbioru włączonego. T03 IN_PROGRESS; T04 BLOCKED.

### Walidacja T03 (2026-12-03)

Na HEAD `16189f0416dc0f874ebfef9b48574032d1039458` odtworzono lokalnie oba pliki Python, potwierdzając zgodność Git blob SHA (`8580a82967904e2df0d9f526c5ca207fdd8cddc5`, `6119df1d291dd33b1d36d60f27450099d105f514`). Python 3.13: `python -m unittest discover -s tests -v` w izolowanej kopii manuskryptu: 6/6 PASS. Próba pilotażu 04:56 UTC: błąd DNS NCBI (`URLError`, Errno -3), manifest FAILED, brak pobranych odpowiedzi i brak ustalonej liczebności. Dostęp do API w tym środowisku UNAVAILABLE; nie jest to zerowy wynik wyszukiwania. CI kontrolowanego HEAD w toku (47038726619). Niezależna kwalifikacja i ekstrakcja nadal niewykonane; T03 otwarte. Nie zmieniono protokołu ani statusu naukowego.

### Odbiór częściowy T03 (2026-12-03)

Procedura i testy offline przyjęte częściowo na podstawie raportu E4. Wyszukiwanie systematyczne i niezależna kwalifikacja nieukończone. Pilotaż ręcznej ekstrakcji, nie wynik systematycznego wyszukiwania: [PMC10349902](https://pmc.ncbi.nlm.nih.gov/articles/PMC10349902/), sekcja metod rejestracji EEG: BioSemi ActiveTwo, siedem lokalizacji skalpowych Fz, FCz, Cz, Pz, Oz, F3, F4 oraz CMS/DRL i elektrody mastoidalne; referencja online CMS, zadanie Go/No-Go. Kwalifikacja UNCLEAR, nie potwierdzono kryterium niskokanałowości w pełnej ocenie ani kompletności ekstrakcji artefaktów; brak niezależnego recenzenta. Próba dostępu przez DOI 10.3390/jpm12050731 nie powiodła się w narzędziu przeglądania; nie oznacza braku publikacji. T03 pozostaje IN_PROGRESS, T04 BLOCKED. Kontynuować dostępne wyszukiwanie i ekstrakcję, bez deklarowania kompletności.

### Odbiór pilotażu T03 (2026-12-03)

[CSV](analysis/pilot_extraction.csv): 21 wierszy Chen 2022 (19 REPORTED, 2 NOT_ASSESSED), pojedyncza ekstrakcja AI. Nowi kandydaci: [PMID 38247413](https://pmc.ncbi.nlm.nih.gov/articles/PMC10811401/), [PMID 41368620](https://pmc.ncbi.nlm.nih.gov/articles/PMC12683163/) z rozpoznawczego wyszukiwania web, nie systematycznego. Sprawdzić nakładanie prób. T03 otwarte; CI 47039236128 w toku.

**E5:** CSV 56/56 (50 REPORTED, 6 NOT_ASSESSED). [Zależność raportów](analysis/README.md#t03-zależność-raportów-neurofeedbacku-2026-12-03): POSSIBLE_OVERLAP. T03 BLOCKED: korpus, niezależna ocena, dokładne mapowanie prób. T04 BLOCKED.


### Audyt dostępu T03 (2026-12-24)

[Raport częściowy](analysis/search_access_audit.md), commit `876df4bbf3be0a2dca754a46fc1b06329cde014b`: brak kompletnego checkpointu w kontrolowanym drzewie manuskryptu, pusty rejestr wyszukiwania, trzy zgłoszone pary DOI–PMID wymagające niezależnej weryfikacji. Brak surowych odpowiedzi i liczebności; dostęp UNAVAILABLE, nie zero. Odbiór PARTIAL; T03 BLOCKED do uzyskania reprodukowalnego korpusu i niezależnej kwalifikacji. T04–T06 bez zmian. Weryfikacja 2026-12-24: 3/3 par DOI–PMID potwierdzone na publicznych rekordach, parser kontroli i kompletności 13/13 testów offline PASS; [dowód i bloby](analysis/search_access_audit.md#identifier-and-parser-verification-2026-12-24). Nadal bez korpusu oraz kwalifikacji.

## Ścieżka publikacyjna do zgłoszenia

**Zakres:** przegląd. Bramka wejściowa: T06; jednoznaczne źródła i selekcja, typy torów EEG oraz granice wnioskowania. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

Kontrola 2026-12-24: [pilotaż Lim 2023 i konflikt numeru rejestracji](analysis/README.md#kontrola-źródłowa-lim-i-wsp-2026-12-24), 16 nowych wierszy, bez formalnej inkluzji. Historyczny CI 51493227175, oba joby 13/13 testów i PDF PASS. T03 BLOCKED, dalsze bramki bez zmian.

Kontrola 2026-12-24: [oficjalny rejestr NCT01344044](analysis/README.md#rozstrzygnięcie-zakresu-rejestru-nct01344044-2026-12-24) potwierdził 2 fazy; raport 2023 nie odpowiada ich projektowi ani okresowi rejestru, zachowano konflikt identyfikatora oraz powiązanie z odrębnym raportem 2019. CI 51499944580 na wcześniejszym exact HEAD i merge: 13/13 testów i PDF PASS. T03 BLOCKED.

Kontrola 2026-12-24: [rzeczywisty ograniczony test ESearch/EFetch](analysis/search_access_audit.md#real-pubmed-positive-control-request-2026-12-24) 3/3 par DOI–PMID w obu wariantach broad/focused ograniczonych do UID; brak formalnego eksportu. CI 51503520520 exact HEAD/merge 13/13 testów i PDF PASS. T03 BLOCKED.

Kontrola 2026-12-24: [rodzina Chen 2021–2022](analysis/README.md#potencjalna-zależność-raportów-chen-20212022-2026-12-24), publiczna rozprawa (metadane i spis treści) potwierdza wspólną linię badawczą; zachować POSSIBLE_OVERLAP. Po odczycie metod Chen 2021: 8/9 REPORTED, dryf NOT_ASSESSED. Historyczny CI 51507847037: 13/13 testów i PDF PASS. T03 BLOCKED, brak formalnej kwalifikacji.

**Odbiór zgodności z roadmapą (2026-12-24):** T03: ekstrakcja Chen 2021 ([CSV](analysis/pilot_extraction.csv)) 8/9 pól REPORTED, dryf NOT_ASSESSED, zależność raportów 2021/2022 nadal POSSIBLE_OVERLAP. Pilotaż zgodny z planem, pełne T03 BLOCKED do uzyskania korpusu oraz niezależnej selekcji. [CI 51543159444](https://github.com/MatPomGit/arc-neuro/actions/runs/51543159444), HEAD `6bd1dd69eec1c8c670e08c61382ba44a4fa72810`: oba zadania HEAD/merge i kompilacja PDF PASS; dowód dotyczy rewizji przed aktualizacją roadmapy.

### T03: rzeczywisty pilotaż PubMed (2026-12-24)

[Rejestr dwóch kwerend](search_log.yaml), [dowód z identyfikatorami i manifestem](analysis/pubmed_pilot_2026-12-24.json), [audyt](analysis/search_access_audit.md#unrestricted-pubmed-pilot-2026-12-24). Niezmienione zapytania: broad 162, focused 102, wszystkie wspólne z broad; EFetch 100% pokrycia, 162 unikatowe PMID, 6 bez DOI, 3/3 kontrole w obu wariantach. Zachowano listy PMID i rzeczywiste hashe odpowiedzi; XML i CSV tytułów przetworzono w pamięci, nie zapisano trwale. Nie są to liczebności PRISMA ani niezależna kwalifikacja. T03 BLOCKED nadal wymaga pozostałych baz, niezależnej selekcji i rozstrzygnięcia rodzin raportów. T04–T06/PUB bez zmian.

Weryfikacja spójności manifestu, zbiorów PMID, hashy i rejestru kwerend: PASS (Python, 162/102). [NCT04469335](analysis/README.md#uzupełnienie-rejestru-nct04469335-2026-12-24): oficjalny rejestr potwierdził planowaną N=165, nie tożsamość uczestników; utrzymano POSSIBLE_OVERLAP.

## Decyzja metodologiczna i ścieżka niskokosztowa (2026-12-24)

**Wybór: wąski przegląd zakresowy wiarygodności czasowego EEG.** Rozważono szeroką syntezę kliniczną, audyt raportowania i badanie sprzętowe. Wybrano metodologiczny scoping bez metaanalizy i bez nowych pomiarów: 162 broad/102 focused to wykonalny punkt wyjścia, lecz nie wolno automatycznie odrzucić 60 rekordów. Rozliczyć dostęp do baz przewidzianych protokołem, użyć finansowanego już dostępu uczelni, list źródeł [Park i wsp. 2026](https://www.jmir.org/2026/1/e84707) tylko do odkrywania/przekrojowej kontroli. Dwóch niezależnych oceniających, deduplikacja na poziomie raportu i badania, macierz znakowania zdarzeń, referencji, zegara, dryfu, artefaktów i jawnych mianowników. Rozdzielać R/NR/NA/U (U także o nieznanej stosowalności), R/(R+NR) i U/(R+NR+U) dla deduplikowanego kwalifikującego się raportu; nierozstrzygniętą inkluzję osobno, mianownik zerowy=NA. Rozdzielać deklarację od pomiaru; zachować POSSIBLE_OVERLAP dla Chen. W razie niedostępności baz przygotować jawnie ograniczony audyt raportowania PubMed + Park jako odrębny zakres, nie deklarować ukończenia zamrożonego przeglądu. Bez zakupów danych i EEG. [PRISMA-ScR](https://www.prisma-statement.org/scoping), [JBI](https://jbi-global-wiki.refined.site/download/attachments/355599504/JBI%20Manual%20for%20Evidence%20Synthesis%202024.pdf#page=169).

**Doprecyzowanie 2026-12-24:** manuskrypt, study i protokół uzgodniono z wąskim zakresem wiarygodności czasowej. Kryteria kwalifikacji pozostają bez zmian, T03 BLOCKED do dostępu i niezależnej selekcji; PubMed 162/102 to odkrywanie. W razie braku baz odrębna prospektywna rewizja przed ograniczonym audytem. Statusy naukowe i zgody bez zmian; koszt publikacji sprawdzić w PUB1.
