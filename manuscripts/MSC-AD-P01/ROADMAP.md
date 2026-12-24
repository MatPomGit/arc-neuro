# MSC-AD-P01: plan realizacji

Status: IDEA_HOLD. Właściciel naukowy: Mateusz Pomianek. Kanoniczny opis: [study.md](study.md). Nie zebrano danych, nie zatwierdzono protokołu ani publikacji.

| Zadanie | Zależność | Status | Rezultat i kryterium odbioru | Dowód |
| --- | --- | --- | --- | --- |
| T01 | brak | GO | Przegląd literatury i wykonalności dla pytania: Czy spersonalizowane wskazówki kontekstowe poprawiają realizację odroczonych intencji względem neutralnych przypomnień i wspomagają odtwarzanie kontekstu zdarzeń? Wskazać rzeczywiste źródła, wkład i odrębność oraz uzasadnić GO/NO-GO. | [Przegląd i wykonalność T01](study.md#t01--ukierunkowany-przegląd-i-wykonalność-2026-12-24), GO dokumentacyjne; HOLD bez zmian. |
| T02 | T01 GO | BLOCKED | Zamrozić warunki porównania, definicję wskaźnika głównego (Poprawna realizacja odroczonych intencji), plan analizy, liczebność lub liczbę replikacji, kryteria wyłączeń i bramki etyczne. Uzyskać właściwą decyzję właściciela. | [Wstępna kalibracja GLMM i SAP](study.md#kalibracja-i-analiza-wrażliwości-sap-wersja-robocza); [raport wrażliwości](study.md#wyniki-analizy-wrażliwości-e120); E1.2–E1.9: projekt operacyjny, SAP, parametry, audyt i specyfikacja kalibracji zapisane w study.md. E1.18 potwierdzone; E1.21 JSON bez AD-P01. Checkpoint SQLite: blob 40376441b76ea759b993ed6a1966785b34a519b2; integralność, SHA-256 i zakres AD-P01 niezweryfikowane z powodu braku dostępu do lokalnego audytu. Nie powtarzać symulacji ani transferu. Odbiór oczekuje na zgodną kalibrację, ocenę kliniczną i decyzję właściciela |
| T03 | T02 | NOT_RUN | Przygotować minimalne narzędzie pomiarowe i sprawdzić poprawność, dostępność oraz mechanizm przerwania na danych syntetycznych. Odbiór: testy na przypiętej wersji. | Brak |
| T04 | T03 | NOT_RUN | Po wymaganych zgodach przeprowadzić pilotaż wykonalności i zaktualizować parametry przed badaniem głównym. Odbiór: kompletna ewidencja i kryteria protokołu. | Brak |
| T05 | T04 | NOT_RUN | Po zatwierdzeniu protokołu i rekrutacji zebrać dane, wykonać analizę i zredagować manuskrypt. Odbiór: odtwarzalne wyniki, rzetelne wnioski, przegląd i kompilacja PDF. | Brak |

Następne zadanie: T02 (rozstrzygnięcie parametrów przed zamrożeniem). N=60 przy beta=0,4 wyłącznie referencyjne; 20 prób jako kandydat techniczny. Właściciel wraz z zespołem klinicznym musi zaakceptować minimalny istotny efekt, obciążenie i kryteria kwalifikacji; następnie potwierdzić moc dla zgodnego generatora. Nie utożsamiać GO T01 z akceptacją T02. Nie rozpoczynać pomiarów ani publikacji w ramach tego etapu.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** badanie lub walidacja metodologiczna zgodnie z zakresem zaakceptowanych dowodów. Bramka wejściowa: T05; kwalifikacja narzędzia, pomiary pamięci i wnioski ograniczone do faktycznego protokołu. Obecne odroczenie/HOLD pozostaje w mocy; kolejne etapy możliwe tylko po dopuszczeniu odpowiedniego zakresu przez właściciela.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
