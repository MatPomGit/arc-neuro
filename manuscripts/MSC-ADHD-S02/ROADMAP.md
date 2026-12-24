# ROADMAP — MSC-ADHD-S02 — Reprodukowany schemat zdarzeń recovery i deterministyczny replay

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: [plan programu](../../ROADMAP.md#adhd) Przed realizacją odczytaj aktualny protokół, Issues i dowody; nie duplikuj istniejących prac. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-S02 | Macierz dowodów i GO/NO-GO | brak | COMPLETED |
| T02 | Zdefiniować schemat zdarzeń recovery, zegar monotoniczny i semantykę braków. | Jawne definicje i kryteria, zapisane w protokole | T01 GO | COMPLETED |
| T03 | Zaimplementować deterministyczny replay i walidator schematu z testami regresji. | Reprodukowalna procedura, źródła lub kod Python i testy | T02 | COMPLETED |
| T04 | Testować duplikaty, zmianę kolejności, utratę zdarzeń i błędne timestampy. | Raport i dowody, wymagane zgody jeśli dotyczy | T03 | COMPLETED |
| T05 | Udokumentować wersjonowanie, odtwarzalność i granicę między testem syntetycznym a walidacją pomiaru. | Wyniki, niepewność i ograniczenia | T04 | IN_PROGRESS |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T05, powiązanie twierdzeń z wynikami i odbiór pozostałych bramek. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01. Macierz dowodów i decyzja (2026-12-03)

Rewizja audytu źródeł ARC: `cf58f834f1b6df32a973997a5668265eea562bb4`. Odczyt GitHub: PR [#113](https://github.com/MatPomGit/arc-neuro/pull/113), otwarty. Poniższe dowody dotyczą obecności i zgodności źródeł, nie wykonania testów.

| Obszar | Dowód | Ocena |
| --- | --- | --- |
| Schemat recovery i kolejki | [lib-events @ 7863355](https://github.com/MatPomGit/lib-events/tree/786335535e7362626505e3dfe3a498d9ffd629ad/migration/arc-adhd); identyczne bloby schematów: `0a7ee0a3c7e8db771d64c2aa188692fbe0f6c751`, `bcd8f39cb0261be8e671ab68da52e77d1305ef5d` | zgodność źródeł |
| Walidator, kolejka i przykłady | lib-events, migration/arc-adhd/{scripts,tests,examples} | źródła obecne; NOT_RUN |
| Replay | [lib-adapt @ f35f592](https://github.com/MatPomGit/lib-adapt/tree/f35f59264a1ebadb63d6b699d3fe86c5e4476225/migration/arc-adhd); skrypt, przypadki i testy obecne | konfiguracja domyślna nieobecna; użyć przypiętej konfiguracji ARC |
| Aplikacja | [app-regulation-mobile @ 4023bec](https://github.com/MatPomGit/app-regulation-mobile/tree/4023becd6dac1ea7c0a5413c25f171266f1c22fb) | źródła istnieją; integracja niepotwierdzona |
| Korpus i raport | conformance/manifest.yaml; generator i test specyficzności diagnostyk nieodnalezione w sprawdzonych drzewach | odtworzenie w T03, bez deklaracji wyniku |
| Odrębność | P01: proces regulacji; P09: zgodność między urządzeniami; P10: cenzorowanie; R01: przegląd miar; S02: zgodność kontraktu i odtwarzalność decyzji | odrębność wewnątrz katalogu; nowość zewnętrzna niepotwierdzona |
| Dostęp i wykonanie | historyczne źródło niedostępne (HTTP 404); audit-live UNAVAILABLE; testy NOT_RUN | ograniczenie jawne |

Decyzja T01: GO dla dokumentacji i syntetycznych testów offline, bez badań z uczestnikami, walidacji klinicznej i publikacji. Odbiór merytoryczny E5: PASS dla kryterium macierzy dowodów i decyzji GO, na podstawie odczytu dokumentacji w rewizji `da952731ae1362f8a05ca4f73e2d86c8d07584b3`. CI i integracja pozostają odrębnymi bramkami; nie wykonano testów metodologicznych. T02 może rozpocząć się w tym samym PR. Procedura reprodukcji: [METHOD_VALIDATION_CHECKLIST.md](METHOD_VALIDATION_CHECKLIST.md).

## T02. Dowód realizacji dokumentacyjnej (2026-12-03)

[study.md](study.md#t02-protokół-zgodności-zdarzeń-i-sekwencji) zawiera definicje czasu, stanów końcowych i niezmienniki I01–I08; [study.yaml](study.yaml) zachowuje kryteria 3/7/7 i odrębne testy sekwencji. Schematy pozostają bez zmian. Rewizja bazowa: `45ee8007c0eb25ea221d4ed72e723992308e223b`. Odbiór E5: PASS dla jawnych definicji i kryteriów w protokole, odczyt rewizji `84233256705ce1059443b2c02a3c28aef74bc3b8`; identyczne bloby obu schematów; zgodność study.md i study.yaml. CI tej rewizji w toku w chwili odczytu, integracja odrębna. Wykonanie testów NOT_RUN; T03–T04 obejmują brakujący harness i testy sekwencji. Bez zmiany stanu naukowego i zgód.

## T03. Implementacja integracyjna (2026-12-03)

[analysis/conformance.py](analysis/conformance.py), [analysis/replay.py](analysis/replay.py), [conformance/expectations.json](conformance/expectations.json) oraz testy lokalne odtwarzają korpus i wywołują przypięte źródła bez kopiowania bibliotek. Rewizja bazowa: `4f1dbdb843556c0e9598d68404a1e12bf234df88`. Oczekiwania diagnostyczne ustalono z inspekcji kodu przed wykonaniem. Kontrola pełnej sekwencji kwalifikuje koperty, nie rekonstruuje całej logiki aplikacji; replay dotyczy referencyjnych decyzji. Testy NOT_RUN, odbiór otwarty. T04 obejmuje perturbacje sekwencji. Bez danych uczestników.

T03 E4 CI integration: existing arc-contract-tests.yml HEAD/merge matrix uses clean pinned public dependency checkouts in runner temporary storage; compares two independent process outputs and exposes synthetic reports in CI logs, then runs the existing manuscript unittest discovery. No separate workflow or privileged runner. Base `5f43546cf0ea922a121c9c6bc1c6dacc4dadefa8`; execution was pending at implementation; subsequent evidence below.

### T03. Odbiór techniczny (2026-12-03)

PASS dla kryterium T03 na podstawie [CI 47110148554, job 144266442445](https://github.com/MatPomGit/arc-neuro/actions/runs/47110148554/job/144266442445), zakończonego sukcesem na ARC `0f233e6c86fc40b7ca2685b80d4e49c821415030` (potwierdzony checkout w logu). Przypięte zależności zgodne z T01. Odczytane JSON/CSV: 3/3 referencje przyjęte, 7/7 mutacji odrzuconych, 7/7 diagnostyk zgodnych z oczekiwaniami; 9/9 decyzji kontrolera zgodnych z referencją. Dwa odrębne procesy generowania korpusu oraz replay: porównania `cmp` wszystkich trzech plików zakończone sukcesem. Trzy lokalne testy S02 (`test_exact_corpus_and_diagnostics`, `test_bounded_session`, `test_reference`) PASS. Weryfikacja na roboczym HEAD `0c3c627e3b024745798e19774cf8d8a042a3f5ba`: identyczne bloby obu skryptów analizy, obu testów, oczekiwań, konfiguracji kontrolera, obu schematów i workflow; wcześniejszy wynik pozostaje dowodem dla niezmienionego zakresu, nie zastępuje CI nowego HEAD. Wyniki syntetyczne, determinizm wewnątrz jednej implementacji; brak walidacji pomiaru, pełnego replay aplikacji i dowodu interoperacyjności. T04 wymaga osobnego sprawdzenia perturbacji sekwencji I01–I08; pełny pakiet publikacyjny i niezależny odbiór pozostałych bramek checklisty nie są rozliczone. Bez zmiany statusu naukowego ani zgód.


## T04. Dowód syntetycznych perturbacji (2026-12-24)

[Raport T04](conformance/T04_REPORT.md) rozlicza dziewięć uprzednio określonych przypadków: 3/3 akceptacje i 6/6 odrzuceń z właściwą diagnostyką (oddzielnie od korpusu T03). Odczyt logów CI [51480222106](https://github.com/MatPomGit/arc-neuro/actions/runs/51480222106): HEAD `ffa4c654091620615c925d416583331303d54a33` i merge `60da7e0924ccfd2dc061a1298f0271f11f632015`, Python 3.12.3, oba zadania success; wszystkie 4 metody unittest S02, w tym test perturbacji z dziewięcioma asercjami przypadków, `ok`. Blob testu `8872980b6ecfcd8d2bfea2135705639381605778`. To odbiór syntetycznego kryterium, nie pełne odtworzenie aplikacji. T04 zakończono po niezależnym odczycie powtórnego CI i ocenie raportu, zgodnie z poniższym wpisem. Bez zmian schematów, bibliotek, statusu naukowego ani zgód.

## T04 odbiór / T05: wyniki w manuskrypcie

[CI 51493234356](https://github.com/MatPomGit/arc-neuro/actions/runs/51493234356): logi 159133914726 (HEAD 064d5fa0635636e13a91c4c0c57d2f9b1bbe6239) i 159133915222 (merge 8c6e092bdb4d42d65c0608e31d5d24f7fb3d612a) potwierdzają ponownie 4/4 testy S02, 3/3 referencje, 7/7 odrzuceń i diagnostyk, 9/9 decyzji oraz porównania dwóch procesów. T04 COMPLETED syntetycznie; [sekcja walidacji](sections/04_replay_validation.tex) zawiera wyniki i granice dowodu. T05 IN_PROGRESS: [dowód kolejki 7/7](METHOD_VALIDATION_CHECKLIST.md#t05-synthetic-queue-record-evidence-2026-12-24), niezależny test rekordów z przypiętych blobów, bez transportu sieciowego; dalsze bramki artefaktów i walidacji pozostają otwarte. CI 51503532603: PDF/sekwencje PASS. Lokalny test driftu tabeli 3/3 (41/41 pól, 32 wymagane), [dowód](METHOD_VALIDATION_CHECKLIST.md#t05-descriptive-schema-table-drift-check-2026-12-24); nowy CI wymagany. T06 BLOCKED. Bez zmian statusu naukowego ani zgód.

## Ścieżka publikacyjna do zgłoszenia

**Zakres:** reprodukowalna metoda informatyczna. Bramka wejściowa: T06; kanoniczne zdarzenia, deterministyczne replay i kontrakt czasu; nie wnioskować o skuteczności klinicznej. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

## T05: niezależny komparator reguł i walidacja warstw (2026-12-24)

[Dowód i ograniczenia](METHOD_VALIDATION_CHECKLIST.md#t05-independent-finite-domain-and-validator-layer-comparison-2026-12-24). Python 3.12.16, exact bloby, wirtualne I/O: 28/28 testów walidatora (w tym NaN/Inf), 6/6 replay, 7/7 kolejki i 3/3 tabeli PASS. Niezależny Draft 2020-12: 3/3 referencje przyjęte, 3/7 mutacji odrzuconych strukturalnie, 4 pozostałe wymagają walidacji semantycznej; 7/7 odrzucono z oczekiwaną diagnostyką. Nowy test [replay](tests/test_replay.py): 2880/2880 decyzji na całej dyskretnej dziedzinie przypiętej konfiguracji; 4/4 metod lokalnych PASS. [Sekcję walidacji](sections/04_replay_validation.tex) uzgodniono z faktycznym kodem i wynikami. Nie zmieniono reguł, schematów ani statusu. T05 IN_PROGRESS; exact CI nowej rewizji, końcowa archiwizacja dowodów, konfrontacja z literaturą i odbiór pakietu nadal wymagane. T06 BLOCKED.

## Decyzja metodologiczna i ścieżka niskokosztowa (2026-12-24)

**Wybór: artykuł metody informatycznej z syntetycznym benchmarkiem zgodności.** Zakres: kontrakt recovery, zegara i deterministycznego replay; bez rekrutacji i pełnej integracji gier. Wykorzystać 2880/2880 decyzji oraz walidację strukturalną/semantyczną; nie powtarzać zaliczonych testów. W manuskrypcie wykonano porównanie mapowania 3 referencji i 7 mutacji na poziomie specyfikacji; bez adaptera ani testu LRS. Następnie rzeczywisty clean checkout przypiętego kodu, odtworzenie CLI, wersji i SHA wyników, końcowa tabela twierdzenie→dowód. Porównanie zakresu z publicznym [xAPI](https://standards.ieee.org/ieee/39274-1-1/12268/) oraz [profilem xAPI-SG](https://github.com/e-ucm/xapi-seriousgames/blob/master/xAPI%20Profile.md): pozwala zachować semantykę przez rozszerzenia; semantyka missing/invalid/censored, niezmienniki, replay. Minimalny drugi syntetyczny generator tylko jeżeli brak demonstracji przenośności. Nie deklarować pomiarowej ani klinicznej walidacji lub pełnej interoperacyjności. Najwyższy priorytet redakcji, bez aparatury i rekrutacji; T05/T06 i odbiór naukowy nadal wymagane.

Statusy i zgody bez zmian; koszt publikacji sprawdzić w PUB1.

24.12: recenzja #231: kwalifikacja kopert odrzuca dodatkowe start/end po deduplikacji; nowy test obejmuje oba błędy i identyczną dostawę granic. Nie dopisywać tych przypadków do historycznej dziewiątki. Rozdzielono walidator korpusu, kwalifikację sekwencji i replay decyzji; tabela xAPI jest mapowaniem projektu, nie adapterem. T05 IN_PROGRESS, T06 BLOCKED; exact CI i clean package nadal wymagane.
