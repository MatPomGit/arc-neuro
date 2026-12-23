# ROADMAP: MSC-AAL-P02. Redukcja obciążenia poznawczego dzięki kontekstowej adaptacji interfejsu Smart Home

Plan prospektywny: [projekt](study.md), [manuskrypt](main.tex). Brak zweryfikowanego dedykowanego Issue.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-AAL-P02 | Macierz dowodów i GO/NO-GO | brak | GO |
| T02 | Zdefiniować obciążenie poznawcze oraz kontekstową adaptację Smart Home; ustalić komparator statyczny. | Jawne definicje, estymand i protokół | T01 GO | PASS |
| T03 | Zbudować minimalny scenariusz zadaniowy z deterministycznym replay i kontrolą treści interfejsu. | Reprodukowalna procedura lub kod Python i testy | T02 | PASS |
| T04 | Pilotaż wykonalności i równoważności zadań, następnie badanie po zgodach. | Raport wykonalności, wymagane zgody i manifest dowodów | T03 | BLOCKED |
| T05 | Porównać obciążenie, błędy i czas; kontrolować kompromis szybkość–dokładność. | Wyniki z niepewnością i ograniczeniami | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

T04 (decyzje projektowe 13.12.2026, PR #130): [kalibracja](protocol/T04_calibration.md), [GUI, akwizycja i testy 22/22 PASS](study.md#t04-demonstrator-techniczny-09122026), 09.12.2026. [Kwalifikacja i plan danych](protocol/T04_qualification.md): procedura gotowa; 4/4 testy kwalifikacji PASS w CI #48247749315 (3 GUI pominięte). ST-06 NOT_VERIFIED. Badania z uczestnikami BLOCKED. T03 PASS techniczne: [kod](protocol/simulator.py), [testy](tests/test_simulator.py). T02 PASS dokumentacyjne: study.md, study.yaml, main.tex 0.1.11; przegląd E5 [SHA](https://github.com/MatPomGit/arc-neuro/commit/ff0a4e3f4a56cfac8167378e6a372c0268ebf0c9). CI osobno. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Ustalenia historyczne (2026-11-30 i 2026-12-01)

T01 wcześniej NOT_VERIFIED: pytanie, hipotezy i estymand; GO dokumentacyjne, NO-GO dla badań. Aktualny stan w tabeli.

## T01. Macierz dowodów i decyzja (2026-12-02)

Podstawa audytu: [rewizja bazowa](https://github.com/MatPomGit/arc-neuro/commit/13a51a9e9018313f85d8d7fdb938a6e1acff3009), main.tex, study.md, study.yaml, paper.json, references.bib i katalog. Stan badań pozostaje planned/concept. Kwerenda 02.12.2026: adaptive user interfaces accuracy predictability; smart home interface cognitive workload task complexity; context adaptive smart home interface mental demand; NASA-TLX mental demand. Wykorzystano publiczne rekordy i dostępne opisy; przegląd celowany, nie systematyczny ani pełnotekstowy.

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
| [Sadeghi i in., 2026](https://doi.org/10.1016/j.jss.2026.112827) | Wyjaśnienia statyczne i kontekstowe w Smart Home; P02 zmienia prezentację funkcji, nie treść wyjaśnień. |
| [Room for Improvement, 2026](https://doi.org/10.1145/3810237) | Reprezentacje panelu sterowania przy różnych poziomach złożoności diagnostyki; P02 bada wyróżnianie funkcji, nie diagnostykę awarii. |
| [Wang, 2026](https://econpapers.repec.org/article/iggjmhci0/v_3a17_3ay_3a2026_3ai_3a1_3ap_3a1-17.htm) | Adaptacyjny interfejs oświetlenia biura wobec ręcznego komparatora (36 pracowników; ogólny NASA-TLX). P02 rozdziela trafność, stabilność i złożoność przy równoważnych możliwościach działania. Nie przenosić wielkości efektu na mental demand ani na próbę domową. |

Odrębność: publiczne karty study.md, odczyt 02.12.2026: [MSC-AAL-P01](https://github.com/MatPomGit/arc-ai/blob/88c8f113544ca1639339d8d6396938e9265704e0/manuscripts/MSC-AAL-P01/study.md) (architektura); [MSC-AAL-P03](https://github.com/MatPomGit/arc-ai/blob/88c8f113544ca1639339d8d6396938e9265704e0/manuscripts/MSC-AAL-P03/study.md) (anomalie ADL); [MSC-AAL-P04](https://github.com/MatPomGit/arc-ai/blob/88c8f113544ca1639339d8d6396938e9265704e0/manuscripts/MSC-AAL-P04/study.md) (interpretacja poleceń); [MSC-AAL-P06](https://github.com/MatPomGit/arc-neuro/blob/13a51a9e9018313f85d8d7fdb938a6e1acff3009/manuscripts/MSC-AAL-P06/study.md) (eskalacja alarmów); [MSC-AAL-P07](https://github.com/MatPomGit/arc-xr/blob/9aafd33d065e755e75a92426c9a3ca64c6e22161/manuscripts/MSC-AAL-P07/study.md) (AR wobec 2D); [MSC-AAL-P08](https://github.com/MatPomGit/arc-neuro/blob/13a51a9e9018313f85d8d7fdb938a6e1acff3009/manuscripts/MSC-AAL-P08/study.md) (pamięć prospektywna); [MSC-EYE-P04](https://github.com/MatPomGit/arc-neuro/blob/13a51a9e9018313f85d8d7fdb938a6e1acff3009/manuscripts/MSC-EYE-P04/study.md) (adaptacja na podstawie spojrzenia). P02 bada wymagania umysłowe w interfejsie 2D. Odrębność robocza dotyczy kart; pełne protokoły i niepubliczna proweniencja pozostają niepotwierdzone. Nie deklarować pierwszeństwa w literaturze.

Publiczne README poniżej potwierdzają deklarowany zakres, nie działanie ani integrację.

| Zależność | Stan odczytu i decyzja |
| --- | --- |
| app-carehome | UNAVAILABLE (404); nie przesądza o istnieniu repozytorium. |
| [lib-adapt](https://github.com/MatPomGit/lib-adapt/blob/f35f59264a1ebadb63d6b699d3fe86c5e4476225/README.md) | Kotlin/JVM, monitoring stabilności; dopasowanie niepotwierdzone. |
| [lib-events](https://github.com/MatPomGit/lib-events/blob/786335535e7362626505e3dfe3a498d9ffd629ad/README.md) | Python, walidacja zdarzeń; kandydat. |
| [lib-sim](https://github.com/MatPomGit/lib-sim/blob/75f96262534efaaac9672c5bdeed96d56ebe9ad0/README.md) | Python, symulacje deterministyczne; model nie dotyczy Smart Home. |
| [lib-vlm](https://github.com/MatPomGit/lib-vlm/blob/46054b67bdce8325b705791020bb319d358491c8/README.md) | Architektura; deklarowany brak implementacji; zbędna dla podstawowego wariantu. |
| ST-06 | NOT_VERIFIED; stanowisko proponowane. |
| Protokół, liczebność, zgody | NOT_VERIFIED; study.yaml nie zawiera zatwierdzonej liczebności ani zamrożonego protokołu. |

Minimalny wariant: lokalne środowisko 2D, jawne reguły kontekstu, identyczne działania i treści, deterministyczny reset i odtwarzanie przebiegu. Bez płatnych usług, fizycznego IoT, VLM i biometrii. Implementacja niepotwierdzona; należy do T03. Zachować kontrast S/A przy stabilnych kontrolkach i dwóch poziomach złożoności; dodatkowe kontrasty zależą od wykonalności. W T02 ustalić skalę, estymand, wagi scenariuszy, kryteria błędów i przerwanych prób, kalibrację i precyzję. Nie zakładać reprezentatywności dla osób starszych.

Decyzja T01: **GO dla dokumentacyjnego T02**, **NO-GO dla rekrutacji, pomiarów i twierdzeń o skuteczności**. Przed T04: odbiór protokołu, testy T03, uzasadniona liczebność, ocena etyczna i organizacyjna oraz kwalifikacja stanowiska. Ograniczyć hipotezy, jeśli nie można zachować równoważnych działań lub rozdzielić trafności od zmiany układu. Status naukowy i zgody bez zmian.

Dowody: odczyt GitHub i źródeł publicznych. Pusty config/public-projects.json nie zastępuje walidacji zależności. Audit-live w uwierzytelnionym checkout: UNAVAILABLE. Nie przypisuje się CURRENT/STALE nieprzypiętym zależnościom. Bez danych uczestników i kodu wykonawczego. CI HEAD i merge wymagane przed integracją.

Odbiór zakresowy 02.12.2026: macierz, odrębność robocza, ograniczenia i decyzja zgodne z kryteriami T01; wcześniejsze F01–F04 odebrane statycznie. T01 GO dokumentacyjne. Pełny CI i E5 całego PR osobno.

## T03. Odbiór techniczny (2026-12-03)

[CI #47110148554, job 144266442445](https://github.com/MatPomGit/arc-neuro/actions/runs/47110148554/job/144266442445), dokładny SHA `0f233e6c86fc40b7ca2685b80d4e49c821415030`, Python 3.12.3: siedem testów symulatora PASS, kompilacja PDF PASS. Log potwierdza zgodność oczekiwanego i rzeczywistego SHA. Odbiór dotyczy deterministycznego modelu referencyjnego, nie GUI, równoważności psychometrycznej ani wyników empirycznych. T04 pozostaje BLOCKED dla badań z uczestnikami; przygotowanie kalibracji bez uczestników jest dopuszczalne. Zgody i status naukowy bez zmian.

## T04. Instrumentacja kwalifikacji (2026-12-09)

Schemat 2 raportu: rozdzielone odcinki programowe, kontrola dokładnego zbioru kluczy i znaczników czasu, testy regresyjne. Progi pozostają robocze, odbiór techniczny wymaga CI nowego HEAD oraz testów GUI. ST-06 NOT_VERIFIED; T04 BLOCKED dla uczestników.

## T04. Weryfikacja zachowanych czasów technicznych i CI (2026-12-09)

Podstawa: [main c6656df](https://github.com/MatPomGit/arc-neuro/commit/c6656df56d66cf6bd517f3889e135d3246dc7211), [zachowany CSV](results/T04_latency_ns.csv). Odczyt z dokładnego SHA; zgodność 4010 bajtów z Git blob `e99db03fffec12aad4185f993e36d6996779851f`, SHA-256 `dc64d136decbcfe9606057de2794f28f929f244836ccf9736a0771e2f65b9d4d`. Obliczenia Python, bez nowych pomiarów: 8 unikalnych komórek, wszystkie 480 zapisanych czasów dodatnie; 30 wartości na komórkę prostą i 90 na złożoną. p95 według nearest rank. Jednostka: ms.

| Scenariusz | Wariant | n | Mediana | p95 | Maksimum |
| --- | --- | ---: | ---: | ---: | ---: |
| simple_light | A | 30 | 2,283 | 2,906 | 13,022 |
| simple_light | S | 30 | 2,338 | 3,389 | 3,851 |
| simple_vent | A | 30 | 2,451 | 3,225 | 3,536 |
| simple_vent | S | 30 | 2,309 | 3,316 | 3,789 |
| complex_light | A | 90 | 2,287 | 3,069 | 3,750 |
| complex_light | S | 90 | 2,253 | 2,816 | 5,070 |
| complex_vent | A | 90 | 2,216 | 3,149 | 10,326 |
| complex_vent | S | 90 | 2,247 | 3,005 | 3,373 |

Różnice median A−S (w kolejności scenariuszy tabeli): −0,055; +0,142; +0,034; −0,031 ms. Wszystkie p95 poniżej 50 ms, wszystkie bezwzględne różnice median poniżej 10 ms w zachowanym zbiorze. To porównanie opisowe z roboczymi progami, nie decyzja kwalifikacyjna. CSV zawiera zagregowane listy czasów bez pełnych znaczników schematu 2, identyfikatorów i manifestu środowiska; na tej podstawie nie można potwierdzić dokładnego odcinka pomiarowego, braku utraty rekordów, kwalifikacji ST-06 ani fizycznej latencji. Liczba wartości oznacza pomiary kroków technicznych, nie uczestników ani niezależne obserwacje psychometryczne. Bez testowania hipotez H1/H2.

Odtworzenie (Python, z katalogu artykułu):
```python
import csv, hashlib, math, statistics
from pathlib import Path
raw = Path("results/T04_latency_ns.csv").read_bytes()
assert hashlib.sha256(raw).hexdigest() == "dc64d136decbcfe9606057de2794f28f929f244836ccf9736a0771e2f65b9d4d"
cells = {}
for row in csv.DictReader(raw.decode().splitlines()):
    key = row["scenario"], row["variant"]
    assert key not in cells
    v = sorted(map(int, row["duration_ns_by_block_then_step"].split()))
    assert len(v) == (30 if key[0].startswith("simple") else 90)
    assert min(v) > 0
    cells[key] = (len(v), statistics.median(v)/1e6,
                  v[math.ceil(.95*len(v))-1]/1e6, max(v)/1e6)
assert len(cells) == 8 and sum(v[0] for v in cells.values()) == 480
for key, summary in cells.items():
    print(key, summary)
for s in sorted({s for s, _ in cells}):
    print(s, cells[s, "A"][1] - cells[s, "S"][1])
```

Nowe dowody CI: [PR HEAD, job 148149561579](https://github.com/MatPomGit/arc-neuro/actions/runs/48259523306/job/148149561579), SHA `77836ce4d08ed9588f27b95c1bd39b0887c750ca`; [main po integracji, job 148150556547](https://github.com/MatPomGit/arc-neuro/actions/runs/48259811652/job/148150556547), SHA `c6656df56d66cf6bd517f3889e135d3246dc7211`. Logi potwierdzają zgodność expected/actual SHA, 7/7 testów qualification PASS, kompilację PDF PASS oraz 3 testy GUI SKIPPED (Tkinter unavailable) w obu rewizjach. PR #123 był już scalony w chwili odczytu. Nie wykonano nowych testów GUI: lokalne środowisko ma Xvfb/Tk, lecz pobranie pełnego checkoutu zakończyło się błędem DNS. T04 nadal BLOCKED dla uczestników, ST-06 NOT_VERIFIED. Następne konieczne dowody: testy GUI na przypiętej rewizji, pełny raport schematu 2 z kwalifikowanego stanowiska i zatwierdzenie warunków pilotażu.

## T04. Odbiór techniczny GUI w CI (2026-12-10)

[PR #125](https://github.com/MatPomGit/arc-neuro/pull/125), [job HEAD](https://github.com/MatPomGit/arc-neuro/actions/runs/48560749283/job/149202106202), SHA `b814dd224f231e9a0852cac7e44a74cb7e3ddab1`; [job rewizji integracyjnej](https://github.com/MatPomGit/arc-neuro/actions/runs/48560749283/job/149202105460), SHA `194c8a2a0a5f3a9f2b608752f87953d8349eeb7d`. W obu testach na izolowanym Ubuntu z Tk/Xvfb: 29/29 PASS, bez pominięć. To odbiór automatycznych testów GUI, a nie kwalifikacja stanowiska ani pomiar fizycznej latencji. ST-06 pozostaje NOT_VERIFIED, a T04 pozostaje BLOCKED dla uczestników do udokumentowania kwalifikacji i zatwierdzenia pilotażu.

## T04. Decyzje metodologiczne (2026-12-13)

[PR #130, decyzja właścicielska zlecona agentowi](https://github.com/MatPomGit/arc-neuro/pull/130#issuecomment-7670071620). Zaktualizowano kanoniczny [protokół](study.md), jego podsumowanie study.yaml, [kalibrację](protocol/T04_calibration.md), [kwalifikację](protocol/T04_qualification.md) i main.tex 0.1.13. Projektowo przyjęto pilotaż 16, plan główny 48 kompletnych / 56 rekrutowanych, próg 5 pkt, cel precyzji 90%, LMM z ustalonymi scenariuszami i reguły braków, kryteria pilotażu i progi techniczne. Ostateczne N, język skali, implementacja sesji, manifest ST-06 i wymagane zgody pozostają do weryfikacji. GO dla prac dokumentacyjno-technicznych bez uczestników; NO-GO dla rekrutacji i pomiarów. T04 nieukończone; T05 i T06 zależą od odbioru T04. Status naukowy i protocol_frozen=false bez zmian. CI i kompilacja nowego HEAD wymagają odrębnego odbioru.

## Aktualizacja decyzji liczebności (2026-12-13)
Projektowo pilotaż 20, rekrutacja główna 60, odniesienie co najmniej 48 kompletnych; ostatni blok 4 z jedną osobą na sekwencję i dwiema na rotację. Zastępuje wcześniejszy plan 16/56, bez zmiany historycznych wyników. Ostateczne N po symulacji docelowego LMM z brakami i częściowym blokiem; zgody i ST-06 nadal wymagane. [Kalibracja](protocol/T04_calibration.md). E4.0: techniczny generator allocation_schedule(n, seed) i testy pełnych/częściowych bloków dla 20/40/60, bez danych osób. Przed pilotażem zatwierdzić i utrwalić oddzielne ziarna oraz harmonogramy kohort, zabezpieczyć ukrycie przydziału i odebrać implementację sesji; CI i kwalifikacja nadal wymagane.

## T04. Partia LMM-01 (2026-12-14)

Generator allocation_schedule i jego testy już istnieją w main. Wykonano pierwszą partię projektowej symulacji REML uwzględniającą częściowy blok oraz braki: [kod](protocol/precision_lmm.py), [wynik](protocol/T04_precision_batch01.json), [interpretacja i ograniczenia](protocol/T04_calibration.md#partia-projektowa-lmm-01-2026-12-14). 58/60 udanych dopasowań, osiągnięcie roboczego celu w 19/20, 18/20 i 19/20 replikacji; parametry hipotetyczne i przybliżony CI Walda. Bez wyboru końcowego N. T04 nieukończone: techniczny odbiór sesji, ST-06, zgody, pilotaż i finalna kalibracja. Nie odblokowuje T05/T06.

## T04. Sesja techniczna (2026-12-14)

[Implementacja](protocol/session.py), [testy](tests/test_session.py), [dowody i reprodukcja](protocol/T04_qualification.md#7-techniczny-mechanizm-sesji-2026-12-14): 8/8 PASS lokalnie, wszystkie sloty Williamsa, cztery planowane próby, zapis przerwań i braków, granica przerwy 30 s oraz odzyskiwanie bez duplikatów. Mechanizm bez GUI i danych uczestników; pozostały GUI sesyjne, trening, ukrycie przydziału, język skali, zatwierdzenie danych, ST-06 i zgody. Pełny CI nowego HEAD wymagany. T04 nieukończone, status naukowy bez zmian. Partii LMM-01 nie powtarzano.

## T04. Integracja sesji z GUI (2026-12-14)

[Panel i Session](protocol/T04_qualification.md#8-integracja-sesji-z-gui-2026-12-14), [testy](tests/test_session_gui.py): 6/6 PASS lokalnie bez pominięć, cztery próby, stała geometria, odblokowanie po 30 s, oceny co 5 pkt/null, zamknięcie w trzech fazach, timeout, awaria transakcji i odzyskanie. Pełny CI nowego HEAD wymagany. Pozostają trening, ukrycie przydziału, język skali, plan danych, ST-06, zgody, pilotaż i finalna kalibracja. T04 nieukończone; LMM-01 bez zmian.

## T04. Wrażliwość precyzji GLS-01 (2026-12-20)

[Kalibracja i odtwarzanie](protocol/T04_calibration.md#t04-analiza-wrażliwości-precyzji-gls-01-2026-12-20), [wyniki](protocol/T04_precision_oracle01.json): 40 000 hipotetycznych układów przydziału i braków; 60 komórek wrażliwości. Przy SD 20 pkt i utracie 20% osób / 5% ocen model o znanej kowariancji wskazuje 100 zamiast 60 rekrutowanych jako najmniejszą rozpatrywaną liczebność spełniającą robocze kryterium. Nie jest to finalny dobór N. Manuskrypt 0.2.0, T04 bez zmiany statusu. Następny krok: odbiór treningu i ukrycia przydziału, weryfikacja języka Mental Demand, kwalifikacja ST-06 i zgody; po niezależnym pilotażu kalibracja docelowego REML z niepewnością parametrów oraz kontrolą pokrycia. Bez nowych danych empirycznych.


## E1.1–E1.6. Rozbudowa manuskryptu (2026-12-20)

Wersja 0.3.0: N=60 i niezależny pilotaż 20, bez dalszego doboru N (zastępuje wcześniejsze wskazania zwiększania N). E1.1: formalizacja kontekstu i mechanizmu selekcji; E1.2: model kosztów i warunków brzegowych; E1.3: architektura i maszyna stanów z niezmiennikami; E1.4: algorytm i scenariusze, dwie grafiki wektorowe w main.tex; E1.5: kowariancja LMM, interpretacja kontrastów i braków; E1.6: dyskusja, ograniczenia i bibliografia (15 źródeł). Bez modyfikacji hipotez, protokołu poza ustaleniem N, kodu demonstratora lub dowodów historycznych. Stan IDEA, protocol_frozen=false. Następny etap: E1.7 – kompilacja, kontrola wizualna i recenzja merytoryczna oraz kwalifikacja przed pilotażem; bez kolejnej optymalizacji N.


## E1.7. Pogłębienie podstaw naukowych i weryfikacja operacjonalizacji (2026-12-20)

Wersja 0.4.0. Pełne teksty sprawdzone w zakresie konkretnych twierdzeń (nie pełny przegląd systematyczny):

| Źródło i lokator | Zweryfikowana przesłanka i granica zastosowania |
| --- | --- |
| [Findlater i in. 2009](https://www.cs.ubc.ca/labs/edapt/papers/findlater2009.pdf), Study 2, Discussion, s. 1662–1663 | Wyróżnienie bez relokacji, preferencje i brak wyraźnej ogólnej przewagi czasowej względem statycznego menu; nie Mental Demand. |
| [Gajos i in. 2008](https://www.eecs.harvard.edu/~kgajos/papers/2008/kgajos-chi08-predictability.pdf), Experiment/Results, Table 1 | Trafność i przewidywalność jako różne manipulacje, 50/70%, satysfakcja i czas. Nie potwierdzają H1 w domu. |
| [Hollender i in. 2010](https://doi.org/10.1016/j.chb.2010.05.031), s. 1284–1285, rys. 1–2 | Rozróżnienie wymagań wynikających z narzędzia i zadania w dydaktyce; analogia do Smart Home, nie pomiar składowych obciążenia. |
| [Horvitz 1999](https://www.erichorvitz.com/chi99horvitz.pdf), Principles for mixed-initiative UI | Znaczenie niepewności intencji i kosztów automatycznej pomocy; inspiracja do osobnego modelu selekcji i korzyści netto. |
| [NASA-TLX v1.0](https://www.nasa.gov/wp-content/uploads/2026/03/nasa-tlx-v1-0-searchable-text-and-forms.pdf), dodatek A, s. 13, sekcja 2.3 | Definicja Mental Demand i kotwice; polski projekt instrukcji wymaga odbioru językowego. |

Rozwinięto formalizację i interpretację kontrastów oraz przygotowano roboczą instrukcję w T04_qualification.md. Poprzednia wersja 0.3.0: [CI #50659736928](https://github.com/MatPomGit/arc-neuro/actions/runs/50659736928), oba zadania HEAD/merge PASS, w tym kompilacja wszystkich szkiców i testy GUI. Nie dowodzi to poprawności wizualnej PDF ani wyników empirycznych. Ponowny CI dla 0.4.0 konieczny. N=60, pilotaż 20, brak optymalizacji N. Decyzja REVISE redakcyjna do odbioru składu, HOLD naukowa dla pomiarów do kwalifikacji, odbioru językowego i zgód. Następny etap E1.8: odbiór treningu/ukrycia przydziału i techniczna kwalifikacja przed pilotażem; bez uczestników do zatwierdzenia bramek.

## E1.8. Pomiar Mental Demand, aktualizacja źródeł (2026-12-21)

Wersja 0.5.0. Przegląd celowany, nie pełna walidacja językowa:
- ref19, [Zużewicz i in. (2014)](https://www.ciop.pl/CIOPPortalWAR/file/93221/zuzewicz2.pdf#page=39), strona tytułowa i s. 38 (PDF s. 2 i 39), dostęp do indeksowanego tekstu stron; bez bezpośredniego pobrania PDF. Potwierdza 21 poziomów i zakres wymagań umysłowych. Nie potwierdza parametrów psychometrycznych polskiej adaptacji.
- ref20, [Devos i in. (2020)](https://doi.org/10.3390/brainsci10120994), załączony pełny tekst, §2.2.3 i tabela 1. Pomiar bezpośrednio po n-back, 0–100 co 5, ICC 0,71–0,81 dla średniej sześciu wymiarów; brak transferu ICC/MDC na pojedynczy MD.
- ref21, Kapica (2025), ISBN 978-83-7373-468-5, załączony podręcznik, §3.2.1.1 i bibliografia. Odsyła do polskiej adaptacji; jej formularza i pełnych publikacji walidacyjnych nie zweryfikowano.

Zmieniono instrukcję i wyjaśniono punktację w main.tex, study.md, study.yaml i T04_qualification.md. Bez zmiany hipotez, estymandu, N=60, pilotażu 20, GUI ani bramek. Następny krok: pozyskać polski formularz, niezależny odbiór językowy, trening/ukrycie przydziału i kwalifikacja ST-06. T04 BLOCKED; HOLD dla pomiarów, REVISE redakcyjnie do odbioru PDF.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T06; obciążenie, błędy i czas z kontrolą kompromisu szybkość–dokładność. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
