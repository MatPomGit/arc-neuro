# ROADMAP — MSC-ADHD-R01 — Taksonomia czasowych miar powrotu do regulacji

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: niniejszy plan, [plan programu](../../ROADMAP.md#adhd) Przed realizacją odczytaj aktualny protokół, Issues i dowody; nie duplikuj istniejących prac. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-R01 | Macierz dowodów i GO/NO-GO | brak | GO |
| T02 | Zweryfikować definicje i celowe przykłady źródłowe; rozliczyć odrębność P10/S02. | Cztery rodziny miar z rozłącznymi regułami na poziomie operacjonalizacji; jawne źródła z lokalizatorem, niezależna weryfikacja przykładów i odrębności P10/S02; zatwierdzony plan benchmarku przed uruchomieniem | T01 GO | PARTIAL |
| T03 | Zbudować macierz definicji początku, końca i cenzorowania recovery; rozdzielić wyniki empiryczne od metod. | Reprodukowalna procedura, źródła lub kod Python i testy | T02 | BLOCKED |
| T04 | Wykonać prospektywny benchmark dryfu, szumu, braków i cenzorowania; raportować mianowniki, warunkowy błąd czasu, niezgodność i MCSE. | Raport i dowody, wymagane zgody jeśli dotyczy | T03 | BLOCKED |
| T05 | Uzgodnić kodowanie przykładów oraz zinterpretować niezgodność, błędy i cenzorowanie benchmarku. | Wyniki, niepewność i ograniczenia | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T02, zweryfikować operacyjne reguły i celowe przykłady. Rewizja 2026-12-24: 72×625 prób, tabela E/C i osobne U, różnica T wyłącznie E/E, błąd względem tej samej definicji na bezszumowej trajektorii, jawne mianowniki i MCSE. Benchmark NOT_RUN. T02 PARTIAL, T03–T06 BLOCKED.

## Archiwalne kryteria pełnego przeglądu (DEFER)

Poniższy blok i historyczne zapisy T01–T03 oraz odtworzenia kwerend dotyczą dawnego planu przeglądu. Ich sformułowania o następnych krokach, odzyskiwaniu abstraktów, selekcji i PRISMA-ScR są historyczne, nie obowiązują w aktywnym zakresie. Aktywny jest plan T02–T06 z góry dokumentu.

- independent eligibility rescreening: Preserve source record identities and provenance, independently screen excluded interruption studies, reconcile disagreements and update eligibility flow without automatically changing inclusion counts.
- recovery benchmark robustness: Extend synthetic recovery benchmark with varied drift, noise, missingness and censoring; report denominators, bias and sensitivity, distinguish synthetic from empirical validation.
- missing abstract recovery: Recover bibliographic metadata and abstracts for records with incomplete evidence, independently adjudicate eligibility and document unresolved records without fabricating abstracts.

Stan: NOT_VERIFIED do czasu weryfikacji dowodów w odpowiednich etapach. Nie jest to dodatkowa kolejka; wznowienie pełnego przeglądu wymaga odrębnej rewizji zakresu.

## T01: GO dokumentacyjne

[Pełna historia i macierz dowodów T01](research/T01_AUDIT_HISTORY.md). E5: GO warunkowe dla odzyskania źródeł; brak oryginalnego eksportu, pełnych wyszukiwań i audit-live. Historyczne liczebności nie są formalnymi wynikami PRISMA. Metody skorygowane w 130fb4bc1f6ccdfde0c34a89d40e11b79b97a344; protokół bez zmian. PRISMA-ScR do rozliczenia przy redakcji.

## T02: E1, 2026-12-03

[Audyt czterech rekordów DOI](research/T02_SOURCE_AUDIT.md): metadane i dowody abstraktowe dostępne, dwa rekordy kandydackie i dwa graniczne. Nie odzyskano pierwotnego eksportu ani identyfikatorów wierszy. Celowana kwerenda nie stanowi formalnej selekcji; T02 pozostaje otwarte do oceny pełnych tekstów i rozliczenia braków.

E2: [ponowna kwalifikacja](research/T02_SOURCE_AUDIT.md) daje 3 robocze INCLUDE i 1 PENDING; nie są to liczebności PRISMA. Skorygowano interpretację dynamiki PES i odnotowano rok Soshi 2015 według wydawcy. Pierwotne identyfikatory brakujących abstraktów UNAVAILABLE. T02 nadal otwarte.

E3: [pełnotekstowe rozstrzygnięcie Altmann 2014](research/T02_SOURCE_AUDIT.md), 4 robocze INCLUDE, bez formalnej selekcji PRISMA. Pierwotny eksport UNAVAILABLE; indywidualne reguły czasu stabilizacji nieustalone. T02 oczekuje kontroli i odbioru.

E4: [kontrola spójności i granice odbioru](research/T02_SOURCE_AUDIT.md). Cztery rekordy pilotażowe rozliczone; historyczne braki UNAVAILABLE. Nie zmieniono protokołu, formalnych liczebności ani zależności roadmapy. Pełny odbiór T02 nadal otwarty.

E5: odbiór PARTIAL na HEAD 3891f00e1e5f00fd8ff714dae7e5b87e9003a364. Cztery rekordy z jawną kwalifikacją pilotażową; protokół niezmieniony. Brak korpusu źródłowego i podwójnej selekcji uniemożliwia pełny odbiór T02. CI #798 in_progress na tej rewizji, audit-live UNAVAILABLE. Zależność T03 od T02 pozostaje: dozwolone wyłącznie przygotowanie i sprawdzenie procedury ekstrakcji na dostępnych rekordach (bez końcowej syntezy i bez zmiany statusu BLOCKED). T02 wznowić po odzyskaniu identyfikatorów lub odtworzeniu udokumentowanej kwerendy; brakujące rekordy nie są wykluczeniami. Nowy commit wymaga CI przed merge.

## T03: pilotaż E1, 2026-12-03

[Procedura i macierz](research/T03_PILOT.md): cztery rekordy, 28 pól istniejącego schematu. Rozdzielono trajektorie od adjustment i nieustalone reguły końca. Pełne T03 pozostaje BLOCKED; testy Python w E2.

E2: [walidacja pilotażu](research/T03_PILOT.md), 6/6 testów Python na kopiach zgodnych z SHA blob, test zapisany w repozytorium. Pełne T03 BLOCKED; CI i ponowna kontrola źródeł niepotwierdzone.

E3–E4: [recenzja i korekta pilotażu](research/T03_PILOT.md). Poprawiono początek recovery, stan odniesienia, populację i rozdzielczość pomiaru. Python 3.13.5: 7/7 PASS, trzy zgodne SHA blob; test dokładnej zapisanej wersji. T02 PARTIAL, pełne T03 BLOCKED. CI i audit-live niepotwierdzone. Historia T01 zachowana bez zmian w osobnym pliku.

E5: odbiór pilotażu PASS, pełne T03 BLOCKED. Na HEAD 41dcaab7fab569c14d09e231d5f428e399e3e2e8 potwierdzono niezmienione SHA macierzy, testu i schematu zgodne z zapisanym raportem E4 oraz niezmieniony protokół. Zapisany wynik 7/7 PASS dotyczy testów strukturalnych czterech rekordów, nie pełnej ekstrakcji. CI #806 in_progress na tej rewizji, audit-live UNAVAILABLE; nie wykonano ponownego lokalnego uruchomienia. Nie odblokowano T04–T06. Nie powtarzać pilotażu bez nowych dowodów. Przejść do E6 rozliczenia zapisu artykułu; przed merge wymagane kontrole dokładnego HEAD i autoryzacja.

## T02: odzyskanie rejestru pochodnego, 2026-12-03

[Partia 01](research/T02_RECOVERED_REGISTER_01.md): odzyskano arkusz audytu z 23 unikalnymi identyfikatorami pochodnymi TR01–TR23 (Python PASS). Zweryfikowano cztery nowe abstrakty, jeden zgodny tytuł bez kompletnego abstraktu i jeden rekord bez potwierdzenia tożsamości. Wszystkie decyzje otwarte; brak oryginalnego eksportu 577 i listy 101 brakujących abstraktów. Protokół i liczebności PRISMA bez zmian; T02 PARTIAL. Kontynuować kwalifikację pochodnego rejestru i rozliczenie pierwotnego korpusu; nie powtarzać odebranego pilotażu T03.


## Decyzja audytu 2026-12-13

Choose a reproducible fresh search as the primary recovery path for the systematic scoping review rather than reconstructing 101 unidentified historical abstracts or treating the 23-row derivative register as the sampling frame. Retain the frozen 2026-10-01 search strategy as the starting specification, preserving historical records; log any amendments before new screening, record database/query/date/filters/count/export/deduplication separately for each actual run. Search all six named databases where authorized; if coverage cannot be obtained, label the resulting synthesis as limited-scope, not a completed six-database systematic review. Preserve seed/derivative records as supplementary discovery and deduplicate them against fresh exports. Keep IC1-IC3: ordered adjustment after a perturbation may enter the taxonomy, but distinguish recovery with explicit reference/endpoint, trajectory without threshold, and adjustment only; exclude isolated resumption-lag contrasts from the primary taxonomy unless full text documents a temporal process. Code missing thresholds as not reported; two independent screeners and adjudication required for formal counts. Use PRISMA-ScR in addition to the existing PRISMA 2020 flow; no meta-analysis. No new searches or formal inclusion counts were executed by this decision.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł metodologiczny. Bramka wejściowa: T06; rozliczone przykłady, rzeczywiste wyniki i odtwarzalność benchmarku; nie deklarować ukończenia wcześniejszego przeglądu. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

## T02: odtworzenie strategii PubMed, 2026-12-24

[Projekt zapytania v0.2 i ograniczenia](research/T02_PUBMED_QUERY.md), commit 6069a6fa00ed43cac7084848e52b973a8f9ae7de, PR #203. Oryginalna pełna strategia UNAVAILABLE; projekt wymaga rejestracji modyfikacji przed selekcją. Liczebność UNAVAILABLE, eksport i deduplikacja NOT_RUN. Ręczne dopasowanie terminów nie jest walidacją wyszukiwarki. T02 PARTIAL; kryteria, protokół, formalne liczebności i zależności bez zmian. Następnie rozliczyć rejestr modyfikacji i dostęp do baz bez ponawiania identycznej nieskutecznej próby.

E1.5: [rejestr A01, projekty sześciu strategii i audyt terminologiczny](research/T02_PUBMED_QUERY.md), commit be7f72c0c6f7ada5523dfb98a81d1f08a38675bb, PR #203. Projekty 6/6, kontrola terminów 132/132, po dwa AND; nie jest to dowód pełnej równoważności logicznej ani walidacji parserów. Pełne kwerendy potwierdzone 0/6, liczebności UNAVAILABLE, formalna selekcja NOT_RUN. T02 PARTIAL; T03–T06 BLOCKED bez zmian. Rozliczyć CI dokładnego HEAD i zapis częściowy przed dalszą pracą; nie powtarzać nieskutecznych prób dostępu.

E1.7: [A02 i audyt projektów v0.3](research/T02_PUBMED_QUERY.md), commit 8fc4f9a7c4abc5fd76d3946bf279b88c26d6e0ea, PR #203. Przywrócono cognitive training i virtual reality; projekty 6/6, kontrola terminów 144/144, bloków 18/18, wystąpień 264. v0.2 zachowana historycznie. v0.3 DRAFT, parsery i rzeczywiste kwerendy NOT_RUN, liczebności UNAVAILABLE, selekcja formalna NOT_RUN. Wcześniejszy błąd ESearch bez niezależnego logu nie dowodzi niedostępności PubMed. T02 PARTIAL; T03–T06 BLOCKED. Rozliczyć aktualny CI i zakres PR przed integracją częściową; nie traktować projektu jako ukończonego wyszukiwania.

Kontrola 2026-12-24: [regresja struktury v0.3](research/T02_PUBMED_QUERY.md#regresja-tekstowa-v03-i-kontrola-identyfikatorów-2026-12-24) 5/5 testów offline PASS; 2/2 referencyjne pary DOI–PMID potwierdzone. Nie wykonano właściwych kwerend ani selekcji; T02 PARTIAL i dalsze blokady bez zmian.

Kontrola 2026-12-24: [przypadek graniczny IC3](research/T02_RECOVERED_REGISTER_01.md#uzupełniająca-kontrola-granicy-kryterium-ic3-2026-12-24), dotyczy rozróżnienia latencji pierwszego wyboru, dawki przerwy i przebiegu recovery. Historyczny CI 51493616190, oba joby 12/12 testów i PDF PASS. T02 PARTIAL, bez nowych formalnych liczebności/selekcji.

Kontrola 2026-12-24: [rzeczywisty parser NCBI ESearch](research/T02_PUBMED_QUERY.md#próba-ograniczona-do-kontroli-identyfikatorów-2026-12-24) potwierdził 2/2 wskazane rekordy po zastosowaniu v0.3 i ograniczenia UID. Brak formalnego korpusu, selekcji i liczebności. CI 51499854904 na wcześniejszym exact HEAD i merge: 12/12 testów i PDF PASS. T02 PARTIAL.

Kontrola 2026-12-24: [TR11, miara edit lag](research/T02_RECOVERED_REGISTER_01.md#tr11-odczyt-źródłowy-miary-następującej-po-wznowieniu-2026-12-24) rozlicza odniesienie bez przerwania, kolejny odstęp i poprawność; adjustment-only, kwalifikacja nadal PENDING. CI 51503503671 exact HEAD/merge 12/12 testów i PDF PASS. T02 PARTIAL.

**Odbiór zgodności z roadmapą (2026-12-24):** T02: doprecyzowanie TR11 ([rejestr](research/T02_RECOVERED_REGISTER_01.md)) zgodne z IC3; odniesienie grupowe 1669 vs 4072 ms nie wyznacza indywidualnego recovery. Nadal PARTIAL; następnie rzeczywisty eksport i niezależna kwalifikacja, bez zmiany liczebności PRISMA. [CI 51543161178](https://github.com/MatPomGit/arc-neuro/actions/runs/51543161178), HEAD `826dcf63653853608b257106d4361e12ff6a2c8e`: oba zadania HEAD/merge i kompilacja PDF PASS; dowód dotyczy rewizji przed aktualizacją roadmapy.


**T02, 2026-12-24, rzeczywiste wyszukiwanie rozpoznawcze:** [PubMed v0.3](research/T02_PUBMED_QUERY.md#wykonanie-rozpoznawcze-v03--2026-12-24-a02) ESearch HTTP 200; 16440 kandydatów, 3 rozłączne partie i [16440 unikalnych PMID](research/T02_PUBMED_V03_PMIDS.csv), 0 duplikatów, 4/4 ziaren. v0.2: 16158 (+282 w v0.3). Zapisano SHA-256 i daty odczytu. Jedna baza rozpoznawczo, pozostałych pięć NOT_VERIFIED; metadane/abstrakty i formalna niezależna kwalifikacja NOT_RUN. Następnie ocenić swoistość v0.3 na wcześniej określonej próbce i udokumentować ewentualną modyfikację przed formalną selekcją. T02 PARTIAL, T03–T06 BLOCKED; historyczne PRISMA i protokół bez zmian.

**T02, A03 (2026-12-24):** [diagnostyka NCBI](research/T02_PUBMED_QUERY.md#a03--diagnostyka-obciążenia-selekcją-2026-12-24), 9/9 odpowiedzi HTTP 200. Kandydat A03 wymaga dodatkowego terminu czasu jedynie przy ogólnych terminach recovery, 7439 rekordów vs 16440 w v0.3 (−54,75%), 9001 w dopełnieniu, 4/4 ziaren. Wykonano kontrolę liczebności, nie ocenę swoistości. V0.3 i pełny eksport pozostają zachowane; A03 DRAFT bez wyboru, następnie audyt losowych próbek obu warstw i rozliczenie dostępu do baz. T02 PARTIAL, T03–T06 BLOCKED, brak nowych formalnych liczebności.

## Decyzja metodologiczna i ścieżka niskokosztowa (2026-12-24)

**Wybór roboczy: artykuł metodologiczny, nie pełny przegląd zakresowy.** Rozważono (1) odtworzenie szerokiego przeglądu, (2) zawężony scoping review, (3) taksonomię definicji recovery i benchmark. Wybrano 3 jako najszybszy wariant: A03 nadal daje 7439 rekordów, a 4/4 kontroli nie potwierdza czułości. Wkład: jawne rozróżnienie pierwszego przekroczenia, utrzymanego progu, trajektorii i adjustment-only; przykłady źródłowe z celowej, jawnej selekcji i symulacja niezgodności miar przy szumie, dryfie i cenzorowaniu, bez powielania P10 (estymacja czasu) i S02 (schemat zdarzeń). Zachowano v0.3 i protokół przeglądu; datowana rewizja zakresu poniżej. Archiwalna alternatywa (DEFER): wąski scoping po audycie losowych próbek 50+50 A03/dopełnienia, niezależnej ocenie i rozliczeniu baz; poza bieżącym zakresem. Nie przedstawiać celowych przykładów jako PRISMA ani kompletnego przeglądu. Bez uczestników i opłat badawczych. [JBI](https://jbi-global-wiki.refined.site/download/attachments/355599504/JBI%20Manual%20for%20Evidence%20Synthesis%202024.pdf#page=169), [ADEMP](https://doi.org/10.1002/sim.8086).

**Rewizja zakresu 2026-12-24:** właściciel polecił dostosowanie artykułu do wybranego kierunku. Aktywne są T02–T06 w tabeli powyżej; wcześniejsze kryteria selekcji, eksporty v0.3/A03 i protokół nadal jako historia niewykonanego przeglądu. Zaktualizowano manuskrypt, study i datowaną adnotację protokołu. Benchmark NOT_RUN; nie zmienia statusów naukowych ani zgód. Koszt publikacji sprawdzić w PUB1.
