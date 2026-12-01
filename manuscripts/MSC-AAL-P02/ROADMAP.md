# ROADMAP — MSC-AAL-P02 — Redukcja obciążenia poznawczego dzięki kontekstowej adaptacji interfejsu Smart Home

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Przed realizacją odczytaj aktualny protokół, istniejące Issues i dowody; nie duplikuj prac. Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-AAL-P02 | Macierz dowodów i GO/NO-GO | brak | REVIEW_PENDING |
| T02 | Zdefiniować obciążenie poznawcze oraz kontekstową adaptację Smart Home; ustalić komparator statyczny. | Jawne definicje, estymand i protokół | T01 GO | BLOCKED |
| T03 | Zbudować minimalny scenariusz zadaniowy z deterministycznym replay i kontrolą treści interfejsu. | Reprodukowalna procedura lub kod Python i testy | T02 | BLOCKED |
| T04 | Pilotaż wykonalności i równoważności zadań, następnie badanie po zgodach. | Raport wykonalności, wymagane zgody i manifest dowodów | T03 | BLOCKED |
| T05 | Porównać obciążenie, błędy i czas; kontrolować kompromis szybkość–dokładność. | Wyniki z niepewnością i ograniczeniami | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: odbiór macierzy T01, następnie T02 po pozytywnej recenzji. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Ustalenia wstępne T01/T1 (2026-11-30/12-01)

W przeglądzie wstępnym rozpoznano pytanie badawcze, hipotezy H1–H3, wstępny estymand i zmienne zależne. Odrębność literaturowa, liczebność próby, zamrożenie protokołu, wykonalność symulacji 2D i infrastruktura pozostają niepotwierdzone. Decyzja robocza: GO wyłącznie dla przygotowania dokumentacji i dalszej oceny wykonalności; NO-GO dla badań empirycznych. T01 pozostaje NOT_VERIFIED, T02–T06 zablokowane.

Zachowano wyłącznie dostępne streszczenie wcześniejszego przeglądu dokumentacyjnego. Pełna macierz dowodów i pierwotne materiały nie są dostępne; aktualny audyt źródeł i testy nie zostały wykonane. Notatka nie zmienia kryteriów odbioru, statusu naukowego ani zgód.


## T01. Macierz dowodów i decyzja (2026-12-02)

