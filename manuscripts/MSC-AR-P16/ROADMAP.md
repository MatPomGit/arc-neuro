# ROADMAP — MSC-AR-P16 — Paradoks emocjonalnej adaptacji: ochrona przed dyskomfortem a tolerancja frustracji

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Powiązane zadania: Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Przed realizacją odczytaj aktualny protokół, Issues i dowody; nie duplikuj istniejących prac. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-AR-P16 | Macierz dowodów i GO/NO-GO | brak | PASS |
| T02 | Zdefiniować paradoks ochrony przed dyskomfortem i tolerancję frustracji jako odrębne wyniki. | Jawne definicje i kryteria, zapisane w protokole | T01 GO | PASS |
| T03 | Przygotować równoważne warunki adaptacji i kontroli; ustalić granice bezpieczeństwa. | Reprodukowalna procedura, źródła lub kod Python i testy | T02 | PASS |
| T04 | Zaplanować pomiar transferu i odroczonej tolerancji bez celowego narażania na nadmierny stres. | Raport i dowody, wymagane zgody jeśli dotyczy | T03 | NOT_VERIFIED |
| T05 | Rozdzielić korzyść natychmiastową od kosztu późniejszego, z analizą niepewności. | Wyniki, niepewność i ograniczenia | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T04, projekt pomiaru transferu. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01: wstępna macierz dowodów (2026-12-03, E1)

| Źródło | Wniosek dla projektu | Ograniczenie |
| --- | --- | --- |
| Gross (1998), https://doi.org/10.1037/1089-2680.2.3.271 | Modyfikacja sytuacji jako regulacja emocji | Nie testuje transferu po wyłączeniu adaptacji |
| Bonanno i Burton (2013), https://doi.org/10.1177/1745691613504116 | Skuteczność regulacji zależy od kontekstu | Ramy teoretyczne, nie dowód H2 |
| Soderstrom i Bjork (2015), https://doi.org/10.1177/1745691615569000 | Bieżące wykonanie nie jest równoważne trwałemu uczeniu się | Analogia do transferu, nie bezpośredni dowód tolerancji frustracji |
| Leyro i in. (2010), https://pubmed.ncbi.nlm.nih.gov/20565169/ | Rozróżnienie deklarowanej i behawioralnej tolerancji dyskomfortu | Wznowienie zadania wymaga walidacji konstruktu |
| https://pubmed.ncbi.nlm.nih.gov/30475031/ | Behawioralny pomiar tolerancji frustracji jest możliwy | Nie waliduje proponowanego progu 30 s |
| https://doi.org/10.1016/j.lindif.2024.102517 | Adaptacja trudności nie gwarantuje przewagi transferu funkcji wykonawczych | Nie bada postulowanego paradoksu emocjonalnego |
| https://games.jmir.org/2026/1/e101438/ | Adaptacja emocjonalna i wykonaniowa może poprawiać doświadczenie podczas treningu | Nie potwierdza późniejszego kosztu po wyłączeniu adaptacji |

Przegląd celowany, niesystematyczny, na podstawie dostępnych opisów i abstraktów; brak podstaw do twierdzenia o pełnej nowości. Odrębność proponowana: kontrast dwóch polityk adaptacyjnych i wspólna próba po wyłączeniu wsparcia, a nie sama adaptacja trudności. Historyczne ograniczenie E1 dotyczące P08 i XR-IDEA-10 usunięto w E2; odrębność hipotez potwierdzono dokumentacyjnie. Audit-live UNAVAILABLE; ST-03 niezweryfikowane. Wykonalność koncepcyjna: prosty interfejs komputerowy, bez konieczności XR, z randomizacją, jednakowym zakłóceniem i pomiarem frustracji oraz wznowienia. Ryzyka: różna dawka treningu, kompetencje, motywacja, uczenie się, rezygnacja i arbitralny próg 30 s. Wymagane ograniczenie obciążenia, możliwość przerwania i zgoda przed rekrutacją. Wstępna decyzja: GO warunkowe wyłącznie dla dalszej oceny projektu; NO-GO dla akwizycji. T01 odebrano w E5. Nie zmieniono statusu naukowego ani zgód.

## T01: weryfikacja odrębności (E2, 2026-12-03)

