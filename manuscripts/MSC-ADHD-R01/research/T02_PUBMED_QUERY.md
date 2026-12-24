# T02: odtworzona strategia PubMed v0.2

2026-12-24. Protokół blob b754c0022ae12f16d1c46f83994a9016d8ddddc0. Oryginalna pełna strategia z 2026-10-01 UNAVAILABLE. Poniższe zapytanie jest projektem odtworzenia, nie oryginałem. Rozszerzenie terminów task/paradigm i adjustment ma ograniczyć pomijanie eksperymentów bez jawnej wzmianki o technologii. Kryteria kwalifikacji bez zmian.

```text
(digital[tiab] OR computer*[tiab] OR game*[tiab] OR task*[tiab] OR multitask*[tiab] OR "go/no-go"[tiab] OR paradigm*[tiab]) AND (perturbation*[tiab] OR interrupt*[tiab] OR error*[tiab] OR stress*[tiab] OR challenge*[tiab]) AND (recover*[tiab] OR stabiliz*[tiab] OR stabilis*[tiab] OR resumption[tiab] OR "return to baseline"[tiab] OR "post-error"[tiab] OR "post-interruption"[tiab] OR postinterruption[tiab] OR "sequence errors"[tiab] OR adjustment*[tiab])
```

Bez dodatkowych filtrów. Próba ESearch (db=pubmed, retmode=json, retmax=0) zakończyła się błędem warstwy dostępu Internal Error; liczebność UNAVAILABLE, eksport NOT_RUN, deduplikacja NOT_RUN. Nie jest to ukończone wyszukiwanie. Referencyjne PMID: 18229478, 23294345, 25674058, 37864085 (T02_SOURCE_AUDIT.md). Wcześniejsza ręczna kontrola terminologiczna wymaga potwierdzenia rzeczywistym zapytaniem; nie stanowi estymacji czułości. T02 PARTIAL, formalne liczebności PRISMA bez zmian. Przed selekcją zarejestrować modyfikację strategii i rzeczywiste wykonanie kwerendy.

## Rejestr modyfikacji A01 — 2026-12-24

Status: projekt odtworzonej strategii przed formalną selekcją; wykonanie kwerendy niepotwierdzone. Punkt odniesienia: zamrożona specyfikacja 2026-10-01 (pełny oryginalny ciąg niedostępny). Zmiana względem roboczej v0.1: rozszerzenie bloku zadania o task*, multitask*, paradigm*, go/no-go oraz bloku recovery o resumption, post-error, postinterruption, sequence errors i adjustment*. Uzasadnienie: ograniczenie ryzyka pominięcia badań opisujących paradygmat bez jawnego terminu cyfrowego. Szersze terminy mogą obniżyć swoistość; kwalifikacja nadal według IC1–IC3. Cztery celowo dobrane rekordy służą wyłącznie kontroli pilotażowej, nie niezależnej estymacji czułości. Brak zmian populacji, kryteriów, baz i formalnych liczebności. Przed selekcją utrwalić rzeczywiste zapytanie, datę, filtry, liczebność, eksport i deduplikację osobno dla każdej bazy. Brak dostępu do bazy oznaczyć jako ograniczenie pokrycia, nie zero wyników. T02 PARTIAL.
