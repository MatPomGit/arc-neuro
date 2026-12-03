# ROADMAP — MSC-ADHD-R01 — Przegląd czasowych miar powrotu do regulacji

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: niniejszy plan, [plan programu](../../ROADMAP.md#adhd) Przed realizacją odczytaj aktualny protokół, Issues i dowody; nie duplikuj istniejących prac. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-R01 | Macierz dowodów i GO/NO-GO | brak | GO |
| T02 | Odzyskać brakujące abstrakty i metadane; niezależnie ponownie ocenić kwalifikację badań przerwania i regulacji. | Jawne definicje i kryteria, zapisane w protokole | T01 GO | PARTIAL |
| T03 | Zbudować macierz definicji początku, końca i cenzorowania recovery; rozdzielić wyniki empiryczne od metod. | Reprodukowalna procedura, źródła lub kod Python i testy | T02 | BLOCKED |
| T04 | Rozszerzyć syntetyczny benchmark dryfu, szumu, braków i cenzorowania; raportować mianowniki, bias i pokrycie. | Raport i dowody, wymagane zgody jeśli dotyczy | T03 | BLOCKED |
| T05 | Uzgodnić rozbieżności selekcji i zaktualizować diagram przepływu; nie fabrykować abstraktów. | Wyniki, niepewność i ograniczenia | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: kontynuacja T02 po odzyskaniu korpusu; dopuszczalny pilotaż metodologiczny T03 na czterech rozliczonych rekordach, bez odbioru pełnego T03 ani odblokowania T04–T06. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Kryteria szczegółowe zachowane w konsolidacji

- independent eligibility rescreening: Preserve source record identities and provenance, independently screen excluded interruption studies, reconcile disagreements and update eligibility flow without automatically changing inclusion counts.
- recovery benchmark robustness: Extend synthetic recovery benchmark with varied drift, noise, missingness and censoring; report denominators, bias and sensitivity, distinguish synthetic from empirical validation.
- missing abstract recovery: Recover bibliographic metadata and abstracts for records with incomplete evidence, independently adjudicate eligibility and document unresolved records without fabricating abstracts.

Stan: NOT_VERIFIED do czasu weryfikacji dowodów w odpowiednich etapach. Nie jest to dodatkowa kolejka.

## T01: audyt E1, 2026-12-03

Źródła odczytane z HEAD 58270b6770a36b6a2c19707a930397d44e3f096e, PR #113. Ocena dokumentacyjna, nie zakończony przegląd.

| Dowód | Ocena | Wniosek |
| --- | --- | --- |
| review_protocol.yaml, study.yaml | PASS | Pytanie, trzy warunki kwalifikacji, sześć baz, taksonomia i synteza narracyjna. Zamrożenie pierwszego wyszukiwania, nie całego protokołu. |
| sections/02_methods.tex, sections/04_results.tex | PARTIAL | Deklarowany eksport 577 rekordów, 26 kandydatów i 23 automatycznie wybrane bez pełnych tekstów; nie są to zweryfikowane liczby PRISMA. |
| sections/01_introduction.tex, sections/03_taxonomy.tex | PASS dokumentacyjne | Rozróżnienie reakcji i recovery, reguły końca oraz stabilności. Przykłady nie są dowodem kwalifikacji. |
| research/r01_scispace_2026-10-28/README.md, prisma/README.md, research/deviation_log.yaml | UNAVAILABLE | Odczyty tych ścieżek zwróciły 404; nie przesądza to o braku całego katalogu. Odzyskać inwentarz i rzeczywiste pliki przed walidacją selekcji. |
| P01, P08, P09, R02: study.md lub study.yaml | PASS dokumentacyjne | R01 mapuje operacjonalizacje, a nie skuteczność, transfer, zgodność urządzeń lub jakość EEG. P04 niedostępny; odrębność od całej literatury niepotwierdzona. |
| audit-live | UNAVAILABLE | Nie wykonano skryptu; brak dowodu kwalifikacji zewnętrznych źródeł. |

Decyzja robocza GO dla odzyskania źródeł i ponownej selekcji w T02 po odbiorze T01. Nie oznacza gotowości publikacyjnej. Przed odbiorem zweryfikować rzeczywiste pliki audytu, dostęp do baz i zakres nowości; rozbieżność opisu zamrożenia oraz raportowanie PRISMA-ScR rozliczyć bez niejawnej zmiany kryteriów kwalifikacji. Nie zmieniono statusów zadań przed odbiorem E5.

### E2: inwentarz dowodów, 2026-12-03

Na HEAD ebe61fa44c19ce74e6f9ff5784b99360a91c9cc2 oraz historycznym fe43fd9050995c0ca441392b437d5b5d4c82aef6 odczytano kompletne drzewa Git (truncated=false). Brak ścieżek audytu SciSpace i deviation_log; obecny figures/prisma_flow_preliminary.svg. W search_log.yaml lista searches jest pusta; extraction_schema.csv ma wyłącznie nagłówek. search_sensitivity_set.yaml zawiera dwa ziarna (DOI 10.3389/fnhum.2014.01072 i 10.1186/s41235-023-00512-y); ich obecność nie dowodzi czułości wyszukiwania. Diagram deklaruje 101 brakujących abstraktów w 551 automatycznych wykluczeniach oraz dwa przypadki Altmann z wcześniejszą inspekcją pełnego tekstu, bez niezależnej decyzji; nie potwierdzono tych deklaracji przez ponowne przeliczenie CSV. Arytmetyka 551+26=577 i 23+3=26 jest spójna, lecz nie waliduje proweniencji ani selekcji. Oryginalny plik wskazany w SVG: agent-artifacts-zip_cognitive(1).zip; odzyskanie wymaga potwierdzenia źródła i praw. Nie importować automatycznie cudzych pełnych tekstów. GO dokumentacyjne dla odzyskania materiału lub odtworzenia wyszukiwań; NO-GO dla raportowania formalnych liczebności włączenia. T01 nadal oczekuje odbioru; nie zmieniono zamrożonych kryteriów.

### E4: korekta dokumentacji, 2026-12-03

W sections/02_methods.tex skorygowano zakres zamrożenia (pierwsze wyszukiwanie), a historyczne liczby i niedostępność plików audytu opisano jawnie. Odczyt kontrolny potwierdził niezmienione review_protocol.yaml i study.yaml. Zmiany w Methods: 130fb4bc1f6ccdfde0c34a89d40e11b79b97a344; CHANGELOG zaktualizowany. Kompilacja, walidatory i audit-live nie zostały wykonane lokalnie. Odbiór E5 wymaga kontroli aktualnej rewizji; PRISMA-ScR pozostaje do rozliczenia w redakcji bez zmiany reguł kwalifikacji. Nie uznano historycznej selekcji za wyniki.

### E5: odbiór T01, 2026-12-03

Na HEAD 2f735508419b7e9318938212147c558665683a55 potwierdzono macierz dowodów, korektę Methods i niezmienność obu plików protokołu. Kryterium T01 spełnione dokumentacyjnie: GO warunkowe dla odzyskania źródeł w T02, nie dla publikacji lub zatwierdzenia historycznych liczebności. Archiwum pozostaje UNAVAILABLE; odtworzenie wyszukiwania nie może udawać odzyskania tych samych rekordów. CI #792 in_progress na sprawdzonym HEAD; nowy commit wymaga własnego wyniku CI przed merge. Audit-live UNAVAILABLE, kompilacja lokalna NOT_RUN. T02 gotowe do pracy źródłowej; nie odblokowano T03–T06.

## T02: E1, 2026-12-03

[Audyt czterech rekordów DOI](research/T02_SOURCE_AUDIT.md): metadane i dowody abstraktowe dostępne, dwa rekordy kandydackie i dwa graniczne. Nie odzyskano pierwotnego eksportu ani identyfikatorów wierszy. Celowana kwerenda nie stanowi formalnej selekcji; T02 pozostaje otwarte do oceny pełnych tekstów i rozliczenia braków.

E2: [ponowna kwalifikacja](research/T02_SOURCE_AUDIT.md) daje 3 robocze INCLUDE i 1 PENDING; nie są to liczebności PRISMA. Skorygowano interpretację dynamiki PES i odnotowano rok Soshi 2015 według wydawcy. Pierwotne identyfikatory brakujących abstraktów UNAVAILABLE. T02 nadal otwarte.

E3: [pełnotekstowe rozstrzygnięcie Altmann 2014](research/T02_SOURCE_AUDIT.md), 4 robocze INCLUDE, bez formalnej selekcji PRISMA. Pierwotny eksport UNAVAILABLE; indywidualne reguły czasu stabilizacji nieustalone. T02 oczekuje kontroli i odbioru.

E4: [kontrola spójności i granice odbioru](research/T02_SOURCE_AUDIT.md). Cztery rekordy pilotażowe rozliczone; historyczne braki UNAVAILABLE. Nie zmieniono protokołu, formalnych liczebności ani zależności roadmapy. Pełny odbiór T02 nadal otwarty.

E5: odbiór PARTIAL na HEAD 3891f00e1e5f00fd8ff714dae7e5b87e9003a364. Cztery rekordy z jawną kwalifikacją pilotażową; protokół niezmieniony. Brak korpusu źródłowego i podwójnej selekcji uniemożliwia pełny odbiór T02. CI #798 in_progress na tej rewizji, audit-live UNAVAILABLE. Zależność T03 od T02 pozostaje: dozwolone wyłącznie przygotowanie i sprawdzenie procedury ekstrakcji na dostępnych rekordach (bez końcowej syntezy i bez zmiany statusu BLOCKED). T02 wznowić po odzyskaniu identyfikatorów lub odtworzeniu udokumentowanej kwerendy; brakujące rekordy nie są wykluczeniami. Nowy commit wymaga CI przed merge.

## T03: pilotaż E1, 2026-12-03

[Procedura i macierz](research/T03_PILOT.md): cztery rekordy, 28 pól istniejącego schematu. Rozdzielono trajektorie od adjustment i nieustalone reguły końca. Pełne T03 pozostaje BLOCKED; testy Python w E2.

E2: [walidacja pilotażu](research/T03_PILOT.md), 6/6 testów Python na kopiach zgodnych z SHA blob, test zapisany w repozytorium. Pełne T03 BLOCKED; CI i ponowna kontrola źródeł niepotwierdzone.
