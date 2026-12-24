# T03: procedura wyszukiwania i kwalifikacji

## Wyszukiwanie

Uruchom z katalogu manuskryptu: `python analysis/pubmed_search.py results/pubmed-YYYY-MM-DD`. Katalog musi być nowy. Skrypt zapisuje surowe odpowiedzi, dokładne zapytania, liczebności, czas UTC i sumy SHA-256. Porównaj liczebności wariantów i statusy wszystkich trzech kontroli `seed_controls` oraz `combined_seed_controls` (parę DOI–PMID, sam PMID lub brak odnalezienia); odczytaj ostrzeżenia i translację zapytania ESearch. Konkretny rekord sprawdzony pod DOI nie jest dowodem odnalezienia przez kwerendę. Brak rekordu kontrolnego wymaga udokumentowanej korekty zapytania, nie automatycznego wykluczenia. Po przekroczeniu 10000 rekordów podziel zapytanie na rozłączne zakresy dat i udokumentuj granice. Nie nadpisuj historycznego eksportu. Dane PubMed stanowią pilotaż, nie kompletne wyszukiwanie wielobazowe.

Dla PsycINFO, Scopus, WoS, IEEE Xplore, ACM DL i Embase zapisz dokładne zapytanie dostosowane do składni bazy, platformę, datę, filtry, liczbę rekordów i identyfikator eksportu. Brak dostępu oznacz UNAVAILABLE, nie zero. Nie kopiuj pełnych tekstów do publicznego repozytorium. Surowe eksporty przechowuj zgodnie z licencją i polityką dostępu; publicznie zapisuj jedynie dozwolone metadane.

## Deduplikacja i kwalifikacja

Scalanie wariantów PubMed odbywa się po PMID. Rozbieżne metadane tego samego PMID zatrzymują pilot; zachowaj surowe odpowiedzi i rozstrzygnij konflikt, nie nadpisuj rekordu automatycznie. Przy łączeniu baz normalizuj DOI (usuń prefiks URL, ujednolić wielkość liter), następnie sprawdź PMID; zgodność znormalizowanego tytułu, roku i autorów traktuj jako kandydata do ręcznego połączenia, nie automatyczny dowód tożsamości. Zachowaj mapę rekordów źródłowych do identyfikatora raportu oraz odrębne identyfikatory badań dla wielokrotnych publikacji.

Rejestr CSV kwalifikacji: record_id, study_id, source_ids, doi, pmid, stage, reviewer_id, decision, reason, evidence_locator, date_utc. Dozwolone decyzje: INCLUDE, EXCLUDE, UNCLEAR, NOT_ASSESSED. Dwie niezależne oceny ludzi przed ujawnieniem decyzji drugiego recenzenta; następnie osobny zapis uzgodnienia. Nie deklaruj niezależności, gdy dostępny jest tylko jeden oceniający. Brak pełnego tekstu oznacz UNCLEAR i zapisz próbę uzyskania dostępu. Wykluczenia pełnotekstowe wymagają powodu. Nie utożsamiaj publikacji przeglądowych z badaniami empirycznymi.

## Ekstrakcja

Rejestr CSV w formacie długim: study_id, record_id, domain, value, unit, status, evidence_locator, reviewer_id, date_utc. Statusy REPORTED, NOT_REPORTED, NOT_APPLICABLE, NOT_ASSESSED; wartość liczbowa zero tylko z dowodem. Domeny zgodne z review_protocol.yaml, dodatkowo recorded_channels, analysed_channels, reference_electrode, timing_resolution, signal_quality_metric. Zapisuj odrębnie deklarowaną synchronizację i zmierzony błąd, detekcję i usuwanie artefaktów. Każda wartość REPORTED wymaga lokalizatora (strona, tabela, sekcja lub akapit). Jednostka główna: deduplikowany kwalifikujący się raport (DOI/PMID); mapa prób odrębna. Dla każdej domeny i raportu uzgodnij R=REPORTED, NR=NOT_REPORTED po wystarczającej ocenie pełnego tekstu, NA=NOT_APPLICABLE tylko przy potwierdzonej niestosowalności lub U=NOT_ASSESSED przy ocenie niepełnej. Przy U rozróżnij znaną/nieznaną stosowalność (w prospektywnym rejestrze dodatkowe pole applicability); po uzgodnieniu dokładnie jeden status na raport i domenę. Nie modyfikuj historycznych wierszy. Raportuj cztery liczniki, R/(R+NR) wśród ocenionych oraz U/(R+NR+U); zerowy mianownik oznacza NA. Wrażliwość: [R/(R+NR+U), (R+U)/(R+NR+U)] przy założeniu potencjalnej stosowalności U. Raporty o nierozstrzygniętej inkluzji osobno. Nie przenoś częstości raportów na liczbę niezależnych badań. Nie rekonstruuj danych z marketingu urządzenia.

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