Korekta ograniczenia z E1: MSC-AR-P08 należy do arc-xr. Odczyt [main.tex MSC-AR-P08](https://github.com/MatPomGit/arc-xr/blob/9aafd33d065e755e75a92426c9a3ca64c6e22161/manuscripts/MSC-AR-P08/main.tex) (blob 10104a7811a5c7a7dc0970474f44870f5444ba44) potwierdza kontrast adaptacji trudności ze stałym treningiem i pierwszorzędową poprawność nowego zadania po odroczeniu. MSC-AR-P16 porównuje dwie polityki adaptacyjne, a głównym wynikiem jest wznowienie działania po standaryzowanym zakłóceniu. Odrębność hipotez potwierdzona na poziomie dokumentacji, nie niezależność przyszłych danych. [Pierwotna koncepcja, pozycja 10](https://github.com/MatPomGit/arc-xr/blob/9aafd33d065e755e75a92426c9a3ca64c6e22161/docs/pomysly.md) odnaleziona w wyniku wyszukiwania treści: zgodność pytania o ochronę przed dyskomfortem i tolerancję frustracji.

Warunek rozróżnienia konstruktów: w T02 zdefiniować wznowienie jako zachowanie po zakłóceniu, osobno mierzyć poprawność wykonania i frustrację, uwzględnić kompetencje bazowe. Nie utożsamiać efektu polityki adaptacji z dowodem mechanizmu emocjonalnego; nie publikować tego samego wyniku jako niezależnych odkryć w P08 i P16. Wykonalność koncepcyjna PASS; gotowość sprzętu, audit-live i etyka niepotwierdzone. GO dla opracowania protokołu po odbiorze T01, NO-GO dla akwizycji. T01 odebrano w E5; bez zmiany statusu naukowego.

## T01: odpowiedź na recenzję E3 (E4.1, 2026-12-03)

Zsynchronizowano study.md z istniejącymi H1/H2 w main.tex i study.yaml. Macierz źródeł ma charakter celowany, niesystematyczny; identyfikatory i adekwatność wszystkich pozycji wymagają udokumentowanego odbioru E5. Żadne źródło nie dowodzi H2 bezpośrednio. GO wyłącznie dla opracowania protokołu po odbiorze T01: porównanie koncepcyjnie wykonalne, odrębność hipotez od P08 udokumentowana w E2. NO-GO dla rekrutacji, akwizycji i publikacji. Trafność konstruktu wymaga T02, bezpieczeństwo T03; gotowość sprzętu i audit-live niepotwierdzone. Nie zmieniono hipotez ani statusu naukowego.

## T01: odbiór E5 (2026-12-03)

Zweryfikowano siedem identyfikatorów macierzy w serwisach wydawców i PubMed; adekwatność pośrednia, brak dowodu H2. Przegląd celowany, nie systematyczny. Odczyt study.md, study.yaml i main.tex na SHA 7874d214168492368f9de3e9e72d10c813dbdb59 potwierdza zgodność proponowanego głównego wyniku i hipotez. Odrębność i proweniencja udokumentowane w E2. Kryterium T01 (macierz i decyzja) spełnione: PASS, GO wyłącznie dla T02; NO-GO dla akwizycji. Nie potwierdzono trafności konstruktu, aparatury, etyki ani pełnej nowości. Audit-live UNAVAILABLE. CI recenzowanej rewizji w toku, integracja nadal wymaga pozytywnych bramek dokładnego HEAD i merge oraz autoryzacji. Odbiór zadania dokumentacyjnego nie jest odbiorem integracji ani zmianą statusu naukowego.

## T02: projekt operacjonalizacji (E1, 2026-12-03)

W [study.md](study.md) zapisano kandydatów definicji H1 i H2, jednostkę analizy, kontrasty, klasyfikację zdarzenia w oknie 30 s oraz rozróżnienie niepowodzenia od braku obserwacji. Dowód zapisu: [commit f2d300e](https://github.com/MatPomGit/arc-neuro/commit/f2d300e788e242b4d80be96e4ee16ab6064965c0). Skala 0–10 jest propozycją, nie zwalidowanym instrumentem. T02 odebrano w E5. Bez zamrożenia protokołu, akwizycji i zmiany statusu naukowego.

## T02: synchronizacja (E2, 2026-12-03)

Uzupełniono [study.yaml](study.yaml) i [main.tex](main.tex) zgodnie z projektem T02 w study.md. Dowody: [plan formalny](https://github.com/MatPomGit/arc-neuro/commit/43dfb31c135d9d56c64d7cb17bd5c0edfdb4c0a0), [manuskrypt](https://github.com/MatPomGit/arc-neuro/commit/129545a0e171ec7e6d9f979b52e6dcb60774d40c). Zachowano hipotezy; populacja i liczebność pozostają nieustalone, protokół niezamrożony. T02 odebrano w E5. Kompilacja i CI niepotwierdzone.

## T02: odpowiedź na recenzję (E4, 2026-12-03)

Zsynchronizowano study.md, study.yaml i main.tex (0.1.2): rozdzielenie latencji i poprawności, pytanie H1, IUT oraz granice wrażliwości na braki. Właściciel naukowy jawny w study.md i study.yaml, autor zachowany w main.tex. Dowody: [opis](https://github.com/MatPomGit/arc-neuro/commit/d0c0ad2c08b1ca56b111635ca1b00ee29e8be497), [plan](https://github.com/MatPomGit/arc-neuro/commit/b61accc17ea3469537a6a1a25aa44afa7e2a985c), [manuskrypt](https://github.com/MatPomGit/arc-neuro/commit/f9f9b2c0f1b7c76618ca3549dc794419382b389e). T02 odebrano w E5; kompilacja, CI i audit-live niepotwierdzone. Bez zamrożenia protokołu i akwizycji.

## T02: odbiór E5 (2026-12-03)

Na SHA 53a89f3d89814436ef4f4b53c71f49196a8f1e0b potwierdzono zgodność definicji, kryteriów, estymandów, IUT i braków w study.md, study.yaml i main.tex. PASS dla projektu T02; odblokowano T03. Nie potwierdzono trafności empirycznej, zgód, kompilacji ani audit-live. CI recenzowanej rewizji w toku; integracja wymaga odrębnych bramek i autoryzacji.

## T03: E1 (2026-12-03)

[Projekt procedury i bezpieczeństwa](protocol/T03.md), commit `49caa1be482281284ba53bf6aab42cea09ed3487`. E2: [kod](protocol/policy.py), [testy](../../tests/test_msc_ar_p16_policy.py); E4: poprawiono stany końcowe i walidację, E5: 14/14 PASS lokalnie; odbiór T03, dowody w protokole. Bez zgody na akwizycję.
