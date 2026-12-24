# T03: procedura wyszukiwania i kwalifikacji

## Wyszukiwanie

Uruchom z katalogu manuskryptu: `python analysis/pubmed_search.py results/pubmed-YYYY-MM-DD`. Katalog musi być nowy. Skrypt zapisuje surowe odpowiedzi, dokładne zapytania, liczebności, czas UTC i sumy SHA-256. Porównaj liczebności wariantów i statusy wszystkich trzech kontroli `seed_controls` oraz `combined_seed_controls` (parę DOI–PMID, sam PMID lub brak odnalezienia); odczytaj ostrzeżenia i translację zapytania ESearch. Konkretny rekord sprawdzony pod DOI nie jest dowodem odnalezienia przez kwerendę. Brak rekordu kontrolnego wymaga udokumentowanej korekty zapytania, nie automatycznego wykluczenia. Po przekroczeniu 10000 rekordów podziel zapytanie na rozłączne zakresy dat i udokumentuj granice. Nie nadpisuj historycznego eksportu. Dane PubMed stanowią pilotaż, nie kompletne wyszukiwanie wielobazowe.

Dla PsycINFO, Scopus, WoS, IEEE Xplore, ACM DL i Embase zapisz dokładne zapytanie dostosowane do składni bazy, platformę, datę, filtry, liczbę rekordów i identyfikator eksportu. Brak dostępu oznacz UNAVAILABLE, nie zero. Nie kopiuj pełnych tekstów do publicznego repozytorium. Surowe eksporty przechowuj zgodnie z licencją i polityką dostępu; publicznie zapisuj jedynie dozwolone metadane.

## Deduplikacja i kwalifikacja

Scalanie wariantów PubMed odbywa się po PMID. Rozbieżne metadane tego samego PMID zatrzymują pilot; zachowaj surowe odpowiedzi i rozstrzygnij konflikt, nie nadpisuj rekordu automatycznie. Przy łączeniu baz normalizuj DOI (usuń prefiks URL, ujednolić wielkość liter), następnie sprawdź PMID; zgodność znormalizowanego tytułu, roku i autorów traktuj jako kandydata do ręcznego połączenia, nie automatyczny dowód tożsamości. Zachowaj mapę rekordów źródłowych do identyfikatora raportu oraz odrębne identyfikatory badań dla wielokrotnych publikacji.

Rejestr CSV kwalifikacji: record_id, study_id, source_ids, doi, pmid, stage, reviewer_id, decision, reason, evidence_locator, date_utc. Dozwolone decyzje: INCLUDE, EXCLUDE, UNCLEAR, NOT_ASSESSED. Dwie niezależne oceny przed ujawnieniem decyzji drugiego recenzenta; następnie osobny zapis uzgodnienia. Nie deklaruj niezależności, gdy dostępny jest tylko jeden oceniający. Brak pełnego tekstu oznacz UNCLEAR i zapisz próbę uzyskania dostępu. Wykluczenia pełnotekstowe wymagają powodu. Nie utożsamiaj publikacji przeglądowych z badaniami empirycznymi.

## Ekstrakcja

Rejestr CSV w formacie długim: study_id, record_id, domain, value, unit, status, evidence_locator, reviewer_id, date_utc. Statusy REPORTED, NOT_REPORTED, NOT_APPLICABLE, NOT_ASSESSED; wartość liczbowa zero tylko z dowodem. Domeny zgodne z review_protocol.yaml, dodatkowo recorded_channels, analysed_channels, reference_electrode, timing_resolution, signal_quality_metric. Zapisuj odrębnie deklarowaną synchronizację i zmierzony błąd, detekcję i usuwanie artefaktów. Każda wartość REPORTED wymaga lokalizatora (strona, tabela, sekcja lub akapit). Zachowaj jednostkę i definicję mianownika. Nie rekonstruuj danych z marketingu urządzenia.

Testy offline: `python -m unittest discover -s tests -p 'test_pubmed_search.py' -v`. Testy syntetyczne sprawdzają parser, limit i kompletność; nie są dowodem wykonania wyszukiwania ani kwalifikacji.

Stan początkowy: wyszukiwanie wielobazowe, niezależna kwalifikacja i ekstrakcja NOT_RUN. Pierwotny eksport UNAVAILABLE w bieżącym wykonaniu. T03 pozostaje otwarte.


## T03: zależność raportów neurofeedbacku (2026-12-03)

Weryfikacja pojedynczego oceniającego na podstawie pełnych tekstów wydawców; dotyczy tożsamości prób, a nie niezależnej kwalifikacji do przeglądu.

