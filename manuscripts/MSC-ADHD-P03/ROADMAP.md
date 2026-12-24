# ROADMAP — MSC-ADHD-P03 — Wpływ obustronnej stymulacji słuchowej na regulację

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: niniejszy plan. Sprawdź bieżący stan i dowody przed wykonaniem; nie powielaj Issues. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-P03 | Macierz dowodów i GO/NO-GO | brak | COMPLETED |
| T02 | Zdefiniować obustronną stymulację i akustycznie dopasowaną kontrolę; ustalić tolerancję, kolejność i efekt carryover. | Zapisane definicje, estymand i plan analizy | T01 GO | COMPLETED |
| T03 | Zweryfikować fizyczne odtwarzanie, poziomy dźwięku i synchronizację zdarzeń niezależnie od efektu psychologicznego. | Reprodukowalny kod Python, konfiguracja i testy | T02 | BLOCKED |
| T04 | Po zgodach przeprowadzić kontrbalansowany pilotaż z regułami przerwania. | Raport wykonalności lub walidacji, jawne bramki i zgody | T03 | BLOCKED |
| T05 | Oszacować kontrast recovery i wpływ kolejności; nie interpretować jako skuteczności klinicznej. | Wyniki z niepewnością, ograniczenia i analiza wrażliwości | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T03, pomiary fizyczne po autoryzacji. T01/T02 odebrane projektowo. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Ustalenia wstępne T01/T1 (2026-11-30/12-01)

Wstępne T01: GO dokumentacyjne, NO-GO ekspozycji; pełna historyczna macierz niedostępna. Audyt poniżej.

## Kryteria szczegółowe zachowane w konsolidacji

- bilateral audio study design: Specify acoustic matching, counterbalancing, tolerability and safety controls. Validate physical playback separately from psychological outcomes.

Kryteria realizowane w T02–T04.


## T01. Macierz dowodów E1 (2026-12-03)

Audyt celowany, nie przegląd systematyczny. Rewizja źródłowa: `c32fa6785acf5377c427fc3b22c6372d684db2e4`. Wyszukiwanie: ADHD/szum, BLS/EMDR/pamięć robocza, WHO/ITU. Odczyt streszczeń i dokumentacji, bez formalnej oceny ryzyka bias.

