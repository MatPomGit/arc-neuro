# ROADMAP — MSC-CR-P10

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować moderację efektu odroczonego transferu przez etap edukacji; wykazać odrębność wobec P02. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | PASS (GO projektowe) |
| T02 | Sprawdzić niezmienniczość wspólnej skali, równoważność zadań i moc dla interakcji. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | PASS (protokół i moc planistyczna; walidacja empiryczna oczekuje) |
| T03 | Opracować podłużny protokół z pomiarem wyjściowym, odroczonym i odrębnymi zgodami dla małoletnich. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | PARTIAL (audyt projektu zakończony; DEFER realizacji) |
| T04 | Oszacować interakcję etap edukacji × warunek, z niepewnością i analizą odpływu uczestników. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne działanie: T03, potwierdzenie zasobów przez właściciela (2600 + 1240 warunkowo, efekt 0,25 SD), kwalifikacja WLSMV w Pythonie i niezależna ocena ekspercka zgodnie z [audytem](protocol/audit_t03.md). Nie zlecać dalszych obliczeń bez nowych przesłanek. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01. Macierz dowodów i decyzja (2026-12-13)

Podstawa: main `37b6a623b505f2b84caeb06e572eeb55f3fae542`; odczyt study.md, study.yaml, main.tex, references.bib, paper.json P10 oraz study.md, ROADMAP.md i main.tex P02. Wyszukanie Issues MSC-CR-P10 nie zwróciło pozycji. Przegląd ukierunkowany, nie systematyczny; nie stanowi dowodu bezwzględnej nowości.

