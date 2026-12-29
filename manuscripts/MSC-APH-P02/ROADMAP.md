# MSC-APH-P02: plan realizacji

Status: IDEA_HOLD. Właściciel naukowy: Mateusz Pomianek. Kanoniczny opis: [study.md](study.md). Nie zebrano danych, nie zatwierdzono protokołu ani publikacji.

| Zadanie | Zależność | Status | Rezultat i kryterium odbioru | Dowód |
| --- | --- | --- | --- | --- |
| T01 | brak | PASS | Przegląd literatury i wykonalności dla pytania: Czy adaptacyjny dobór hierarchii wskazówek semantycznych i fonologicznych poprawia odroczone nazywanie względem stałej hierarchii wskazówek? Wskazać rzeczywiste źródła, wkład i odrębność oraz uzasadnić GO/NO-GO. | [Synteza T01](main.tex), [DOI](references.bib); GO naukowe warunkowe, metadane pięciu DOI uzupełnione; warunki wykonalności poniżej |
| T02 | T01 GO | PARTIAL | Zamrozić warunki porównania, definicję wskaźnika głównego (Poprawne samodzielne nazywanie po odroczeniu), plan analizy, liczebność lub liczbę replikacji, kryteria wyłączeń i bramki etyczne. Uzyskać właściwą decyzję właściciela. | [Wstępna kalibracja GLMM i SAP](study.md#kalibracja-i-analiza-wrażliwości-sap-wersja-robocza); [raport wrażliwości](study.md#wyniki-analizy-wrażliwości-e120); [częściowa ocena E1.22](study.md#e122-częściowa-ocena-projektu-na-podstawie-symulacji-e121); [audyt checkpointu i diagnostyka E1.22.1](study.md#e1221-audyt-checkpointu-i-diagnostyka-dopasowań); robocze kryteria poniżej; decyzja D4 i pełna optymalizacja portfela wymagane |
| T03 | T02 | NOT_RUN | Przygotować minimalne narzędzie pomiarowe i sprawdzić poprawność, dostępność oraz mechanizm przerwania na danych syntetycznych. Odbiór: testy na przypiętej wersji. | Brak |
| T04 | T03 | NOT_RUN | Po wymaganych zgodach przeprowadzić pilotaż wykonalności i zaktualizować parametry przed badaniem głównym. Odbiór: kompletna ewidencja i kryteria protokołu. | Brak |
| T05 | T04 | NOT_RUN | Po zatwierdzeniu protokołu i rekrutacji zebrać dane, wykonać analizę i zredagować manuskrypt. Odbiór: odtwarzalne wyniki, rzetelne wnioski, przegląd i kompilacja PDF. | Brak |

Następne zadanie: T02 (projekt roboczy protokołu, bez zamrożenia). Nie rozpoczynać pomiarów ani publikacji w ramach tego etapu.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** badanie lub walidacja metodologiczna zgodnie z zakresem zaakceptowanych dowodów. Bramka wejściowa: T05; kwalifikacja pomiaru nazywania, dostępności i bezpieczeństwa; dowody zgodne z zakresem treningu. Obecne odroczenie/HOLD pozostaje w mocy; kolejne etapy możliwe tylko po dopuszczeniu odpowiedniego zakresu przez właściciela.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

## T01: wykonalność i decyzja naukowa (2026-12-24)

GO warunkowe dla dalszego projektowania: krótkie bloki i przerwy, możliwość przerwania sesji, równy czas ekspozycji i rejestr dawki wskazówek, jednolita punktacja przez logopedę z zaślepieniem względem warunku, niezależny pomiar retencji. Dostępność populacji, współpraca kliniczna i tolerancja obciążenia niepotwierdzone. IDEA_HOLD pozostaje; brak zgody na rekrutację lub pomiary. Kompilacja niezweryfikowana. Kryterium merytoryczne T01 spełnione: źródła, wkład porównawczy, odrębność i warunkowe GO udokumentowane. Warunki kliniczne pozostają bramkami późniejszych etapów; kompilacja jest odrębną kontrolą techniczną.

## T02: robocze kryteria projektu

- Kontrast: dynamiczny dobór wskazówek semantycznych i fonologicznych na podstawie historii odpowiedzi versus stała hierarchia; równoważne zestawy pozycji, kolejność zrównoważona, równy czas treningu.
- Wskaźnik główny: binarna poprawność samodzielnego nazywania w odroczonym pomiarze; transfer oceniany osobno. Okno retencji i reguły punktacji wymagają uzgodnienia.
- Analiza: istniejący roboczy SAP GLMM z efektami osoby i pozycji; kandydat N=60 analizowalnych, bez ponownej kalibracji. Parametry i kryteria wyłączeń pozostają do odbioru.
- Bramki: ocena logopedyczna, dostępność, bezpieczeństwo, zgody i decyzja właściciela przed zamrożeniem protokołu. IDEA_HOLD bez zmian.

## T02: odbiór projektu roboczego

Audyt ryzyk i cztery decyzje właściciela D1–D4 zapisano w [study.md](study.md#t02-końcowy-audyt-projektu-roboczego). T02 PARTIAL: oczekuje decyzji dotyczących eksploracji, harmonogramu, dawki i kwalifikacji klinicznej oraz SAP/liczebności. Kandydackie parametry nie są zamrożone. IDEA_HOLD; T03 nie rozpoczynać przed odbiorem T02. Nie wykonano nowych symulacji ani pomiarów.


## T01/T02: korekta bibliografii i dowód techniczny (2026-12-24)

- [Python, Durand i Masson-Trottier (2025)](https://doi.org/10.1016/j.brainresbull.2025.111269): pełny tekst wydawcy, §§2.8, 4 i 4.1, potwierdza zakres PCA, zróżnicowanie procedur i brak syntezy ilościowej porównania terapii. Poprawiono niezgodny z DOI tytuł, autorów, tom i numer artykułu; nie wykorzystano niespójnych liczników procentowych z abstraktu.
- [Kendall i wsp. (2019)](https://pubmed.ncbi.nlm.nih.gov/31805247/): potwierdzono DOI z rekordu artykułu i zgodność zakresu RCT z abstraktem; pełny tekst wersji autorskiej zweryfikowano w kolejnym przebiegu (poniżej). [Shenoy i wsp.](https://doi.org/10.1080/02687038.2024.2401421): rok wydania zeszytu 2025, publikacja online 2024; skorygowano bibliografię.
- [CI 51483303266](https://github.com/MatPomGit/arc-neuro/actions/runs/51483303266): logi zadań [HEAD 159101060847](https://github.com/MatPomGit/arc-neuro/actions/runs/51483303266/job/159101060847) i [merge 159101061268](https://github.com/MatPomGit/arc-neuro/actions/runs/51483303266/job/159101061268) potwierdzają kompilację PDF APH-P02 w rewizjach odpowiednio `622f11f58154eafd4f0968535e7484a392da9f9a` i `85bd6d11457324dc66ea47021c1e03d4b24a3ff4`. Nie jest to dowód wizualnego odbioru ani wynik badania; po korekcie wymagane nowe CI.

T02 PARTIAL i IDEA_HOLD pozostają bez zmian. Nie rozstrzygano D1–D4, nie zmieniano harmonogramu, dawki, modelu ani kandydackiej liczebności.

## T02: kontrola zgodności projektu z generatorem

[CI 51493504841](https://github.com/MatPomGit/arc-neuro/actions/runs/51493504841) potwierdziło kompilację PDF po korektach bibliografii (HEAD 792414a53c1890549d39306cc36a8d7ebca42387, job 159134818766; merge 1401d9cb6c92fd9b5f366ad2be8a279f18166f48, job 159134819034). Zidentyfikowano rozbieżność mianowników: generator E1.18 ma 20 ocen retencji łącznie/osobę, tj. 10 na warunek; kandydackie 20 pozycji na warunek daje 40 ocen/osobę, a nie liczbę ekspozycji treningowych. Uzupełniono [kontrolę D4](study.md#t02-kontrola-mapowania-generatora-na-projekt-d4-nadal-otwarte) i tekst SAP. T02 PARTIAL, IDEA_HOLD; żadna z decyzji D1–D4 nie została rozstrzygnięta. Nowych symulacji, kwalifikacji próby ani pomiarów nie wykonano. Nowa rewizja wymaga CI.


## T01: weryfikacja pełnego tekstu Kendall (2019)

[Repozytorium University of Pretoria](https://repository.up.ac.za/bitstream/handle/2263/75004/Kendall_Phonomotor_2019.pdf#page=1), wersja autorska, tab. 5–7 i opis wyników s. 23–26: rozdzielenie transferu niepowiązanego (3,67/4,26 p.p., kontrast p=0,797) od powiązanego (4,23/5,06 p.p.), różnica między oceną między grupami a wewnątrz grup. Uzupełniono interpretację w manuskrypcie; nie przyjęto tych wartości jako efektu polityki adaptacyjnej, nie zatwierdzono żadnego D1–D4. Poprzedni CI 51499434548 (HEAD 035ffb32, merge d1afafc5) wykazał PASS PDF. T02 PARTIAL i IDEA_HOLD bez zmian. Nowe CI wymagane.
