# ROADMAP — MSC-ADHD-P08 — Podłużny transfer uczenia regulacji poza grę

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: [#45](https://github.com/MatPomGit/arc-neuro/issues/45), [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md), [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md), [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md), [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md), [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md). Sprawdź bieżący stan i dowody przed wykonaniem; nie powielaj Issues. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P08 | Macierz dowodów i GO/NO-GO | brak | REVIEW_PENDING |
| T02 | Zdefiniować transfer poza grę, niezależne zadania i odroczone punkty pomiarowe. | Zapisane definicje, estymand i plan analizy | T01 GO | BLOCKED |
| T03 | Przygotować równoważne zadania i symulację retencji, utraty obserwacji oraz efektów praktyki. | Reprodukowalny kod Python, konfiguracja i testy | T02 | BLOCKED |
| T04 | Po wykonalności i zgodach zaplanować podłużne porównanie z kontrolą ekspozycji. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | BLOCKED |
| T05 | Oszacować transfer i trwałość z uwzględnieniem braków i powtarzanych pomiarów. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: odbiór macierzy T01; T02 po pozytywnym odbiorze. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Ustalenia wstępne T01 (2026-11-30/12-01)

Wstępnie wskazano odrębność P08 wobec P01 poprzez behawioralny transfer umiejętności regulacji poza grę, z kandydackim odroczonym pomiarem po 14 dniach. Niezależne zadanie transferowe, wykonalność infrastruktury, odrębność literaturowa i zgody etyczne pozostają niepotwierdzone. T01 otwarte; IDEA/DEFER bez zmian, bez aktywacji badań. Termin pomiaru jest propozycją, nie zamrożonym protokołem.

Rekonstrukcja z zachowanego streszczenia odpowiedzi z 30 listopada 2026 r., pominiętego w PR #107. Brak oryginalnego zapisu Git i pełnej macierzy dowodów; nie stanowi zaliczenia T01.


## T01. Macierz dowodów i kwalifikacja (2026-12-02)

Kwerenda celowana, nie systematyczna: 2 grudnia 2026 r., wyszukiwarka internetowa, rekordy PubMed, fragmenty wydawców/PMC. Zapytania: `ADHD children game emotion regulation training transfer follow up randomized trial RAGE Control Mightier`; `ADHD executive function cognitive training far transfer follow up randomized meta analysis children computerized training Westwood 2023`; `ADHD children game training transfer novel task interruption resumption follow up emotion regulation strategy`; `ADHD serious video games content analysis 2025 Kofler far transfer`; `ADHD computerized executive function training youth 41260369 sustained effects meta analysis results`. Dobór celowy, bez niezależnej selekcji i formalnej oceny bias. Odczyt pełnego tekstu Westwood u wydawcy i set shifting w PMC napotkał blokady; wykorzystano indeksowane fragmenty.

| Źródło | Dowód i ograniczenie |
| --- | --- |
| Barnett i Ceci (2002), [PMID 12081085](https://pubmed.ncbi.nlm.nih.gov/12081085/) | Taksonomia transferu: treść, kontekst i czas. Odroczenie nie dowodzi dalekiego transferu. |
| Bonanno i Burton (2013), [DOI](https://doi.org/10.1177/1745691613504116) | Elastyczność regulacji jako mechanizm; rama teoretyczna, nie dowód skuteczności treningu u dzieci z ADHD. |
| Westwood i in. (2023), [DOI](https://doi.org/10.1038/s41380-023-02000-7) | Metaanaliza RCT: ograniczone efekty kliniczne, wybrane korzyści odroczone, niewiele badań follow-up. |
| [PMID 36561637](https://pubmed.ncbi.nlm.nih.gov/36561637/) (2022) | RCT CET vs ICT, 94 dzieci 8–13 lat, poprawa względem baseline w obu ramionach, oceny rodziców/nauczycieli do 2–4 miesięcy. Nie dowodzi przewagi nad nietrenowaniem. |
| [PMID 36331068](https://pubmed.ncbi.nlm.nih.gov/36331068/) (2023) | RCT CET/ICT, poprawa trafności przełączania reguł i przewaga ICT w tej mierze. Obiektywny transfer, inny konstrukt niż samodzielny powrót po przerwaniu po 14 dniach. |
| [PMID 34539455](https://pubmed.ncbi.nlm.nih.gov/34539455/) (2021) | ACT + RAGE-Control vs ACT + sham, młodzież z problemami złości; follow-up do 2 tygodni, nie wyłącznie ADHD. Sam termin 14 dni nie jest nowością. |
| [PMID 39441503](https://pubmed.ncbi.nlm.nih.gov/39441503/) (2024 online) | RCT pilotażowe, 39 osób 7–17 lat ze zwiększoną złością, aktywna gra vs kontrolna. Po 3 miesiącach brak istotnej różnicy ramion mimo utrzymania poprawy w aktywnym. |
| MOON (2025), [DOI](https://doi.org/10.2196/59124) | RCT u leczonych farmakologicznie osób z ADHD; głównej hipotezy dotyczącej SDQ po 3 miesiącach nie potwierdzono. |
| Schultz i in. (2025), [DOI](https://doi.org/10.3389/fpsyt.2025.1605744) | Przegląd 37 badań, 22 gier; największe efekty dalekiego transferu w badaniach o największym ryzyku bias. |
| [PMID 41260369](https://pubmed.ncbi.nlm.nih.gov/41260369/) (2026) | Metaanaliza CEFT raportuje efekty bezpośrednie, bliskie, dalekie i utrzymane; odmienne miary i agregacja nie rozstrzygają kontrastu P08. |
| [PMID 31760762](https://pubmed.ncbi.nlm.nih.gov/31760762/) i [PMID 18608222](https://pubmed.ncbi.nlm.nih.gov/18608222/) | Pamięć prospektywna w ADHD i skutki przerwań w rozwoju. Poprawne wznowienie nie jest swoistą miarą regulacji emocji. |

### Odrębność i infrastruktura

Źródła ARC na rewizji `21211eeb84fb2bdfc8c8f99e8793799f7900d73f` (PR #112), main `13a51a9e9018313f85d8d7fdb938a6e1acff3009`. Katalog, study.md i study.yaml: IDEA/DEFER, brak zamrożenia protokołu. Main.tex proponuje właściwą następną czynność bez podpowiedzi w 30 s, po 14 dniach, z korektą o baseline. Study.md nadal nie wskazuje miary głównej; ujednolicić w T02.

- [SAP P01](../MSC-ADHD-P01/contracts/docs/core_statistical_analysis_plan.md) zawiera już niezależny transfer, przyszły wynik potwierdzający i model podłużny. [Audyt miar P01](../MSC-ADHD-P01/contracts/docs/outcome_measure_audit.md) wskazuje EDI Reactivity jako kandydacki wynik informatorski. P08 nie może przejąć tego samego głównego kontrastu i próby jako niezależnej publikacji. Potencjalna odrębność: osobny behawioralny wynik wznowienia w nowym zadaniu bez wskazówek i gry po 14 dniach. Jeśli P01 obejmie ten kontrast, włączyć go do P01 lub uzgodnić odrębny estymand i hierarchię analiz przed danymi. Wspólną próbę jawnie raportować.
- [AAL-P08](../MSC-AAL-P08/main.tex) bada rodzaj zewnętrznych przypomnień i realizację intencji w symulacji domowej. P08 ADHD bada uczenie strategii i odroczone wykonanie bez wskazówki. Karta ADHD-P04 niedostępna w tym repo (404); pełna odrębność portfolio niepotwierdzona.
- Publiczne repozytoria [app-regulation-mobile](https://github.com/MatPomGit/app-regulation-mobile), [lib-adapt](https://github.com/MatPomGit/lib-adapt) i [lib-events](https://github.com/MatPomGit/lib-events) istnieją (metadane, README), wbrew historycznemu PLANNED_NOT_CREATED. Prototyp Android bez potwierdzenia budowy i urządzeń; biblioteki eksperymentalne, integracja niepotwierdzona. ST-07 NOT_VERIFIED. Projekt zadania offline w Pythonie możliwy bez danych osobowych; nie dowodzi gotowości do badań.
- Issue [#45](https://github.com/MatPomGit/arc-neuro/issues/45) otwarte, bez dowodu zgód. Wymaga formalnej decyzji etycznej/naukowej, zgody opiekuna i assent, ochrony danych oraz procedur bezpieczeństwa. Bez rekrutacji, kontaktu z uczestnikami i akwizycji.

### Decyzja T01

Warunkowe GO dla dokumentacyjnego T02 po pozytywnym odbiorze T01, NO-GO dla badań i twierdzeń o pierwszeństwie lub skuteczności klinicznej. W T02 ustalić granicę P01/P08, populację, główny kontrast ITT na poziomie osoby (marginalna różnica prawdopodobieństw poprawnego wznowienia), równoważne nowe zadania, brak podpowiedzi, pomiar wyjściowy i odroczony; uzasadnić 14 dni i próg 30 s. Oddzielić retencję od generalizacji i efektu powtórnego testowania; kontrolować ekspozycję, trudność, oczekiwania, leki, praktykę i braki obserwacji. Nie interpretować wyniku jako swoistej poprawy regulacji emocji bez dodatkowej walidacji. Brak pomiaru nie jest niepowodzeniem wznowienia. T02 niezamrożone.

E2: macierz i decyzja, ryzyko dokumentacyjne R1, wycofanie przez revert. Lokalny `git ls-remote`: błąd DNS; checkout, bootstrap audit-live i walidatory UNAVAILABLE/NOT_RUN. Odczyt API nie zastępuje pełnego audytu. T01 REVIEW_PENDING do E3; T02 BLOCKED. IDEA/DEFER bez zmian.
