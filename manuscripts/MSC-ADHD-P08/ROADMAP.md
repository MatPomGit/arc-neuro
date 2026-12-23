# ROADMAP — MSC-ADHD-P08 — Podłużny transfer uczenia regulacji poza grę

Kanoniczny rejestr zadań i dowodów; Issues tylko dla blokad, usterek i wspólnych zależności.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: [#45](https://github.com/MatPomGit/arc-neuro/issues/45), [MSC-ADHD-P01](../MSC-ADHD-P01/ROADMAP.md). Nie powielaj Issues ani nie zmieniaj statusu naukowego i zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P08 | Macierz dowodów i GO/NO-GO | brak | GO |
| T02 | Zdefiniować transfer poza grę, niezależne zadania i odroczone punkty pomiarowe. | Zapisane definicje, estymand i plan analizy | T01 GO | GO |
| T03 | Przygotować równoważne zadania i symulację retencji, utraty obserwacji oraz efektów praktyki. | Reprodukowalny kod Python, konfiguracja i testy | T02 | PARTIAL |
| T04 | Po wykonalności i zgodach zaplanować podłużne porównanie z kontrolą ekspozycji. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | BLOCKED |
| T05 | Oszacować transfer i trwałość z uwzględnieniem braków i powtarzanych pomiarów. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

T03 PARTIAL; badania i publikacja wymagają zgód.

## Ustalenia wstępne T01

Rekonstrukcja PR #107: pomiar po 14 dniach; brak dowodów kwalifikacji i pierwotnego zapisu Git. Nie zalicza T01.

## T01. Macierz dowodów i kwalifikacja (2026-12-02)

Kwerenda celowana, nie systematyczna, 2.12.2026. Log E2 niepełny. E4: wyszukiwarka i PubMed; identyfikatory 36331068, 36561637, 34539455, 25844638, 42199316, 39441503, 41260369; dodatkowo `Schultz 1605744 ADHD serious video games transfer 2005 2021`, `Westwood 2023 computerized cognitive training ADHD meta-analysis PMC10208955`, `Braingame Brian Dovis 2015 89 children placebo nonspecific effects training ADHD`, `The effectiveness of serious games for training of attention and executive functions follow-up 2026`, `RAGE Control anger control training 10 sessions two weeks final visit 34539455`. Bez formalnej oceny ryzyka błędu i niezależnej selekcji. PubMed 36331068: odczyt abstraktu. PubMed 25844638, 42199316, 34539455: niepełne strony; użyto indeksowanych abstraktów i fragmentów HTML PMC/wydawcy. Pozostałe źródła: rekordy i fragmenty, nie pełne teksty.

| Źródło | Dowód i ograniczenie |
| --- | --- |
| Barnett i Ceci (2002), [PMID 12081085](https://pubmed.ncbi.nlm.nih.gov/12081085/) | Taksonomia transferu: treść, kontekst i czas. Odroczenie nie dowodzi dalekiego transferu. |
| Bonanno i Burton (2013), [DOI](https://doi.org/10.1177/1745691613504116) | Elastyczność regulacji jako mechanizm; rama teoretyczna, nie dowód skuteczności treningu u dzieci z ADHD. |
| Westwood i in. (2023), [PMC10208955](https://pmc.ncbi.nlm.nih.gov/articles/PMC10208955/) | Metaanaliza RCT: ograniczone efekty kliniczne, wybrane korzyści odroczone, niewiele badań follow-up. |
| [PMID 36561637](https://pubmed.ncbi.nlm.nih.gov/36561637/) (2022) | RCT CET vs ICT, 94 dzieci 8–13 lat, poprawa w obu ramionach; rodzice bezpośrednio i po 2–4 mies., nauczyciele po 1–2 mies. Nie dowodzi przewagi nad nietrenowaniem. |
| [PMID 36331068](https://pubmed.ncbi.nlm.nih.gov/36331068/) (2023) | CET 25/ICT 29, wiek 8–12, pre/post. ICT przewyższa CET w trafności przełączania (d=0,63), szybkość tylko w jednym zadaniu; CET bez poprawy swoistego przełączania. Możliwe wspólne próby CET/ICT; nie liczyć jako niezależne replikacje bez sprawdzenia. Ujawniono patent i interes komercyjny. |
| [PMID 34539455](https://pubmed.ncbi.nlm.nih.gov/34539455/) (2021) | 40 osób 10–17 lat z problemami złości; ACT + RAGE-Control vs ACT + sham, 10 tygodni ACT, wizyta po 2 tygodniach ([PMC8440816](https://pmc.ncbi.nlm.nih.gov/articles/PMC8440816/)). Nie wyłącznie ADHD, nie samodzielna gra. |
| [PMID 39441503](https://pubmed.ncbi.nlm.nih.gov/39441503/) (2024 online) | RCT pilotażowe, 39 osób 7–17 lat ze zwiększoną złością, aktywna gra vs kontrolna. Po 3 miesiącach brak istotnej różnicy ramion mimo utrzymania poprawy w aktywnym. |
| MOON (2025), [DOI](https://doi.org/10.2196/59124) | RCT u leczonych farmakologicznie osób z ADHD; głównej hipotezy dotyczącej SDQ po 3 miesiącach nie potwierdzono. |
| Schultz i in. (2025), [DOI](https://doi.org/10.3389/fpsyt.2025.1605744) | 37 badań z lat 2005–2021, 22 gry, kwerenda 16.01.2025; największe efekty dalekiego transferu w badaniach o największym ryzyku bias. |
| [PMID 41260369](https://pubmed.ncbi.nlm.nih.gov/41260369/) (2026) | Metaanaliza CEFT raportuje efekty bezpośrednie, bliskie, dalekie i utrzymane; odmienne miary i agregacja nie rozstrzygają kontrastu P08. |
| [PMID 31760762](https://pubmed.ncbi.nlm.nih.gov/31760762/) i [PMID 18608222](https://pubmed.ncbi.nlm.nih.gov/18608222/) | Pamięć prospektywna w ADHD i skutki przerwań w rozwoju. Poprawne wznowienie nie jest swoistą miarą regulacji emocji. |
| Dovis i in. (2015), [PMC4386826](https://pmc.ncbi.nlm.nih.gov/articles/PMC4386826/) | Braingame Brian, RCT placebo, 89 dzieci. Daleki transfer do zachowania i EF wiązano przede wszystkim z nieswoistymi czynnikami interwencji. |
| Tommasi i in. (2026), [DOI](https://doi.org/10.3389/frcha.2026.1801077) | Przegląd gier u dzieci o różnych profilach rozwoju; ograniczony daleki transfer, jedno badanie z follow-up. Nie wyłącznie ADHD. |

### Odrębność i infrastruktura

E3: `f3a396c1154ec2c7366be820abf2aab4b1eef1b4`, [recenzja](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6144313903). E2: źródła ARC na rewizji `21211eeb84fb2bdfc8c8f99e8793799f7900d73f` (PR #112), main `13a51a9e9018313f85d8d7fdb938a6e1acff3009`. Katalog, study.md i study.yaml: IDEA/DEFER, brak zamrożenia protokołu. Main.tex proponuje właściwą następną czynność bez podpowiedzi w 30 s, po 14 dniach, z korektą o baseline. Historycznie study.md nie wskazywał miary; uzupełniono w T02.

- [SAP P01](../MSC-ADHD-P01/contracts/docs/core_statistical_analysis_plan.md) obejmuje niezależny transfer i model podłużny; [audyt miar](../MSC-ADHD-P01/contracts/docs/outcome_measure_audit.md): EDI Reactivity, kandydacki wynik informatorski. P08 proponuje wynik behawioralny po 14 dniach bez gry i wskazówek. Jeśli P01 obejmie ten kontrast, włączyć do P01 albo uzgodnić odrębny estymand i hierarchię analiz przed danymi. Wspólną próbę jawnie raportować.
- [AAL-P08](../MSC-AAL-P08/main.tex) bada rodzaj zewnętrznych przypomnień i realizację intencji w symulacji domowej. P08 ADHD bada uczenie strategii i odroczone wykonanie bez wskazówki. [P07](../MSC-ADHD-P07/main.tex): powrót w 30 s, lecz bezpośredni efekt mikrorandomizacji zmiana działania vs pauza zależnie od naprawialności. [P09](../MSC-ADHD-P09/main.tex): zgodność pomiaru czasu między urządzeniami i kontekstami, nie efekt treningu. P04 poza aktualnym katalogiem ARC Neuro (404); odrębność portfela niepotwierdzona.
- Publiczne repozytoria app-regulation-mobile, lib-adapt i lib-events istnieją wbrew historycznemu PLANNED_NOT_CREATED. Prototyp Android i biblioteki eksperymentalne; brak dowodów budowy, integracji i kwalifikacji ST-07. Projekt zadania offline w Pythonie możliwy bez danych osobowych.
- Issue [#45](https://github.com/MatPomGit/arc-neuro/issues/45) otwarte, bez dowodu zgód. Wymaga formalnej decyzji etycznej/naukowej, zgody opiekuna i assent, ochrony danych oraz procedur bezpieczeństwa. Bez rekrutacji, kontaktu z uczestnikami i akwizycji.

### Decyzja T01

GO dla koncepcyjnego T02 po odbiorze T01, NO-GO dla badań i twierdzeń o pierwszeństwie lub skuteczności klinicznej. T02: koncepcja transferu i analizy; 30 s i 14 dni kandydackie, bez zamrożenia.

E5 (2.12.2026): F01–F04 odebrane, GO tylko dla T02; odrębność P01/P08 warunkowa. [CI 46803700539](https://github.com/MatPomGit/arc-neuro/actions/runs/46803700539): HEAD `83ce2ac4df28fc9d0f0eb2b1d0b083a7e94cf586`, merge `cff64c7f730624b327dcbfcb396901a636dcd3c3`, oba PASS, SHA potwierdzone w logach. Audit-live UNAVAILABLE (DNS); walidatory lokalne NOT_RUN. R1, revert. IDEA/DEFER bez zmian; brak zgody na badania.

T02 E2/E4/E5 (2.12.2026): [projekt](study.md), [plan](study.yaml), [manuskrypt](main.tex), [F01–F05](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6145548795) odebrane koncepcyjnie, 0.2.1. GO dla T03 syntetycznego. [CI 46821854487](https://github.com/MatPomGit/arc-neuro/actions/runs/46821854487) dla `98bdd10a467e1dcda945771c58384c404c8c32ac`: kontrakt, budżety, unit tests i schema PASS; pełny CI IN_PROGRESS. Brak zgód, danych, N i zamrożenia. IDEA/DEFER.

T03: [kod](analysis/README.md), [wyniki](results/T03.md). IPW historycznie 23/23, 288/288 metod. [CI 46837601743](https://github.com/MatPomGit/arc-neuro/actions/runs/46837601743), f691f88: 26/26 PASS (F03/IPW). Kod odebrany; brak modelu spełniającego progi. F03/F05 PARTIAL, U03 NOT_RUN, T04–T06 BLOCKED.

E5 U06–U09 (2026-12-03): [CI](https://github.com/MatPomGit/arc-neuro/actions/runs/47110148554), `0f233e6c86fc40b7ca2685b80d4e49c821415030`: 29/29 testów P08, PDF PASS. Diagnostyka, metadane i ochrona zapisu PASS. U03 NOT_RUN; F03/F05 i T03 PARTIAL; T04–T06 BLOCKED. Progi i status naukowy bez zmian.

Decyzja projektowa 2026-12-13: GEE no RE jako kandydat kolejnej kwalifikacji, bez zamrożenia i bez zmiany wcześniejszych wyników. Szczegóły main.tex i study.yaml. Bez nowej walidacji, zamrożenia i zgód.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** badanie lub walidacja metodologiczna zgodnie z zakresem zaakceptowanych dowodów. Bramka wejściowa: T06; transfer i trwałość z uwzględnieniem braków i powtarzanych pomiarów. Obecne odroczenie/HOLD pozostaje w mocy; kolejne etapy możliwe tylko po dopuszczeniu odpowiedniego zakresu przez właściciela.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