Podstawa audytu: [rewizja bazowa](https://github.com/MatPomGit/arc-neuro/commit/13a51a9e9018313f85d8d7fdb938a6e1acff3009), main.tex, study.md, study.yaml, paper.json, references.bib i katalog. Stan badań pozostaje planned/concept. Poniższe rozpoznanie jest celowanym przeglądem źródeł, nie przeglądem systematycznym. Kwerenda 02.12.2026: adaptive user interfaces accuracy predictability; smart home interface cognitive workload task complexity; context adaptive smart home interface mental demand; NASA-TLX mental demand. Sprawdzono publicznie dostępne rekordy, streszczenia i opisy autorów; nie deklaruje się pełnotekstowego odbioru wszystkich publikacji.

| Dowód | Znaczenie i ograniczenie |
| --- | --- |
| [Findlater i McGrenere, 2004](https://doi.org/10.1145/985692.985704), ref02 | Porównanie menu statycznych, adaptacyjnych i dostosowywanych; precedens, nie dowód dla Smart Home. |
| [Gajos i in., 2006](https://doi.org/10.1145/1133265.1133306), ref04; [Gajos i in., 2008](https://doi.org/10.1145/1357054.1357252), ref05 | Przestrzeń projektowa, trafność i przewidywalność adaptacji; nie należy przypisywać samej trafności efektu stabilności układu. |
| [Findlater i in., 2009](https://www.cs.ubc.ca/labs/imager/tr/2009/findlater_chi_ephemeral/), ref03 | Efekty czasowe adaptacji bez przemieszczania kontrolek; czas nie jest miarą wymagań umysłowych. |
| [Zhang i in., 2009](https://doi.org/10.1080/01449290701573978), ref11 | Bezpośredni precedens Smart Home: zależność wykonania i obciążenia od inteligencji interfejsu i rodzaju zadania. Nie zakładać ogólnej przewagi adaptacji. |
| [Zhou i in., 2022](https://doi.org/10.3390/ijerph19159105), ref12 | Nawigacja i cechy kontrolek u starszych użytkowników; kontrolować rozmiary, układ i dostępność działań. |
| [Tran i in., 2026](https://doi.org/10.1177/10711813261485167), ref09 | Przegląd systemów multimodalnych dla osób starszych; nie dowodzi skuteczności konkretnej manipulacji 2D. |
| [NASA-TLX](https://www.nasa.gov/human-systems-integration-division/nasa-task-load-index-tlx/), ref06 | Mental demand jest odrębnym wymiarem subiektywnego obciążenia zadaniem; nie utożsamiać go z wynikiem całej skali ani z obciążeniem poznawczym jako całością. |
| [Cowan](https://pubmed.ncbi.nlm.nih.gov/11515286/), [Risko i Gilbert](https://doi.org/10.1016/j.tics.2016.07.002), [Sweller](https://doi.org/10.1207/s15516709cog1202_4), [Wickens](https://doi.org/10.1518/001872008X288394), ref01/07/08/10 | Uzasadnienie teoretyczne ograniczeń zasobów i odciążania; brak bezpośredniego dowodu dla projektowanego kontrastu. |
| [Sadeghi i in., 2026](https://doi.org/10.1016/j.jss.2026.112827) | Bliski precedens: eksperyment z wyjaśnieniami statycznymi i kontekstowymi w środowisku Smart Home (N=159); P02 zmienia prezentację funkcji, nie treść wyjaśnień. |
| [Room for Improvement, 2026](https://doi.org/10.1145/3810237) | Porównanie reprezentacji dashboardu przy różnych poziomach złożoności diagnostyki (N=36). P02 bada kontekstowe wyróżnianie funkcji przy równoważnej treści, nie diagnostykę awarii. |
| [Wang, 2026](https://econpapers.repec.org/article/iggjmhci0/v_3a17_3ay_3a2026_3ai_3a1_3ap_3a1-17.htm) | Bliski precedens adaptacyjnych rekomendacji oświetlenia w biurze; opis wskazuje na pomiar NASA-TLX. Pełny tekst wydawcy niedostępny w tym audycie. Nie przenosić wielkości efektu do obliczeń mocy. |

Odrębność w portfelu: odczytano karty projektów P01 (architektura i odporność), P03 (detekcja anomalii ADL), P04 (bezpieczna interpretacja poleceń), P06 (eskalacja alarmów), P07 (AR wobec 2D), P08 (pamięć prospektywna) oraz MSC-EYE-P04 (adaptacja na podstawie spojrzenia). P02 dotyczy wymagań umysłowych podczas obsługi funkcji w deterministycznym interfejsie 2D. Wspólne środowisko nie oznacza wspólnego estymandu. Odrębność robocza na poziomie dostępnych kart jest uzasadniona; nie potwierdzono niepublicznej proweniencji ani pełnego protokołu porównawczego. Nie deklarować pierwszeństwa w literaturze.

| Zależność | Stan odczytu i decyzja |
| --- | --- |
| app-carehome | UNAVAILABLE: odczyt metadanych zwrócił 404; brak podstaw do wnioskowania o nieistnieniu. |
| lib-adapt | Dostępna publiczna biblioteka Kotlin/JVM monitorująca stabilność; brak potwierdzonej integracji i dopasowania do P02. |
| lib-events | Dostępna publiczna biblioteka Python walidująca zdarzenia; kandydat, nie zweryfikowana integracja. |
| lib-sim | Dostępna publiczna biblioteka Python do symulacji deterministycznych; istniejący model nie jest symulatorem Smart Home. |
| lib-vlm | Dostępna dokumentacja architektury; brak deklarowanej implementacji. Nie jest wymagana dla deterministycznej manipulacji. |
| ST-06 | NOT_VERIFIED; stanowisko proponowane. |
| Protokół, liczebność, zgody | NOT_VERIFIED; study.yaml nie zawiera zatwierdzonej liczebności ani zamrożonego protokołu. |

Wykonalność: proponowany minimalny wariant to lokalne środowisko 2D, jawne reguły kontekstu, identyczny zbiór działań i treści, deterministyczny reset oraz replay. Nie wymaga usług płatnych, fizycznego IoT, VLM ani pomiarów biometrycznych. Nie potwierdzono działającej implementacji; jej wykonanie należy do T03. Podstawowy kontrast S/A przy stabilnych kontrolkach oraz dwóch poziomach złożoności należy zachować; warianty błędnej adaptacji i zmiennego układu mogą być osobnymi kontrastami tylko przy wykonalności. W T02 należy określić skalę, estymand, wagi scenariuszy, kryteria błędów i przerwanych prób oraz plan kalibracji i precyzji. Nie zakładać automatycznie reprezentatywności dla osób starszych.

Decyzja T01: **GO dla dalszego projektowania T02**, **NO-GO dla rekrutacji, pomiarów i twierdzeń o skuteczności**. Warunkami przed T04 są odbiór protokołu, testy T03, uzasadniona liczebność, ocena etyczna i organizacyjna oraz kwalifikacja stanowiska. Jeżeli nie da się zachować równoważnych działań lub rozdzielić trafności od zmiany układu, ograniczyć hipotezy przed pomiarami. Nie zmieniono statusu naukowego ani zgód.

Dowody techniczne: odczyt GitHub i źródeł publicznych; config/public-projects.json zawiera pustą listę projektów. Polecenie bootstrap audit-live nie zostało wykonane w uwierzytelnionym checkout; środowisko lokalne nie rozwiązuje adresu github.com. Nie raportuje się CURRENT/STALE dla nieprzypiętych zależności. Zmiana dokumentacyjna, bez danych uczestników i kodu wykonawczego. Wymagane kontrole CI na HEAD i rewizji merge pozostają do potwierdzenia przed integracją.
