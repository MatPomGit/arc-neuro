# T03: procedura wyszukiwania i kwalifikacji

## Wyszukiwanie

Uruchom z katalogu manuskryptu: `python analysis/pubmed_search.py results/pubmed-YYYY-MM-DD`. Katalog musi być nowy. Skrypt zapisuje surowe odpowiedzi, dokładne zapytania, liczebności, czas UTC i sumy SHA-256. Porównaj odnalezienie DOI 10.3390/jpm12050731 oraz liczebność wariantów. Brak rekordu kontrolnego wymaga udokumentowanej korekty zapytania, nie automatycznego wykluczenia. Po przekroczeniu 10000 rekordów podziel zapytanie na rozłączne zakresy dat i udokumentuj granice. Nie nadpisuj historycznego eksportu. Dane PubMed stanowią pilotaż, nie kompletne wyszukiwanie wielobazowe.

Dla PsycINFO, Scopus, WoS, IEEE Xplore, ACM DL i Embase zapisz dokładne zapytanie dostosowane do składni bazy, platformę, datę, filtry, liczbę rekordów i identyfikator eksportu. Brak dostępu oznacz UNAVAILABLE, nie zero. Nie kopiuj pełnych tekstów do publicznego repozytorium. Surowe eksporty przechowuj zgodnie z licencją i polityką dostępu; publicznie zapisuj jedynie dozwolone metadane.

## Deduplikacja i kwalifikacja

Scalanie wariantów PubMed odbywa się po PMID. Przy łączeniu baz normalizuj DOI (usuń prefiks URL, ujednolić wielkość liter), następnie sprawdź PMID; zgodność znormalizowanego tytułu, roku i autorów traktuj jako kandydata do ręcznego połączenia, nie automatyczny dowód tożsamości. Zachowaj mapę rekordów źródłowych do identyfikatora raportu oraz odrębne identyfikatory badań dla wielokrotnych publikacji.

Rejestr CSV kwalifikacji: record_id, study_id, source_ids, doi, pmid, stage, reviewer_id, decision, reason, evidence_locator, date_utc. Dozwolone decyzje: INCLUDE, EXCLUDE, UNCLEAR, NOT_ASSESSED. Dwie niezależne oceny przed ujawnieniem decyzji drugiego recenzenta; następnie osobny zapis uzgodnienia. Nie deklaruj niezależności, gdy dostępny jest tylko jeden oceniający. Brak pełnego tekstu oznacz UNCLEAR i zapisz próbę uzyskania dostępu. Wykluczenia pełnotekstowe wymagają powodu. Nie utożsamiaj publikacji przeglądowych z badaniami empirycznymi.

## Ekstrakcja

Rejestr CSV w formacie długim: study_id, record_id, domain, value, unit, status, evidence_locator, reviewer_id, date_utc. Statusy REPORTED, NOT_REPORTED, NOT_APPLICABLE, NOT_ASSESSED; wartość liczbowa zero tylko z dowodem. Domeny zgodne z review_protocol.yaml, dodatkowo recorded_channels, analysed_channels, reference_electrode, timing_resolution, signal_quality_metric. Zapisuj odrębnie deklarowaną synchronizację i zmierzony błąd, detekcję i usuwanie artefaktów. Każda wartość REPORTED wymaga lokalizatora (strona, tabela, sekcja lub akapit). Zachowaj jednostkę i definicję mianownika. Nie rekonstruuj danych z marketingu urządzenia.

Testy offline: `python -m unittest discover -s tests -p 'test_pubmed_search.py' -v`. Testy syntetyczne sprawdzają parser, limit i kompletność; nie są dowodem wykonania wyszukiwania ani kwalifikacji.

Stan początkowy: wyszukiwanie wielobazowe, niezależna kwalifikacja i ekstrakcja NOT_RUN. Pierwotny eksport UNAVAILABLE w bieżącym wykonaniu. T03 pozostaje otwarte.
