# T02: odtworzona strategia PubMed v0.2

2026-12-24. Protokół blob b754c0022ae12f16d1c46f83994a9016d8ddddc0. Oryginalna pełna strategia z 2026-10-01 UNAVAILABLE. Poniższe zapytanie jest projektem odtworzenia, nie oryginałem. Rozszerzenie terminów task/paradigm i adjustment ma ograniczyć pomijanie eksperymentów bez jawnej wzmianki o technologii. Kryteria kwalifikacji bez zmian.

```text
(digital[tiab] OR computer*[tiab] OR game*[tiab] OR task*[tiab] OR multitask*[tiab] OR "go/no-go"[tiab] OR paradigm*[tiab]) AND (perturbation*[tiab] OR interrupt*[tiab] OR error*[tiab] OR stress*[tiab] OR challenge*[tiab]) AND (recover*[tiab] OR stabiliz*[tiab] OR stabilis*[tiab] OR resumption[tiab] OR "return to baseline"[tiab] OR "post-error"[tiab] OR "post-interruption"[tiab] OR postinterruption[tiab] OR "sequence errors"[tiab] OR adjustment*[tiab])
```

Bez dodatkowych filtrów. Próba ESearch (db=pubmed, retmode=json, retmax=0) zakończyła się błędem warstwy dostępu Internal Error; liczebność UNAVAILABLE, eksport NOT_RUN, deduplikacja NOT_RUN. Nie jest to ukończone wyszukiwanie. Referencyjne PMID: 18229478, 23294345, 25674058, 37864085 (T02_SOURCE_AUDIT.md). Wcześniejsza ręczna kontrola terminologiczna wymaga potwierdzenia rzeczywistym zapytaniem; nie stanowi estymacji czułości. T02 PARTIAL, formalne liczebności PRISMA bez zmian. Przed selekcją zarejestrować modyfikację strategii i rzeczywiste wykonanie kwerendy.

## Rejestr modyfikacji A01 — 2026-12-24

Status: projekt odtworzonej strategii przed formalną selekcją; wykonanie kwerendy niepotwierdzone. Punkt odniesienia: zamrożona specyfikacja 2026-10-01 (pełny oryginalny ciąg niedostępny). Zmiana względem roboczej v0.1: rozszerzenie bloku zadania o task*, multitask*, paradigm*, go/no-go oraz bloku recovery o resumption, post-error, postinterruption, sequence errors i adjustment*. Uzasadnienie: ograniczenie ryzyka pominięcia badań opisujących paradygmat bez jawnego terminu cyfrowego. Szersze terminy mogą obniżyć swoistość; kwalifikacja nadal według IC1–IC3. Cztery celowo dobrane rekordy służą wyłącznie kontroli pilotażowej, nie niezależnej estymacji czułości. Brak zmian populacji, kryteriów, baz i formalnych liczebności. Przed selekcją utrwalić rzeczywiste zapytanie, datę, filtry, liczebność, eksport i deduplikację osobno dla każdej bazy. Brak dostępu do bazy oznaczyć jako ograniczenie pokrycia, nie zero wyników. T02 PARTIAL.

## Pokrycie baz przed wykonaniem rozpoznawczym — 2026-12-24

| Baza | Stan kwerendy | Liczebność | Eksport |
| --- | --- | --- | --- |
| PubMed | UNAVAILABLE (wcześniej raportowany błąd ESearch) | UNAVAILABLE | NOT_RUN |
| PsycINFO | NOT_VERIFIED | UNAVAILABLE | NOT_RUN |
| Scopus | NOT_VERIFIED | UNAVAILABLE | NOT_RUN |
| Web of Science | NOT_VERIFIED | UNAVAILABLE | NOT_RUN |
| IEEE Xplore | NOT_VERIFIED | UNAVAILABLE | NOT_RUN |
| ACM Digital Library | NOT_VERIFIED | UNAVAILABLE | NOT_RUN |

Inwentaryzacja dostępnych narzędzi nie wykazała dedykowanych konektorów wyszukiwania tych sześciu baz. Dostęp przez inne autoryzowane interfejsy pozostaje niezweryfikowany. SciSpace i Europe PMC mogą służyć pomocniczemu odkrywaniu rekordów, nie jako dowód wykonania kwerendy w konkretnej bazie. Nie wykonano nowych kwerend bazowych w tym etapie. Nie interpretować braków jako zera; T02 PARTIAL, formalna selekcja NOT_RUN. Następny krok: przygotować składnię dla kolejnej bazy i rozliczyć możliwość autoryzowanego eksportu bez kosztów.

## PsycINFO — projekt translacji EBSCOhost, 2026-12-24

Wybrano roboczo składnię EBSCOhost (TI/AB); rzeczywisty dostawca dostępu instytucjonalnego niepotwierdzony. Nie jest to składnia uniwersalna dla PsycINFO. Zachowano wszystkie terminy v0.2, trzy bloki AND, bez dodatkowych filtrów.