| Raport | Źródło i lokalizator | Znaczenie |
| --- | --- | --- |
| Kwon i wsp. (2024), [DOI](https://doi.org/10.9758/cpn.23.1054) | Methods/Participants, Abstract | 74 uczestników z ADHD, wiek 8–15 lat; Seoul National University Hospital, styczeń 2020–grudzień 2021; H-1905-145-1035; dwukanałowy MNF |
| Kim i wsp. (2025), [DOI](https://doi.org/10.2147/NDT.S554756) | Methods/Participants, Trial Design, Intervention | trzy ośrodki, w tym ten sam szpital; 2019–2021; wiek 8–15 lat; ten sam identyfikator zgody lokalnej; NCT04469335; dwukanałowy MNF |
| Kim i wsp. (2025), [DOI](https://doi.org/10.2147/NDT.S509094) | Methods, identyfikator rejestracji badania | ten sam NCT04469335 i trzy identyfikatory IRB; dodatkowy raport do kwalifikacji, nie niezależna próba |

Decyzja robocza: oba raporty MNF oznaczyć jako potencjalnie zależne (POSSIBLE_OVERLAP), powiązać z roboczą rodziną raportów NCT04469335_candidate. Trzeci raport ma jawnie ten sam numer rejestracji co Kim (S554756), lecz jego kwalifikacja do zakresu R02 pozostaje NOT_ASSESSED. Nie przypisywać numeru rejestracji Kwon jako potwierdzonego i nie zmieniać dotychczasowych study_id w CSV. W tabeli cech aparatury zachować odrębne report_id; nie sumować N, nie liczyć niezależnych badań ani efektów na podstawie tych raportów bez rozstrzygnięcia. Wspólna zgoda, ośrodek i okres nie dowodzą tożsamości uczestników. Kim (S554756) dodatkowo podaje rozbieżne liczebności w Abstract i Results; zachować oba odczyty, bez imputacji. Weryfikacja oficjalnego rekordu [NCT04469335](https://clinicaltrials.gov/study/NCT04469335) przez stronę/API nie dostarczyła treści; dokładna liczba wspólnych uczestników UNAVAILABLE. Wymagane potwierdzenie mapowania prób (np. dokumentacja rekrutacji lub autorzy, bez samodzielnego kontaktu bez zgody). To rozstrzygnięcie operacyjne ogranicza ryzyko podwójnego liczenia, nie kończy T03.

## Kontrola źródłowa Lim i wsp. (2026-12-24)

Do pilotażu, bez formalnej selekcji, dodano 16 wierszy dla [Lim i wsp. (2023), DOI 10.1186/s13034-022-00539-x](https://pmc.ncbi.nlm.nih.gov/articles/PMC9878772/) na podstawie dostępnych sekcji Introduction, Methods i Abstract: 12 REPORTED, 4 NOT_ASSESSED. Dwie suche elektrody czołowe opisano jako sensory, nie jako samodzielny dowód liczby kanałów po przetwarzaniu. Stroop służył personalizacji wskaźnika uwagi, nie metrologicznej kalibracji napięcia lub zegara. Głównym przedmiotem badania była wykonalność programu w domu; nie wynika z niej dokładność, opóźnienie czy dryf toru EEG. Brak pomiaru technicznego w dostępnych fragmentach nie uprawnia do kodowania NOT_REPORTED w całym artykule. Wartości wymagają niezależnej kontroli.

[Lim i wsp. (2012), DOI 10.1371/journal.pone.0046692, PMID 23115630](https://pubmed.ncbi.nlm.nih.gov/23115630/) oraz [Lim i wsp. (2023), PMID 36698168](https://pubmed.ncbi.nlm.nih.gov/36698168/) podają NCT01344044. Raport 2012 opisuje jedną kohortę z dodatkową fazą sesji przypominających; raport 2023 z 2019–2021 porównuje dom i klinikę. Wspólny numer rejestracji nie dowodzi wspólnych uczestników: POSSIBLE_REGISTRY_COLLISION/OVERLAP, rzeczywiste powiązanie prób UNAVAILABLE. Zachować odrębne report_id i nie sumować niezależnych N ani efektów, dopóki nie zweryfikowano rejestru i okresów rekrutacji. Nie kontaktowano się z autorami; żadna z pozycji nie stanowi formalnej inkluzji.

Historyczny [CI 51493227175](https://github.com/MatPomGit/arc-neuro/actions/runs/51493227175): HEAD `9c52cedb78b1298842f9fe1b05ff61c70e3cd9dd` (job 159133890519), scalanie testowe `7359035287a1669dd286864cd269623b85c89058` (job 159133890847); oba logi 13/13 testów i PDF PASS. T03 nadal BLOCKED; brak pełnego korpusu oraz niezależnej kwalifikacji.