## Rozstrzygnięcie zakresu rejestru NCT01344044 (2026-12-24)

Odczyt oficjalnego API [ClinicalTrials.gov, NCT01344044](https://clinicaltrials.gov/api/v2/studies/NCT01344044) zakończył się powodzeniem; SHA-256 pobranej odpowiedzi JSON: `02e606fcc7ca919c1422d3ad7dea0f5af45ebc1f87dfc3f72192597b2fdca083`. Rejestr wskazuje start 2011-01, faktyczne zakończenie 2016-05-13, ostatnią aktualizację opublikowaną 2017-03-30, 192 włączonych (ACTUAL), hasResults=false. W protocolSection.descriptionModule.detailedDescription rozróżnia fazę wstępną (plan N=20, otwarta, 8 tygodni) oraz randomizowany etap z kontrolą odroczoną (plan N=160); podbadanie fMRI obejmuje osoby z RCT i dodatkową kontrolę, więc nie sumować jego planu z N głównym. Pole referencesModule zawiera automatyczne powiązania (DERIVED) z raportami 2012 i 2023; nie potwierdza to tożsamości prób.

| Raport | Zgodność z protokołem rejestru i okresami |
| --- | --- |
| [Lim 2012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3480363/), Methods | Jednoramienny N=20 i podstawowy program 8-tygodniowy odpowiadają fazie pierwszej. Mapowanie prawdopodobne, nie potwierdzono indywidualnych uczestników. |
| [Lim 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6528992/), Methods/Trial design, Results | Randomizowany N=172, kontrola odroczona, okres 2013-01–2016-06; odpowiada fazie drugiej. Rozbieżność końca w rejestrze 2016-05-13 i publikacji (czerwiec 2016) zachować. |
| [Lim 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC9878772/), Methods/Study design | Porównanie domu z kliniką, N=20 w okresie 2019–2021, po oficjalnym zakończeniu rejestru i ostatniej aktualizacji; żadna z dwóch opisanych faz nie przedstawia takiego projektu. |

Suma raportowanych N=20 i N=172 odpowiada liczbie 192 w rejestrze, ale ta zgodność arytmetyczna nie dowodzi rozłączności osób. Raport 2023 posiada jawny KONFLIKT_ZAKRESU_REJESTRU: daty i projekt nie odpowiadają opisowi NCT01344044. Nie oznacza to automatycznie błędu autorów ani potwierdzonego wspólnego lub rozłącznego uczestnictwa. Zachować trzy odrębne identyfikatory raportów i roboczą rodzinę NCT01344044_candidate; nie obliczać liczby niezależnych prób do czasu potwierdzenia ich mapowania i rozliczenia konfliktu. Nie imputować alternatywnego numeru rejestracji. Nie kontaktowano się z autorami. T03 BLOCKED, żadna formalna inkluzja.

Historyczny [CI 51499944580](https://github.com/MatPomGit/arc-neuro/actions/runs/51499944580): HEAD `bc19e26ae1a0f678bde6ff392b06df5b655cb934` (job 159155835522), próbny merge `7abc7d5b22e9e4e3de7d8e2084593104cb3d84db` (job 159155835798), oba 13/13 testów R02 i PDF PASS.

## Potencjalna zależność raportów Chen 2021–2022 (2026-12-24)

Oba raporty są empirycznymi kontrolami pozytywnymi w search_sensitivity_set.yaml; ich niezależność nie wynika z różnicy DOI.

| Źródło pierwotne | Dane |
| --- | --- |
| [Chen i wsp. (2021), DOI 10.1109/TNSRE.2021.3097551](https://pubmed.ncbi.nlm.nih.gov/34280103/), abstrakt | 49 dzieci (29 ADHD, 20 TD); K-CPT, bezprzewodowy EEG, warunki szybkie i wolne, moc widmowa. |
| [Chen i wsp. (2022), DOI 10.3390/jpm12050731](https://pmc.ncbi.nlm.nih.gov/articles/PMC9143733/), Methods 2.1, Abstract | 73 dzieci (42 ADHD, 31 TD), K-CPT, bezprzewodowy EEG, spoczynek oraz dwa tempa zadania; grupowanie ADHD według CPI. |
| [Chen, I.-C. (2022), rozprawa doktorska, NYCU](https://hdl.handle.net/20.500.14371/81511), [publiczny spis treści](https://thesis.lib.nycu.edu.tw/handle/20.500.14371/81511/full) | Rozdziały 3 i 4 odpowiadają obu tytułom, poprzedza je wspólny rozdział 2 dotyczący uczestników, K-CPT, EEG, procedury oraz przetwarzania. Dalsze rozdziały 5 i 6 opisują inne analizy tej linii badawczej. |

POSSIBLE_OVERLAP w rodzinie `chen_preschool_eeg_candidate`: źródło instytucjonalne bezpośrednio wykazuje wspólny program badawczy, ale nie identyczność uczestników. Różne N mogą wynikać z rozszerzenia próby lub innych analiz; nie wolno zakładać, że różnica 24 to nowi uczestnicy ani że 49 i 73 są niezależnymi liczebnościami. Rozprawa nie udostępnia pełnego tekstu. Nie kopiować danych rekrutacji, elektrod, częstotliwości próbkowania czy odrzutu artefaktów z Chen 2022 do Chen 2021 bez dowodu z właściwego raportu. Pierwszy odczyt CSV obejmował cztery pola z abstraktu i pięć NOT_ASSESSED. [Publikacja 2021, §III.A/C](https://ieeexplore.ieee.org/ielx7/7333/9363468/09490692.pdf#page=4) oraz [§III.D](https://ieeexplore.ieee.org/ielx7/7333/9363468/09490692.pdf#page=5) pozwoliły uzupełnić cztery z nich bez przenoszenia danych z 2022: 8 kanałów, referencja połączonych płatków uszu, 1000 Hz, usuwanie komponentów ocznych i mięśniowych (FIR 0,5–50 Hz; ICA z przeglądem eksperckim i ICLabel). Właściwy raport podaje też wiek 5–7 lat (§III.A, s.1526), zgodę EC1070401-F (s.1527), impedancję <100 kΩ i 1 min spoczynku z otwartymi oczami oraz 7,5 min K-CPT2 (s.1527). Zmierzony błąd czasu/dryf pozostaje NOT_ASSESSED. Aktualnie 8/9 pól REPORTED, 1 NOT_ASSESSED; ekstrakcja pilotażowa AI, nie formalna podwójna selekcja. Raporty identyfikować po DOI; powiązanie rodzinne tymczasowe, T03 nadal BLOCKED. Wznowienie mapowania po rozstrzygnięciu tożsamości prób na poziomie badań; brak kontaktu z autorami.

[CI 51507847037](https://github.com/MatPomGit/arc-neuro/actions/runs/51507847037), wcześniejszy HEAD `d5ef41fd310df9cc3ed5bab68bb7f5b9882cf981` job 159181801781; merge testowy `28bbeed45bd59cc63807bc4c71f6ed43a178d311` job 159181801365. Oba logi 13/13 testów R02 i PDF PASS.

## Uzupełnienie rejestru NCT04469335 (2026-12-24)

Oficjalne [ClinicalTrials.gov API v2](https://clinicaltrials.gov/api/v2/studies/NCT04469335), SHA-256 odpowiedzi `1ac12d44f34226232b5daf8cab9f1f875b0b5c22d948dd9bd632c761eaeceab7`: orgStudyId 1905-145-1035, randomizowany równoległy projekt, planowana N=165, wiek 8–15 lat, odrębne grupy leczone farmakologicznie i dotąd nieleczone, neurofeedback/sham; rzeczywisty start 2020-07-07, planowane zakończenie 2021-12-31. Ostatnia aktualizacja 2020-07-14, status UNKNOWN (ostatni znany RECRUITING), jeden wskazany ośrodek. Rejestr potwierdza zgodność oznaczenia z lokalną zgodą Kwon i okresu badania, lecz nie ustala rzeczywistego N, kompletności listy ośrodków ani tożsamości uczestników trzech raportów. Rodzinę NCT04469335_candidate zachować jako POSSIBLE_OVERLAP; nie sumować prób. T03 BLOCKED, brak kontaktu z autorami.