```text
(TI (digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm*) OR AB (digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm*))
AND
(TI (perturbation* OR interrupt* OR error* OR stress* OR challenge*) OR AB (perturbation* OR interrupt* OR error* OR stress* OR challenge*))
AND
(TI (recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*) OR AB (recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*))
```

Status: DRAFT, wykonanie NOT_RUN, walidacja parsera i rekordów referencyjnych NOT_RUN. Różnice tokenizacji, fraz, wildcardów i indeksowania wymagają sprawdzenia w rzeczywistym interfejsie; równoważność logiczna nie oznacza identycznej czułości. Dostęp i eksport bez kosztów NOT_VERIFIED. Nie kupować dostępu. T02 PARTIAL. Następna translacja: Scopus TITLE-ABS (bez KEY, aby zachować zakres pól projektu).

## Scopus — projekt translacji, 2026-12-24

Zastosowano osobne pola TITLE i ABS zamiast TITLE-ABS-KEY, aby nie rozszerzać wyszukiwania o słowa kluczowe. Zachowano wszystkie terminy v0.2, trzy bloki AND, bez dodatkowych filtrów.

```text
(TITLE(digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm*) OR ABS(digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm*))
AND
(TITLE(perturbation* OR interrupt* OR error* OR stress* OR challenge*) OR ABS(perturbation* OR interrupt* OR error* OR stress* OR challenge*))
AND
(TITLE(recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*) OR ABS(recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*))
```

Status DRAFT; parser, dopasowanie rekordów referencyjnych, wykonanie i eksport NOT_RUN. Dostęp instytucjonalny NOT_VERIFIED. Różnice indeksowania i interpretacji fraz oraz wildcardów wymagają walidacji w rzeczywistym interfejsie. Nie jest to dowód pokrycia Scopus. T02 PARTIAL. Następna translacja: Web of Science, pola TI i AB.

## Web of Science — projekt translacji, 2026-12-24

Roboczo przyjęto Advanced Search w Core Collection, pola TI i AB zamiast TS (które obejmuje dodatkowe pola). Zakres indeksów i dostęp instytucjonalny NOT_VERIFIED. Zachowano wszystkie terminy v0.2, trzy bloki AND, bez dodatkowych filtrów.

```text
(TI=(digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm*) OR AB=(digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm*))
AND
(TI=(perturbation* OR interrupt* OR error* OR stress* OR challenge*) OR AB=(perturbation* OR interrupt* OR error* OR stress* OR challenge*))
AND
(TI=(recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*) OR AB=(recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*))
```

Status DRAFT; parser, dopasowanie rekordów referencyjnych, wykonanie i eksport NOT_RUN. Różnice indeksowania, lematyzacji, fraz i wildcardów wymagają walidacji w rzeczywistym interfejsie. Nie jest to dowód pokrycia Web of Science. T02 PARTIAL. Następna translacja: IEEE Xplore.

## IEEE Xplore — projekt translacji, 2026-12-24

Roboczy projekt Command Search: pola Document Title i Abstract, bez dodatkowych filtrów. Zachowano wszystkie 22 terminy v0.2 (7+5+10), trzy bloki AND. Każdy termin występuje w obu polach.

```text
("Document Title":digital OR "Abstract":digital OR "Document Title":computer* OR "Abstract":computer* OR "Document Title":game* OR "Abstract":game* OR "Document Title":task* OR "Abstract":task* OR "Document Title":multitask* OR "Abstract":multitask* OR "Document Title":"go/no-go" OR "Abstract":"go/no-go" OR "Document Title":paradigm* OR "Abstract":paradigm*)
AND
("Document Title":perturbation* OR "Abstract":perturbation* OR "Document Title":interrupt* OR "Abstract":interrupt* OR "Document Title":error* OR "Abstract":error* OR "Document Title":stress* OR "Abstract":stress* OR "Document Title":challenge* OR "Abstract":challenge*)
AND
("Document Title":recover* OR "Abstract":recover* OR "Document Title":stabiliz* OR "Abstract":stabiliz* OR "Document Title":stabilis* OR "Abstract":stabilis* OR "Document Title":resumption OR "Abstract":resumption OR "Document Title":"return to baseline" OR "Abstract":"return to baseline" OR "Document Title":"post-error" OR "Abstract":"post-error" OR "Document Title":"post-interruption" OR "Abstract":"post-interruption" OR "Document Title":postinterruption OR "Abstract":postinterruption OR "Document Title":"sequence errors" OR "Abstract":"sequence errors" OR "Document Title":adjustment* OR "Abstract":adjustment*)
```

Status DRAFT; parser, limity długości i liczby operatorów/wildcardów, dopasowanie rekordów, wykonanie i eksport NOT_RUN. Dostęp NOT_VERIFIED. Jeśli interfejs odrzuci pełne zapytanie z powodu limitów, rozważyć rozłączne partie logiczne z sumą zbiorów i deduplikacją; nie usuwać terminów bez rejestru modyfikacji. Nie jest to dowód pokrycia IEEE Xplore. T02 PARTIAL. Następna translacja: ACM Digital Library.