| Źródło (zweryfikowane metadane i treść indeksowana) | Znaczenie | Granica wnioskowania |
| --- | --- | --- |
| [Barnett i Ceci (2002)](https://doi.org/10.1037/0033-2909.128.4.612) | Rozdzielenie transferu według treści, kontekstu i czasu. | Nie bada AI ani moderacji edukacyjnej. |
| [Bastani i in. (2025)](https://doi.org/10.1073/pnas.2422633122) | Eksperyment szkolny z tutorami AI uzasadnia osobny pomiar bez narzędzia. | Matematyka i konkretny sposób wsparcia; nie rozstrzyga transferu osądu między etapami. |
| [Kuhn (1999)](https://doi.org/10.3102/0013189X028002016) | Rozwojowy model krytycznego myślenia uzasadnia hipotezę zróżnicowania osądu. | Nie wyznacza kierunku ani wielkości interakcji z AI. |
| [Long i Magerko (2020)](https://doi.org/10.1145/3313831.3376727) | Kompetencje AI literacy mogą wyjaśniać heterogeniczność. | Ramy kompetencji, nie dowód efektu przyczynowego. |
| [Putnick i Bornstein (2016)](https://doi.org/10.1016/j.dr.2016.06.004) | Niezmienniczość pomiaru jest warunkiem interpretacji porównań grupowych i podłużnych. | Nie potwierdza trafności projektowanej skali. |
| [Kestin i in. (2025)](https://doi.org/10.1038/s41598-025-97652-6) | Eksperyment akademicki z tutorem AI pokazuje znaczenie konstrukcji interwencji. | Inna populacja, domena i komparator; porównanie z Bastani nie identyfikuje moderacji przez etap edukacji. |
| P02: study.md, ROADMAP.md, main.tex | P02 bada odroczony efekt ekspozycji u dorosłych. | P02 nie identyfikuje interakcji szkolnego etapu edukacji z warunkiem. |

**Projektowy estymand i hipoteza.** Dwie uprzednio ustalone grupy: klasy VII–VIII szkoły podstawowej i klasy I–II szkoły ponadpodstawowej. W obrębie klas losowy przydział 1:1 do uczenia z tym samym ustandaryzowanym wsparciem AI lub bez AI, z porównywalną treścią i czasem. Y to wynik na wspólnej skali jakości osądu w nowych zadaniach bez AI po 14 dniach od ekspozycji; pomiar wyjściowy bez AI. Estymand ITT: Δ = (E[Y(1)-Y(0)|etap ponadpodstawowy]) - (E[Y(1)-Y(0)|etap podstawowy]); w każdej grupie średnia po uczniach, nie po klasach. H0: Δ = 0; H1: Δ ≠ 0, dwustronnie. Brak dostatecznych podstaw do hipotezy kierunkowej. Randomizacja identyfikuje różnicę efektów przydziału w badanych grupach, nie przyczynowy wpływ zmiany etapu edukacji. Wiek, typ szkoły i kompetencje wyjściowe mogą współwystępować z etapem; nie interpretować interakcji jako mechanizmu rozwojowego. Zanieczyszczenie między warunkami należy ograniczyć organizacyjnie i monitorować. Szczegóły skali, równoważności, mocy i liczebności pozostają T02.

**Odrębność:** P02 estymuje efekt ekspozycji u dorosłych, P10 różnicę efektów między dwiema szkolnymi grupami w jednym porównywalnym eksperymencie. Wkład P10 wymaga identyfikowalnej interakcji i odpowiedniej precyzji, a nie samej zmiany populacji lub porównania istotności w podgrupach. Nie łączyć automatycznie danych z P02.

**Decyzja GO dla T02:** kryterium T01 spełnione w zakresie projektowania. Jeżeli nie da się wykazać porównywalności skali lub zapewnić wystarczającej mocy interakcji, DEFER dla wnioskowania porównawczego (bez zastępowania interakcji prostymi efektami). Brak danych, zgód, potwierdzonego doboru szkół, zamrożonego protokołu i gotowości aparatury. NO-GO dla rekrutacji, pomiarów i publikacji bez odrębnych zgód; status PROSPECTIVE pozostaje. Definicje numeryczne E0–E8 w odczytanych dokumentach UNAVAILABLE; stosuje się kolejność T01–T05.

## T02. Dowody (2026-12-13)

[Protokół](protocol/T02.md), [kod](analysis/power_t02.py), [wyniki planistyczne](results/power_t02.csv). Zrealizowano jawne kryterium odbioru: protokół, estymand, plan analizy oraz 9 deterministycznych scenariuszy mocy. Lokalny test skryptu i identyczność dwóch przebiegów PASS. Dla interakcji 0,25 SD: 1392–3840 uczniów, referencyjnie 2160. Nie jest to dowód niezmienniczości, równoważności ani wykonalności rekrutacji. Brak danych, zgód i finalnego N; status PROSPECTIVE. T03 wyłącznie w zakresie projektowania i QA bez uczestników. Przed badaniem konieczne zatwierdzenie i empiryczna walidacja pomiaru.

## T03. Dowody projektowe i końcowy audyt (2026-12-13)

| Zakres | Metoda i dowód | Wynik projektowy |
| --- | --- | --- |
| Bank, alokacja i etyka | [procedura](protocol/T03.md), [bank](protocol/vignettes_t03.psv), [etyka](protocol/ethics_t03.md), [kod](analysis/qa_t03.py), [QA](results/qa_t03.txt) | 24 winiety; historyczne QA 650 fikcyjnych osób, 50 klas PASS |
| T1 | [lekcja](protocol/T1_lesson.md), [wierność](protocol/T1_fidelity.md), [kod](analysis/qa_t1.py), [QA](results/qa_t1.txt) | 30 min, cztery bloki, 8 min okna AI; 5 testów PASS, brak rzeczywistego AI |
| Wykonalność | [plan](protocol/feasibility_t03.md), [kod](analysis/feasibility_t03.py), [wynik](results/feasibility_t03.txt) | 48 szkół głównych, 3456 zaproszeń; 34 szkoły pilotażowe, 1020 par referencyjnie |
| Identyfikacja | [model](protocol/identification_t03.md), [kod](analysis/identification_t03.py), [wynik](results/identification_t03.txt) | Rząd 292/302, 232/234, 230/230; maski 640 osób PASS |
| ULS | [metoda](protocol/estimate_t03.md), [kod](analysis/estimate_t03.py), [wynik](results/estimate_t03.txt) | 230 parametrów, RMSE 0,041121; demonstracja DIF, nie walidacja |
| MAR | [metoda](protocol/mar_t03.md), [kod](analysis/mar_t03.py), [wynik](results/mar_t03.txt) | IPW całego T2 i linearyzacja szkolna; 3/3 CI z prawdą nie kalibruje pokrycia |

[Audyt końcowy projektu](protocol/audit_t03.md): GO do wstępnej oceny eksperckiej i przygotowania wniosku etycznego; DEFER realizacji i ukończenia T03. Projekt i zapisane QA zachowane, bez powtarzania obliczeń. Brak potwierdzenia zasobów, oceny ekspertów, kwalifikacji metod i środowiska, zgód, pilotażu i danych. Publiczny bank jest wyłącznie projektowy. ULS/IPW nie zastępują głównego kontrastu ITT i imputacji T02. Zachować PR #143, nie scalać ani przechodzić do T04. Wznowienie po nowych dowodach. Status PROSPECTIVE.

22.12.2026: uzupełniono manuskrypt 0.1.6 o metodologię zgodną z T02/T03, bez zmian planu, powtarzania obliczeń lub realizacji. T03 PARTIAL/DEFER bez zmian; zasoby, kwalifikacja WLSMV i ocena ekspercka nadal wymagane.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T05; interakcja etap edukacji × warunek, analiza odpływu i transfer. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