| Dowód | Wniosek i granica przenoszenia |
| --- | --- |
| [PMID 38428577](https://pubmed.ncbi.nlm.nih.gov/38428577/) | Metaanaliza 13 badań, 335 uczestników: niewielki efekt szumu białego/różowego na wykonanie zadań w ADHD lub przy problemach uwagowych; nie testuje naprzemienności ani recovery. |
| [PMID 21147478](https://pubmed.ncbi.nlm.nih.gov/21147478/), [PMID 23174428](https://pubmed.ncbi.nlm.nih.gov/23174428/) | Wyniki nie uzasadniają równoważności bodźców słuchowych i ruchów oczu; mechanizm pamięci roboczej pozostaje hipotezą. |
| [PMID 25165974](https://pubmed.ncbi.nlm.nih.gov/25165974/), [PMID 32271126](https://pubmed.ncbi.nlm.nih.gov/32271126/) | Badania mechanizmów emocjonalnych i neuronalnych związanych z naprzemiennym dźwiękiem; pośrednie względem dzieci z ADHD, bez dowodu skuteczności klinicznej P03. |
| [ITU H.870](https://www.itu.int/rec/T-REC-H.870-202203-I/en), [H.872](https://www.itu.int/epublications/publication/itu-t-h-872-2024-10-safe-listening-for-video-gameplay-and-esports) | Ramy bezpieczeństwa odsłuchu i dozymetrii; nie zastępują kwalifikacji słuchawek, tolerancji indywidualnej i zgody etycznej. |
| [Model](sections/02_experimental_model.tex), [analiza](sections/04_analysis.tex), [randomizacja](sections/04a_randomization_sensitivity.tex) | A-B: kontrast naprzemienności; B-C: dźwięk/rytm łącznie. Estymand RMST ważony uczestnikiem; stop bezpieczeństwa jako zdarzenie złożone, brak telemetrii odrębnie. Wymaga zamrożenia definicji, horyzontu i planu analizy. |
| [Kontrola](contracts/docs/active_control_specification.md), [telemetria](contracts/docs/telemetry_specification.md), [bezpieczeństwo](contracts/docs/safety_interaction_rules.md) | Kontrakty wspólne nie potwierdzają fizycznej gotowości ani izolacji kontrastu A-B. Kontrola P01 nie jest kontrolą akustyczną P03. |

### Odrębność wewnętrzna

P01: mechanizm zamkniętej pętli i wspólny pomiar recovery; P02: inkrementalna predykcja z mimiki; P05: synchronizacja EEG; P06: przyrost predykcji multimodalnej; P07: dobór strategii zależnie od kontekstu; P08: transfer poza grę. P03 izoluje manipulację akustyczną, nie waliduje predyktora ani transferu. Wspólne zdarzenia i uczestnicy nie stanowią niezależnej replikacji. P04: study.md niedostępny w sprawdzanej rewizji (404); odrębność względem P04 wymaga uzupełnienia. Nowość globalna niepotwierdzona; w celowanym wyszukiwaniu nie zidentyfikowano bezpośredniego badania identycznego kontrastu i populacji, co nie dowodzi jego nieistnienia.

### Wykonalność i decyzja

GO warunkowe dla opracowania protokołu, NO-GO dla ekspozycji uczestników i interpretacji klinicznej. P04 stanowi ograniczenie historycznej proweniencji. Przed ekspozycją: kwalifikacja urządzeń, pomiar energii per kanał i poziomów fizycznych, dopasowanie rytmu i saliencji, kontrola kolejności i washout, reguły stop, pilotaż techniczny i odpowiednie zgody. Różnice nieusuwalne w przestrzennej percepcji dźwięku ograniczają interpretację A-B do konkretnego wzorca, nie do abstrakcyjnego mechanizmu półkulowego. Stan historyczny E1; audit-live UNAVAILABLE.


## T01. Weryfikacja E2 (2026-12-03)

Weryfikacja publicznych rekordów PubMed: wszystkie pięć PMID z E1 odpowiada opisanej tematyce. PMID 38428577 dotyczy wykonania zadań, 21147478 porównania obciążenia pamięci roboczej, 23174428 wydobywania wspomnień, 25165974 aktywacji neuronalnej, 32271126 łączności funkcjonalnej. Wnioski ograniczono do streszczeń; żadna z tych prac nie potwierdza skuteczności klinicznej P03. Oficjalne standardy: [H.870 (2022)](https://www.itu.int/rec/T-REC-H.870-202203-I/en), [H.872 (2024)](https://www.itu.int/rec/T-REC-H.872-202410-I/en).

Dodatkowo [PMID 40731084](https://pubmed.ncbi.nlm.nih.gov/40731084/): porównanie szumu i tonu dotyczy neuronalnego szumu 1/f; uzasadnia kontrolę alternatywnych mechanizmów, nie potwierdza efektu recovery u dzieci. [PMID 16899965](https://pubmed.ncbi.nlm.nih.gov/16899965/): pilotaż porównania typów stymulacji w PTSD, złożona manipulacja słuchowo-kinestetyczna; ograniczona przenoszalność.

Odrębność rozszerzona na wszystkie pozycje MSC-ADHD obecne w katalogu sprawdzanej rewizji: P09 bada zgodność pomiaru między kontekstami, P10 metody wnioskowania przy cenzorowaniu, R01 przegląd miar recovery, R02 przegląd EEG, S02 schemat zdarzeń i replay. P03 nie przedstawia wspólnych metod jako własnej nowości. P04 nie figuruje w katalogu; cztery ścieżki jego dokumentacji zwróciły 404. P09 zawiera historyczne odwołanie do P04. Nie ustalono przyczyny braku ani odrębności historycznej; nie jest to dowód usunięcia. Porównanie z aktualnym katalogiem kompletne na poziomie zakresów, nie pełna kontrola historycznej proweniencji.

Decyzja projektowa: warunkowe GO dla T02 po odbiorze T01, pod warunkiem zachowania rozdziału efektu konkretnego wzorca stereo od hipotez neuronalnych. NO-GO dla ekspozycji. W E3 sprawdzono formalny plan, ślady P04 i dostępność zależności. Nie wymagać odtworzenia nieistniejącej pozycji katalogu jako warunku samego projektu. Stan historyczny E2.

## T01. E3 (2026-12-03)

Na HEAD 65ab0d0dcb71bcc221253d432828ba0288549e65 potwierdzono istnienie app-regulation-mobile, lib-adapt i lib-events; integracja i gotowość pozostają NOT_VERIFIED. Skorygowano study.md i paper.json. study.yaml zgodny z A-B, RMST i A/B/C; brak zamrożenia, liczebności i kwalifikacji. Wyszukiwanie commitów P04 bez wyniku; brak w aktualnym katalogu, historia UNAVAILABLE. PMID z E1/E2 zweryfikowane w E4. GO dokumentacyjne, NO-GO ekspozycji. CI poprzedniego HEAD w toku; audit-live UNAVAILABLE. Stan historyczny E3.

E4: Herkt (2014), n=22 zdrowe kobiety, porównanie A/B/C, fMRI; Rousseau (2020), n=38 zdrowych osób, wygaszanie lęku, fMRI. Brak dowodu klinicznego ADHD. [PMID 39034029](https://pubmed.ncbi.nlm.nih.gov/39034029/) dotyczy poprawy wykonania zadania dla szumu i tonu. GO projektowe.

E5 (2026-12-03): odbiór dokumentacyjny T01: macierz, odrębność aktualnego katalogu, wykonalność i GO/NO-GO spełnione; P04 historycznie UNAVAILABLE, bez twierdzenia o pełnej nowości. GO dla T02; NO-GO ekspozycji. CI nieodebrane; audit-live UNAVAILABLE. Historycznie T03–T06 zablokowane.

T02 E5: [symulacja](analysis/t02_bounds_simulation.py), 4500 prób, 499 bootstrap; pokrycie pełnych danych 91,6–93,2%, braki 100%; granice prób 4500/4500. Bootstrap eksploracyjny, konserwatywna bramka Hoeffdinga w planie. Odbiór projektu, nie zamrożenie. T03 GO techniczne; ekspozycja NO-GO.

T03 E5: [walidacja](analysis/t03_validation.md), zapis E4 10/10 testów cyfrowych, zgodne blob SHA. PARTIAL; brak fizycznego SPL, przesłuchu i synchronizacji. T03 BLOCKED do pomiarów, T04–T06 BLOCKED. CI 47006254051 anulowane. PR #113 scalony; późniejsze CI [47051058422](https://github.com/MatPomGit/arc-neuro/actions/runs/47051058422) na HEAD `9b9e2ff852485f9a65a40c5cad980ba210fd3a31`: kontrole HEAD i merge PASS. Na `main` SHA `0f233e6c86fc40b7ca2685b80d4e49c821415030` potwierdzono zgodność wszystkich trzech blobów T03 z E4; [CI 47110148554, job 144266442445](https://github.com/MatPomGit/arc-neuro/actions/runs/47110148554/job/144266442445): 10/10 testów T03 PASS, PDF P03 PASS. Dowód cyfrowy, nie kwalifikacja fizyczna. T03 nadal PARTIAL/BLOCKED; NO-GO ekspozycji.


T03 (2026-12-13): dodano [ewaluator odbioru liczbowego](analysis/t03_acceptance.py) i [regresję](analysis/test_t03_acceptance.py). 7/7 lokalnych testów na danych sztucznych; [reguła i granice](analysis/t03_validation.md). Stan zadania bez zmian: brak fizycznych pomiarów, zatwierdzonych limitów oraz autoryzacji. CI nowego HEAD wymaga weryfikacji.



T03 (2026-12-24): zweryfikowano historyczne [CI 49105372998](https://github.com/MatPomGit/arc-neuro/actions/runs/49105372998): HEAD `aacaff8c1eed1b161e090bf53bfd95cac0c36f95` (job 151052669172) i próbny merge `d4a2fdbd624ebc93eb23f9ca7a72f56269c44efc` (job 151052668932) PASS; logi obu potwierdzają 7/7 testów ewaluatora i PDF P03 PASS. Bloby kodu `d3c68c074daa3aa1d47e26e419abe748b5453035` i testów `41ac6d18dc32ec9d85c74cc9a8816a517bc97213` zgodne na obu rewizjach i main `e1334be3677bffa861c36adf25090d824f523a15`. PR #140 scalony 2026-12-13, merge SHA `37b6a623b505f2b84caeb06e572eeb55f3fae542`. Dowód historyczny, nie CI nowego HEAD ani kwalifikacja fizyczna. T03 PARTIAL/BLOCKED, ekspozycja NO-GO. Uzupełniono [agregację zadeklarowanych powtórzeń](analysis/t03_validation.md#agregacja-powtórzeń-i-regresja-2026-12-24) oraz 23/23 testy offline PASS; naruszenie nie znika po uśrednieniu, brak powtórzenia nie oznacza PASS.

## Ścieżka publikacyjna do zgłoszenia

**Zakres:** badanie lub walidacja metodologiczna zgodnie z zakresem zaakceptowanych dowodów. Bramka wejściowa: T06; kontrast recovery i kolejność; bez interpretacji jako skuteczności klinicznej. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

Kontrola 2026-12-24: [specyfikacja dokumentacji pomiarowej](analysis/t03_validation.md#specyfikacja-odbioru-dokumentacji-pomiarowej-2026-12-24) oraz historyczny CI 51493392346 na dokładnym wcześniejszym HEAD i merge, 23/23 testy i PDF PASS w obu jobach. T03 PARTIAL/BLOCKED, ekspozycja NO-GO; żadnych nowych pomiarów ani limitów.