## ACM Digital Library — projekt translacji, 2026-12-24

Robocza reprezentacja pól Title i Abstract w Advanced Search; poniższa notacja jest projektem logicznym do odwzorowania w formularzu, nie potwierdzoną składnią parsera ACM. Zachowano 22 terminy (7+5+10), trzy bloki AND, bez dodatkowych filtrów.

```text
([Title: (digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm*)] OR [Abstract: (digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm*)])
AND
([Title: (perturbation* OR interrupt* OR error* OR stress* OR challenge*)] OR [Abstract: (perturbation* OR interrupt* OR error* OR stress* OR challenge*)])
AND
([Title: (recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*)] OR [Abstract: (recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*)])
```

Zakres kolekcji ACM DL versus ACM Guide to Computing Literature wymaga jawnego rozstrzygnięcia zgodnie z protokołem przed wykonaniem. Parser, wildcardy, frazy, dostęp, wykonanie, liczebność i eksport niezweryfikowane. Nie jest to dowód pokrycia ACM. Przygotowano projekty dla 6/6 baz, pełne wykonanie potwierdzone dla 0/6. T02 PARTIAL. Następny krok: kontrola zgodności wszystkich translacji i rozliczenie zapisu, bez powtarzania nieskutecznych prób dostępu.

## Audyt translacji E1.5 — 2026-12-24

Kontrola tekstowa sześciu zapisanych bloków kodu na HEAD 6bf09bed9b3ab5424ef01e46b9a45affb4e01280: normalizacja oznaczeń pól i nawiasów, rozdzielenie operatorów AND/OR, porównanie terminów z PubMed v0.2. Wynik (kolejność: PubMed, PsycINFO, Scopus, WoS, IEEE, ACM):

```json
[
  {
    "terms": 22,
    "missing": [],
    "extra": [],
    "and": 2
  },
  {
    "terms": 44,
    "missing": [],
    "extra": [],
    "and": 2
  },
  {
    "terms": 44,
    "missing": [],
    "extra": [],
    "and": 2
  },
  {
    "terms": 44,
    "missing": [],
    "extra": [],
    "and": 2
  },
  {
    "terms": 44,
    "missing": [],
    "extra": [],
    "and": 2
  },
  {
    "terms": 44,
    "missing": [],
    "extra": [],
    "and": 2
  }
]
```

Kontrola dotyczy terminów i liczby operatorów AND, nie pełnej równoważności parserów ani wyników. PubMed tiab może obejmować również słowa kluczowe autorów, więc mapowanie wyłącznie tytułu i abstraktu nie gwarantuje identycznego zakresu indeksowania. Projekty wymagają walidacji w rzeczywistych interfejsach. Brak pełnych kwerend i formalnej selekcji; T02 PARTIAL. Następnie rozliczyć roadmapę i CI istniejącego PR.

## A01 — uzupełnienie E1.6 (2026-12-24)

Wcześniejszy opis A01 nie rozróżniał dodania, zastąpienia i usunięcia terminów. Na podstawie roboczego opisu v0.1 (pełny ciąg i jego blob UNAVAILABLE), v0.2 dodaje task*, multitask*, paradigm*, go/no-go, sequence errors, adjustment* oraz wariant postinterruption. Computerized/computerised i computer-based zastępuje szersze computer*; stressor* zastępuje stress*; resumption lag zastępuje resumption; post-error slowing zastępuje post-error. Jawne frazy cognitive training i virtual reality nie występują w v0.2; nie zakładać, że pozostałe terminy gwarantują ich pokrycie. Ocena jest jakościowa, nie stanowi kompletnego maszynowego diffu v0.1 ani dowodu równoważności wyszukiwania. Przed zamrożeniem strategii rozstrzygnąć przywrócenie tych dwóch fraz i sprawdzić wpływ na rekordy referencyjne oraz zakres wyników. W tym etapie nie zmieniono żadnej kwerendy v0.2 ani kryteriów kwalifikacji. Wcześniej raportowany Internal Error ESearch nie ma w tym rejestrze niezależnego logu wykonania; traktować jako niezweryfikowane zgłoszenie, a nie potwierdzoną niedostępność PubMed. T02 PARTIAL.

## A02 — decyzja projektowa E1.6.1 (2026-12-24)

Rekomendacja przed zamrożeniem: przywrócić jawne frazy "cognitive training" oraz "virtual reality" jako alternatywy OR w pierwszym bloku. Uzasadnienie: obie mogą opisywać kwalifikujące się zadania interaktywne bez wystąpienia pozostałych siedmiu terminów. Nie są samodzielnymi kryteriami kwalifikacji; pozostałe dwa bloki AND oraz IC1–IC3 pozostają bez zmian. W modelu logicznym przy stałej interpretacji pozostałych terminów rozszerzenie OR nie zmniejsza zbioru wyników; rzeczywisty przyrost i swoistość UNAVAILABLE. Proponowana v0.3: 9+5+10=24 unikalne terminy. Zachować v0.2 jako historię, a v0.3 oznaczyć DRAFT do translacji sześciu baz i walidacji parserów. Nie zamrażać ani nie rozpoczynać formalnej selekcji na podstawie tej decyzji. Nie wykonano kwerend ani nie zmieniono istniejących bloków. T02 PARTIAL.

## PubMed v0.3 — DRAFT (E1.6.2, 2026-12-24)

```text
(digital[tiab] OR computer*[tiab] OR game*[tiab] OR task*[tiab] OR multitask*[tiab] OR "go/no-go"[tiab] OR paradigm*[tiab] OR "cognitive training"[tiab] OR "virtual reality"[tiab]) AND (perturbation*[tiab] OR interrupt*[tiab] OR error*[tiab] OR stress*[tiab] OR challenge*[tiab]) AND (recover*[tiab] OR stabiliz*[tiab] OR stabilis*[tiab] OR resumption[tiab] OR "return to baseline"[tiab] OR "post-error"[tiab] OR "post-interruption"[tiab] OR postinterruption[tiab] OR "sequence errors"[tiab] OR adjustment*[tiab])
```

Kontrola tekstowa: 24 terminy (9+5+10), dwa AND, zmiana wyłącznie przez dodanie dwóch alternatyw OR w pierwszym bloku. Zachowano v0.2 oraz wszystkie pozostałe bloki i brak dodatkowych filtrów. Pozostałe pięć translacji nadal v0.2; nie mieszać wersji w formalnym wyszukiwaniu. Parser, liczebność, eksport i walidacja rekordów NOT_RUN. T02 PARTIAL.

## PsycINFO v0.3 — DRAFT (E1.6.3, 2026-12-24)

```text
(TI (digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm* OR "cognitive training" OR "virtual reality") OR AB (digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm* OR "cognitive training" OR "virtual reality"))
AND
(TI (perturbation* OR interrupt* OR error* OR stress* OR challenge*) OR AB (perturbation* OR interrupt* OR error* OR stress* OR challenge*))
AND
(TI (recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*) OR AB (recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*))
```

Kontrola tekstowa: dodano obie frazy do TI i AB pierwszego bloku; pozostałe bloki bez zmian. 24 unikalne terminy, 48 wystąpień pól, dwa AND. Zachowano historię v0.2. EBSCOhost pozostaje roboczym wyborem, dostawca i parser NOT_VERIFIED; wykonanie i eksport NOT_RUN. Migracja v0.3: 2/6 baz. T02 PARTIAL.

## Scopus v0.3 — DRAFT (E1.6.4, 2026-12-24)

```text
(TITLE(digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm* OR "cognitive training" OR "virtual reality") OR ABS(digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm* OR "cognitive training" OR "virtual reality"))
AND
(TITLE(perturbation* OR interrupt* OR error* OR stress* OR challenge*) OR ABS(perturbation* OR interrupt* OR error* OR stress* OR challenge*))
AND
(TITLE(recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*) OR ABS(recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*))
```

Kontrola tekstowa: dodano obie frazy do TITLE i ABS pierwszego bloku; pozostałe bloki bez zmian. 24 unikalne terminy, 48 wystąpień pól, dwa AND. Zachowano historię v0.2. Zakres TITLE/ABS nie gwarantuje identycznego indeksowania z PubMed tiab. Dostęp i parser NOT_VERIFIED; wykonanie i eksport NOT_RUN. Migracja v0.3: 3/6 baz. T02 PARTIAL.

## Web of Science v0.3 — DRAFT (E1.6.5, 2026-12-24)

```text
(TI=(digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm* OR "cognitive training" OR "virtual reality") OR AB=(digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm* OR "cognitive training" OR "virtual reality"))
AND
(TI=(perturbation* OR interrupt* OR error* OR stress* OR challenge*) OR AB=(perturbation* OR interrupt* OR error* OR stress* OR challenge*))
AND
(TI=(recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*) OR AB=(recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*))
```

Kontrola tekstowa: dodano obie frazy do TI i AB pierwszego bloku; pozostałe bloki bez zmian. 24 unikalne terminy, 48 wystąpień pól, dwa AND. Zachowano historię v0.2. Core Collection pozostaje roboczym wyborem; zakres indeksów, dostęp i parser NOT_VERIFIED; wykonanie i eksport NOT_RUN. Migracja v0.3: 4/6 baz. T02 PARTIAL.

## IEEE Xplore v0.3 — DRAFT (E1.6.6, 2026-12-24)

```text
("Document Title":digital OR "Abstract":digital OR "Document Title":computer* OR "Abstract":computer* OR "Document Title":game* OR "Abstract":game* OR "Document Title":task* OR "Abstract":task* OR "Document Title":multitask* OR "Abstract":multitask* OR "Document Title":"go/no-go" OR "Abstract":"go/no-go" OR "Document Title":paradigm* OR "Document Title":"cognitive training" OR "Document Title":"virtual reality" OR "Abstract":paradigm* OR "Abstract":"cognitive training" OR "Abstract":"virtual reality")
AND
("Document Title":perturbation* OR "Abstract":perturbation* OR "Document Title":interrupt* OR "Abstract":interrupt* OR "Document Title":error* OR "Abstract":error* OR "Document Title":stress* OR "Abstract":stress* OR "Document Title":challenge* OR "Abstract":challenge*)
AND
("Document Title":recover* OR "Abstract":recover* OR "Document Title":stabiliz* OR "Abstract":stabiliz* OR "Document Title":stabilis* OR "Abstract":stabilis* OR "Document Title":resumption OR "Abstract":resumption OR "Document Title":"return to baseline" OR "Abstract":"return to baseline" OR "Document Title":"post-error" OR "Abstract":"post-error" OR "Document Title":"post-interruption" OR "Abstract":"post-interruption" OR "Document Title":postinterruption OR "Abstract":postinterruption OR "Document Title":"sequence errors" OR "Abstract":"sequence errors" OR "Document Title":adjustment* OR "Abstract":adjustment*)
```

Kontrola tekstowa: dodano obie frazy do Document Title i Abstract pierwszego bloku; pozostałe bloki bez zmian. 24 unikalne terminy, 48 wystąpień pól, dwa AND. Zachowano historię v0.2. Parser, limity długości i liczby terminów oraz dostęp NOT_VERIFIED; wykonanie i eksport NOT_RUN. Migracja v0.3: 5/6 baz. T02 PARTIAL.

## ACM Digital Library v0.3 — DRAFT (E1.6.7, 2026-12-24)

```text
([Title: (digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm* OR "cognitive training" OR "virtual reality")] OR [Abstract: (digital OR computer* OR game* OR task* OR multitask* OR "go/no-go" OR paradigm* OR "cognitive training" OR "virtual reality")])
AND
([Title: (perturbation* OR interrupt* OR error* OR stress* OR challenge*)] OR [Abstract: (perturbation* OR interrupt* OR error* OR stress* OR challenge*)])
AND
([Title: (recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*)] OR [Abstract: (recover* OR stabiliz* OR stabilis* OR resumption OR "return to baseline" OR "post-error" OR "post-interruption" OR postinterruption OR "sequence errors" OR adjustment*)])
```

Kontrola tekstowa: dodano obie frazy do Title i Abstract pierwszego bloku; pozostałe bloki bez zmian. 24 unikalne terminy, 48 wystąpień pól, dwa AND. Zachowano historię v0.2. Zapis jest projektem logicznym, nie zweryfikowaną składnią parsera ACM. Zakres kolekcji ACM DL/Guide, dostęp i parser NOT_VERIFIED; wykonanie i eksport NOT_RUN. Migracja v0.3: 6/6 baz. T02 PARTIAL.

## E1.7 — audyt v0.3 (2026-12-24)

Na HEAD b0651ee38c1ee7050291951d8bc2850578ceb8ad porównano sześć ostatnich bloków zapytań z PubMed v0.3: rozdzielenie AND, normalizacja pól i nawiasów, kontrola przynależności terminów do każdego bloku i ich krotności. Wynik:

```json
[
  {
    "db": "PubMed",
    "blocks": [
      9,
      5,
      10
    ],
    "pass": true
  },
  {
    "db": "PsycINFO",
    "blocks": [
      9,
      5,
      10
    ],
    "pass": true
  },
  {
    "db": "Scopus",
    "blocks": [
      9,
      5,
      10
    ],
    "pass": true
  },
  {
    "db": "WoS",
    "blocks": [
      9,
      5,
      10
    ],
    "pass": true
  },
  {
    "db": "IEEE",
    "blocks": [
      9,
      5,
      10
    ],
    "pass": true
  },
  {
    "db": "ACM",
    "blocks": [
      9,
      5,
      10
    ],
    "pass": true
  }
]
```

144/144 przypisań unikalnych terminów do baz, 18/18 bloków, 264 wystąpienia terminów łącznie. Kontrola tekstowa nie sprawdza semantyki parserów ani pełnego drzewa logicznego. Wykonanie kwerend i formalna selekcja NOT_RUN. T02 PARTIAL.

## E1.8.2 — ograniczenie dostępu (2026-12-24)

Kontrola bezpośredniego rekordu https://pubmed.ncbi.nlm.nih.gov/18229478/ zwróciła HTML z komunikatami `Checking your browser...` oraz `Please wait. This page will refresh automatically.` zamiast metadanych rekordu. Obserwacja dotyczy interfejsu użytego w tej sesji; nie dowodzi awarii PubMed ani ESearch. Wcześniejsze raporty Internal Error bez niezależnego logu pozostają niezweryfikowane. Nie obchodzono kontroli dostępu. Kwerenda v0.3 i eksport NOT_RUN, liczebności UNAVAILABLE. T02 PARTIAL; zachować projekty i audyt jako rezultat częściowy. Nie powtarzać identycznych prób.


## Regresja tekstowa v0.3 i kontrola identyfikatorów (2026-12-24)

Wyodrębniono sześć jawnie nazwanych sekcji DRAFT i niezależnie zdefiniowano oczekiwane trzy grupy o liczebności 9+5+10. [test_t02_query.py](test_t02_query.py) sprawdza dokładną lokalną strukturę AND/OR, zakres pól, nawiasy i obecność każdej frazy na podstawie zapisanych zapytań, w tym obie alternatywy A02. Dla IEEE kolejność alternatyw nie wpływa na test, lecz każdy termin i pole muszą wystąpić dokładnie raz. Wcześniejszy audyt tekstowy samych terminów nie wykrywał np. zamiany OR na AND lub zamiany pola Abstract na Title; regresja sprawdza także takie celowe modyfikacje. Python 3.12.16; `python -m unittest -v test_t02_query` w research: 5/5 PASS, sześć prawidłowych translacji oraz 32 odrzucone przypadki mutacji (w tym brak/powtórzenie sekcji). HEAD wejściowy `7f31e18bd597a01b0fe934744e1e304747ee15dc`, blob testu `d7bf98705cc35b45811a27aae42b3253146f8c3f`. Nie jest to wykonanie parserów baz, formalna kwalifikacja ani estymacja czułości.

Celowana wyszukiwarka publicznych rekordów PubMed niezależnie odtworzyła pary [R01-SEED-001: PMID 25674058, DOI 10.3389/fnhum.2014.01072](https://pubmed.ncbi.nlm.nih.gov/25674058/) i [R01-SEED-002: PMID 37864085, DOI 10.1186/s41235-023-00512-y](https://pubmed.ncbi.nlm.nih.gov/37864085/). Rekord pierwszego artykułu ma rok bibliograficzny 2014 i datę publikacji elektronicznej 2015-01-26; zachować obie daty i istniejący historyczny zestaw ziaren, bez cichej zmiany identyfikatora. Oba rekordy dotyczą dynamicznego dostosowania po błędzie; nie przypisuj na tej podstawie indywidualnego czasu stabilizacji. Potwierdzenie identyfikatorów 2/2 nie świadczy o odnalezieniu ziaren przez v0.3. Pełne kwerendy 0/6 potwierdzonych, eksport i formalna niezależna kwalifikacja NOT_RUN, liczebności UNAVAILABLE. Protokół, search_log i statusy bez zmian; T02 PARTIAL, T03–T06 BLOCKED. CI nowego HEAD wymaga odbioru.

## Próba ograniczona do kontroli identyfikatorów (2026-12-24)

Bezpośredni, publiczny NCBI ESearch (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi`, db=pubmed, retmode=json, retmax=2, tool=arc-neuro-audit) odpowiedział poprawnym JSON na dwa zapytania. Nie uruchomiono niezawężonej strategii ani nie pobierano korpusu.

| Zapytanie | Count | idlist |
| --- | ---: | --- |
| `(25674058[uid] OR 37864085[uid])` | 2 | 37864085, 25674058 |
| `(PubMed v0.3) AND (25674058[uid] OR 37864085[uid])` | 2 | 37864085, 25674058 |

W drugim żądaniu przekazano dokładny tekst zapytania v0.3 z powyższej sekcji, nie jego nazwę. Odpowiedź obu żądań: header type=esearch, version=0.3; retstart=0, retmax=2, translationset=[]; nie zwrócono pola errorlist ani warninglist. Querytranslation dla drugiego żądania zawierało wszystkie 24 terminy w trzech grupach OR z polem Title/Abstract, połączonych AND z czwartą grupą UID. Wynik potwierdza akceptację składni przez rzeczywisty parser PubMed i obecność obu znanych rekordów (2/2). Nie jest to oszacowanie czułości, swoistości ani kompletności strategii: testowano tylko dwa wybrane wcześniej identyfikatory. Przez ograniczenie UID liczebność formalnego korpusu pozostaje UNAVAILABLE. Pełne wyszukiwanie 0/6, eksport i niezależna kwalifikacja NOT_RUN. T02 PARTIAL.

Odbiór poprzedniej rewizji: [CI 51499854904](https://github.com/MatPomGit/arc-neuro/actions/runs/51499854904), HEAD `1af76689b2be5954f33c32bd2088b708e921fc0d` (job 159155543397) i merge testowy `983355c2c2c790d1806fe15339a90695b385bf14` (job 159155543844); oba logi 12/12 testów R01 i PDF PASS.


## Wykonanie rozpoznawcze v0.3 — 2026-12-24 (A02)

Przed rozpoczęciem jakiejkolwiek nowej formalnej selekcji wykonano nieograniczoną kwerendę pilotażową v0.3 w publicznym NCBI ESearch. Odtworzona strategia v0.3 pozostaje DRAFT; zapytanie, rejestr A01/A02 i IC1–IC3 bez zmian. Endpoint [ESearch](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi), db=pubmed, retmode=json, tool=arc-neuro-audit, retstart=0, bez filtrów języka, daty i rodzaju publikacji. Zapytanie jest dokładnie blokiem PubMed v0.3 powyżej. HTTP 200; querytranslation zachowało 24 terminy [Title/Abstract], trzy grupy OR połączone AND, brak warninglist/errorlist w końcowych odczytach.

[Dokumentacja NCBI](https://www.ncbi.nlm.nih.gov/books/NBK25499/) opisuje limit pobrania 10 000 PMID z jednego ESearch; [informacja NCBI](https://ncbiinsights.ncbi.nlm.nih.gov/2022/11/22/updated-pubmed-eutilities-live/) potwierdza możliwość partycjonowania UID. Pierwszą próbę dwóch zakresów z retmax=10000 odrzucono (ostrzeżenie ograniczenia; drugi zakres przekraczałby limit). Przy retmax=9998 pobrano trzy rozłączne zakresy `(v0.3) AND (lo:hi[UID])`, wyłącznie jako techniczny podział eksportu, a nie filtr merytoryczny.

| Odczyt | Date HTTP (UTC) | Count / liczba pobranych PMID | SHA-256 odpowiedzi |
| --- | --- | --- | --- |
| v0.3, retmax=0, przed eksportem | 09:29:06 | 16440 / 0 | `c864b46639db36380aa7262a7ca4f17dd9c94143b2882f944ed1f99d3b0a14bb` |
| 1:30000000[UID] | 09:29:12 | 5949 / 5949 | `90f8a3b5837f5222a2924fcb21607365730225f073ebd130488f9f7089151f35` |
| 30000001:36000000[UID] | 09:29:31 | 2904 / 2904 | `765f7f638ac9fe57d57cdad6db50fa6159c2306aeb17103548e68797d555e823` |
| 36000001:999999999[UID] | 09:29:34 | 7587 / 7587 | `3046e510cde26b1e4c6e1f6b8284cf18b6ecc53896fea1c93b1c4bf7dd8379a4` |
| v0.3, retmax=0, po eksporcie | 09:29:48 | 16440 / 0 | `c864b46639db36380aa7262a7ca4f17dd9c94143b2882f944ed1f99d3b0a14bb` |
| v0.2, retmax=0, kontrola A02 | 09:29:52 | 16158 / 0 | `72b49e12d6618fe7f563782eda751b204d3e1668a1d3b28abc58382a4c77c152` |

[T02_PUBMED_V03_PMIDS.csv](T02_PUBMED_V03_PMIDS.csv): publiczne identyfikatory (bez abstraktów i kopii publikacji), LF, jeden nagłówek `pmid`, rosnąca kolejność numeryczna. Suma trzech partii 5949+2904+7587=16440, wszystkie UID w przypisanych zakresach; 0 duplikatów PMID, 16440 unikalnych, liczebność przed/po identyczna. SHA-256 eksportu: `2427cc45a456bc1466e7e653fd1b8566eea43bfebebccc9fe1bb1d3defa36404`. Cztery rekordy referencyjne 18229478, 23294345, 25674058, 37864085 są w zbiorze (4/4). Jest to kontrola wybranych ziaren, nie oszacowanie czułości. Różnica v0.3–v0.2: +282 rekordy (+1,75% względem v0.2); same liczebności nie dowodzą kwalifikowalności rekordów.

Stan aktualny: wykonanie rozpoznawcze jednej bazy 1/6, pełny eksport identyfikatorów tej kwerendy PASS; eksport metadanych i abstraktów NOT_RUN, deduplikacja między bazami NOT_RUN, pięć pozostałych baz NOT_VERIFIED, formalna podwójna selekcja NOT_RUN. Liczebność v0.3 dotyczy nowego zbioru kandydatów, nie historycznego eksportu 577 ani liczby PRISMA. Tak szeroki zbiór wymaga audytu swoistości na jawnie wylosowanej próbce przed zamrożeniem kwerendy; ograniczenia nie wolno wprowadzać po cichu. Kontrola identyfikatorów nie rozwiązuje 101 historycznych braków. T02 PARTIAL, T03–T06 BLOCKED.

Kontrola offline: Python `unittest` 6/6 PASS na proponowanych dokładnych treściach (warstwa plików zastąpiona w pamięci wersjami przeznaczonymi do zapisu); nowy test weryfikuje SHA-256, 16440 uporządkowanych unikalnych UID, liczebności zakresów oraz wszystkie cztery ziarna. CI nowego HEAD wymaga odbioru.


## A03 — diagnostyka obciążenia selekcją, 2026-12-24

Przed interpretacją liczebności zdefiniowano wariant kandydacki: zachować wszystkie terminy v0.3 oraz trzy pojęcia IC2/IC3, ale wymagać jawnego wskaźnika czasu w tytule/abstrakcie tylko przy ogólnych terminach recovery (recover*, stabiliz*, stabilis*, adjustment*). Nie usuwać task* ani paradigm*: mogą identyfikować computerized experimental tasks. To dodatkowa operacjonalizacja wyszukiwania, nie nowe kryterium włączenia. Kandydat A03 (nie wybrany ani zamrożony):

```text
(digital[tiab] OR computer*[tiab] OR game*[tiab] OR task*[tiab] OR multitask*[tiab] OR "go/no-go"[tiab] OR paradigm*[tiab] OR "cognitive training"[tiab] OR "virtual reality"[tiab]) AND (perturbation*[tiab] OR interrupt*[tiab] OR error*[tiab] OR stress*[tiab] OR challenge*[tiab]) AND ((resumption[tiab] OR "return to baseline"[tiab] OR "post-error"[tiab] OR "post-interruption"[tiab] OR postinterruption[tiab] OR "sequence errors"[tiab]) OR ((recover*[tiab] OR stabiliz*[tiab] OR stabilis*[tiab] OR adjustment*[tiab]) AND ("time course"[tiab] OR timecourse*[tiab] OR temporal*[tiab] OR trajector*[tiab] OR baseline*[tiab] OR trial*[tiab] OR latenc*[tiab] OR duration*[tiab] OR sequen*[tiab] OR "time to"[tiab] OR "repeated measures"[tiab] OR dynamic*[tiab])))
```

Ten sam publiczny ESearch, parametry jak w A02, retmax=0 poza kontrolą 4 UID (retmax=4), HTTP 200 dla wszystkich odczytów, brak errorlist/warninglist. Nie pobierano nowego korpusu ani nie kwalifikowano rekordów. W diagnostyce:
- D = blok kontekstu v0.3 bez task* i paradigm*, pozostałe siedem terminów bez zmian;
- R = sześć alternatyw resumption, "return to baseline", "post-error", "post-interruption", postinterruption, "sequence errors" z trzeciego bloku, pola [tiab].

| Zapytanie | Date HTTP (UTC) | Count | SHA-256 odpowiedzi |
| --- | --- | ---: | --- |
| v0.3 przed | 09:32:47 | 16440 | `c864b46639db36380aa7262a7ca4f17dd9c94143b2882f944ed1f99d3b0a14bb` |
| (v0.3) AND D | 09:32:51 | 6738 | `e9acbb495c177eb27bef53278a9d56f5e8a508c5a045e5a209980b875bf56c93` |
| (v0.3) NOT D | 09:33:08 | 9702 | `2a6c4155bd88e4dcb28fd00ddfc7c67935a37c4605bed09a8b0db26ba654923d` |
| (v0.3) AND R | 09:33:18 | 739 | `f7de03b85dfb550b1f002fe091ab8ca1beb2f47d488b6ad6af20f3fde9829d48` |
| (v0.3) NOT R | 09:33:24 | 15701 | `90f069fe7d744d1a05221e5b389a282ebd7423a9a7770d6f78f0b41acdbb48fe` |
| A03 | 09:33:40 | 7439 | `ae348825b3b5abd73357c90fcc2a181749812f1788809467b4d03e4ab25052c8` |
| (A03) AND cztery kontrolne UID | 09:33:44 | 4 | `b4b0243cf955b1410c159eaad745181da51c8c6019d0d399badb4834ee92288e` |
| (v0.3) NOT (A03) | 09:34:00 | 9001 | `fc06847d669d83e8ece84bd8f8725e84d5182536d3ec734daa73bdd921c670be` |
| v0.3 po | 09:34:06 | 16440 | `c864b46639db36380aa7262a7ca4f17dd9c94143b2882f944ed1f99d3b0a14bb` |

Kontrola rozłącznych podziałów: 6738+9702=16440, 739+15701=16440, 7439+9001=16440. A03 odnalazł 4/4 znanych PMID: 18229478, 23294345, 25674058, 37864085. Redukcja obciążenia: 9001/16440=54,75%; 9702 rekordów (59,01%) odpowiada blokowi kontekstu wyłącznie przez task*/paradigm*, a 15701 (95,50%) blokowi recovery wyłącznie przez cztery ogólne terminy. Żadna z tych obserwacji nie jest estymacją swoistości, odsetka niekwalifikowalnych badań ani czułości; brakowało etykiet referencyjnych, a cztery ziarna dobrano celowo. Przed ewentualnym wyborem A03 audytować próbki losowe z obu rozłącznych warstw (A03 i v0.3 NOT A03) według IC1–IC3, z zapisanym seedem i oceną możliwych pominięć, bez zmiany protokołu. Nie odrzucać 9001 rekordów automatycznie. Zachować pełny eksport v0.3, następnie rozliczyć pozostałe bazy. A03 DRAFT, T02 PARTIAL, formalna selekcja NOT_RUN.

Regresja offline na proponowanej treści i dokładnym zachowanym CSV, z odczytem w pamięci: 6/6 PASS; bez nowego artefaktu. CI po zmianie dokumentacji wymagane.
