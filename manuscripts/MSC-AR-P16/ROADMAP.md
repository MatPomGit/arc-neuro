# ROADMAP — MSC-AR-P16 — Paradoks emocjonalnej adaptacji: ochrona przed dyskomfortem a tolerancja frustracji

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Powiązane zadania: Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Przed realizacją odczytaj aktualny protokół, Issues i dowody; nie duplikuj istniejących prac. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-AR-P16 | Macierz dowodów i GO/NO-GO | brak | PASS |
| T02 | Zdefiniować paradoks ochrony przed dyskomfortem i tolerancję frustracji jako odrębne wyniki. | Jawne definicje i kryteria, zapisane w protokole | T01 GO | PASS |
| T03 | Przygotować równoważne warunki adaptacji i kontroli; ustalić granice bezpieczeństwa. | Reprodukowalna procedura, źródła lub kod Python i testy | T02 | PASS |
| T04 | Zaplanować pomiar transferu i odroczonej tolerancji bez celowego narażania na nadmierny stres. | Raport i dowody, wymagane zgody jeśli dotyczy | T03 | PASS |
| T05 | Rozdzielić korzyść natychmiastową od kosztu późniejszego, z analizą niepewności. | Wyniki, niepewność i ograniczenia | T04 | PARTIAL |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T05, zatwierdzenie i zamrożenie planu po ustaleniu wykonalności; wyniki empiryczne zablokowane do autoryzacji i akwizycji. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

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

## T01–T02: odbiór i historia

Pełne wpisy etapów, dowody i ograniczenia: [migawka przed konsolidacją](https://github.com/MatPomGit/arc-neuro/blob/a9378dd1aa1e20f4c83546dfa2e75d276e40cca8/manuscripts/MSC-AR-P16/ROADMAP.md). T01 PASS wyłącznie dla projektu, T02 PASS dla definicji H1/H2, estymandów, IUT i granic braków w study.md, study.yaml i main.tex. Bez potwierdzenia trafności empirycznej, aparatury, etyki, audit-live i integracji.

## T03: E1 (2026-12-03)

[Projekt procedury i bezpieczeństwa](protocol/T03.md), commit `49caa1be482281284ba53bf6aab42cea09ed3487`. E2: [kod](protocol/policy.py), [testy](../../tests/test_msc_ar_p16_policy.py); E4: poprawiono stany końcowe i walidację, E5: 14/14 PASS lokalnie; odbiór T03, dowody w protokole. Bez zgody na akwizycję.

## T04: E1 (2026-12-03)

[Projekt pomiaru transferu i odroczenia](protocol/T04.md), commit `e334cb8d70b36eef8e1c474913944b2811836808`. H2 bez zmian; T1 po 7 dniach (roboczo), retencja i bliski transfer eksploracyjne. Testy syntetyczne NOT_RUN; zgody NOT_VERIFIED.

E2: [klasyfikator](protocol/transfer.py), [9 testów](../../tests/test_msc_ar_p16_transfer.py), synchronizacja study.md i study.yaml. Wykonanie NOT_RUN; odbiór po recenzji.

E4: poprawiono klasyfikator i 11 testów, doprecyzowano okno, kolejność i przerwania oraz zsynchronizowano manuskrypt 0.1.3. Wykonanie testów NOT_RUN, do odbioru E5.

E5: 11/11 testów lokalnych PASS, dowody w [T04](protocol/T04.md). Odbiór projektu, nie walidacji empirycznej; T05 odblokowane tylko do projektowania analizy.

E4.0, F10 (2026-12-03): manuskrypt 0.1.4 opisuje polityki R/W/S zgodnie z [T03](protocol/T03.md); nie zmieniono protokołu, hipotez ani statusów. Kompilacja nowej rewizji do odbioru.

## T05: projekt analizy (2026-12-03)

[Plan prospektywny](protocol/T05.md), commit `c2dd029c546b7d676429a8889fc58e902495a30d`. Rozdzielono estymatory H1/H2, przedziały niepewności, IUT, założenia identyfikacyjne braków i granice skrajne. Python: wykonano sześć deterministycznych obliczeń orientacyjnej liczebności (bez danych empirycznych), zgodnych z tabelą. Przy założonych różnicach H2 0,10/0,15/0,20: 429/191/108 osób na ramię R/W. Wymagane ustalenie minimalnych efektów, populacji, parametrów mocy i strategii braków przed zamrożeniem; brak zgód i akwizycji. T05 PARTIAL, T06 BLOCKED. Pełne definicje E0–E8 w AGENTS.md i tej roadmapie UNAVAILABLE; audit-live i pełne testy repozytorium NOT_RUN. Bez zmiany statusu naukowego.

T05 (2026-12-10): [kalibracja odporności na braki](protocol/T05.md), commit `3dcf38a01b72b0559421d091f3f362e934fcd7d3`. Wyprowadzono granicę odsetka braków dla odporności znaku kontrastu i zweryfikowano deterministycznie Pythonem scenariusze liczebności. T05 PARTIAL; bez danych, zamrożenia i zgód. T06 BLOCKED.

Decyzja T05 (2026-12-13): robocze progi 1 pkt i 0,15 RD; scenariusz 220+220+60, warunkowy względem SD, braków i mocy IUT. [Plan](protocol/T05.md). Brak nowej symulacji, zgód i akwizycji; T05 pozostaje PARTIAL.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T06; oddzielenie korzyści natychmiastowej od kosztu późniejszego oraz niepewność. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |


## T05: symulacja planistyczna IUT (2026-12-23)
Wykonano 72 scenariusze po 5000 replik syntetycznych (360000 replik); kod i pełny CSV: [iut_planning.py](protocol/iut_planning.py), [iut_planning.csv](protocol/iut_planning.csv). Dla roboczych efektów 1 pkt/0,15, 220 na ramię i 10% MCAR: moc koniunkcji 0,8394–0,8598; przy 20% MCAR 0,7792–0,8166. Maksimum odrzucenia w badanych scenariuszach zerowych 0,0554 (MC SE około 0,0031 przy p=0,05). Wynik modelowy, bez danych ludzi; nie stanowi zamrożenia protokołu, zatwierdzenia N ani odporności na MNAR. T05 PARTIAL, T06 BLOCKED. Berger i Hsu (1996, sekcja 3, tw. 1), pełny tekst autora; Soderstrom i Bjork (2015, s. 176–177, pożądane trudności), pełny tekst autorów. 

## T05: porównanie testów H2 (2026-12-24)

[Plan i ograniczenia](protocol/T05.md), [kod](protocol/p16_compare.py), [checkpoint](protocol/p16_compare.json), commit `464c876ee239eeb51cf38129a6b1524cc151e329`. Jeden scenariusz syntetyczny, 5000 sparowanych replik: IUT Welch 84,78%, score 84,86%. Nie jest to pełna kalibracja score ani dowód empiryczny. Pozostaje ocena błędu I rodzaju, wykonalności i decyzja właściciela przed zamrożeniem. T05 PARTIAL, T06 BLOCKED; bez zmiany zgód i statusu naukowego.

## T05: skończona enumeracja granicy H2 (2026-12-24)

[Skrypt](protocol/p16_h2_boundary.py), [wyniki](protocol/p16_h2_boundary.json) i [testy](protocol/test_p16_h2_boundary.py). W 50 scenariuszach z ustalonymi liczebnościami obserwowanymi i równym prawdopodobieństwem H2 w R/W, dokładna suma mas dwumianowych wykazała częstość odrzucenia score 0,0285–0,0583 oraz Welch 0,0449–0,0591. Oba przybliżenia przekroczyły 0,05 na badanej siatce. Wykonano pięć testów jednostkowych (5/5 PASS), bez losowania, bez danych uczestników. Warunkowa kontrola H2 nie stanowi pełnej kalibracji kompozytowego H0 ani kwalifikacji IUT/N. Potrzeba porównania z metodą odporną na małe liczności i dalszej oceny H1; T05 PARTIAL, T06 BLOCKED. Brak zmian zgód i statusu naukowego.

## T05: kandydat dokładnego testu warunkowego H2 (2026-12-24)

[Implementacja](protocol/p16_h2_fisher.py) i [testy](protocol/test_p16_h2_fisher.py). Przy ustalonych obserwowanych nR/nW i sumie sukcesów licznik W ma na granicy równości rozkład hipergeometryczny. Jednostronna reguła odrzucenia wykorzystuje pełny górny ogon (bez mid-p). Na każdym ustalonym marginesie prawdopodobieństwo odrzucenia nie przekracza 0,05; ważona suma tych prawdopodobieństw daje marginalny błąd na granicy. Niezależne pomocnicze wyliczenie mas kombinatorycznych w dostępnej konsoli (log-factorials, wszystkie 50 dotychczasowych scenariuszy) dało zakres 0,006263–0,040666, maksymalny warunkowy błąd 0,049910. Python 3.12.16 (NumPy 2.3.5, SciPy 1.17.0), odczyt dokładnych blobów HEAD `601610f5632701f1e9433f0645418d2e884c02fe`: 9/9 testów H2 PASS, zakres 0,006263–0,040666 potwierdzony do 1e-12; CI [51499401908](https://github.com/MatPomGit/arc-neuro/actions/runs/51499401908) HEAD/merge PASS. Potrzebna dalsza ocena H1, wpływu informacyjnych braków i kwalifikacja całej koniunkcji. Wynik warunkowy dotyczy niezależnych obserwowanych prób, nie dowodzi identyfikacji estymandu po brakach MNAR. T05 PARTIAL, T06 BLOCKED; bez danych, zatwierdzenia N i zamrożenia protokołu.

[Porównanie mocy na tych samych replikach](protocol/p16_h2_power.py), [wynik](protocol/p16_h2_power.json), [test](protocol/test_p16_h2_power.py). Odtworzono wcześniejszy checkpoint (ziarno 16271358, 5000 replik, nR=nW=220, MCAR 10%, rho=0, efekty 1 pkt/0,15); wszystkie wcześniejsze liczniki zgodne. H2 Fisher 4455/5000, Welch 4549 i score 4553; IUT odpowiednio 4153/5000 (83,06%), 4239 (84,78%) i 4243 (84,86%). Fisher zmniejszył odsetek koniunkcji o 1,72/1,80 p.p. względem Welch/score w tym jednym scenariuszu, zachowując na badanej siatce kontrolę granicy H2. Test odtworzenia 1/1 PASS lokalnie. Ograniczenia: to wyłącznie warunkowa kalibracja i jeden scenariusz mocy przy niezależności, nie kwalifikacja całego IUT, efektów i N; brak danych empirycznych. T05 PARTIAL, T06 BLOCKED.

## T05: granica równości H1 dla rozkładów dyskretnych (2026-12-24)

[Symulacja](protocol/p16_h1_boundary.py), [checkpoint](protocol/p16_h1_boundary.json), [testy](protocol/test_p16_h1_boundary.py): pięć wcześniejszych par liczebności obserwowanych × pięć konfiguracji równych średnich na nośniku 1/5/9 (symetryczny wspólny, różny rozrzut, asymetria z zachowaniem średniej), po 100 000 niezależnych replik; 2,5 mln łącznie. Jednostronna reguła Welch W−R > 0 zgodna z dotychczasową symulacją. Częstość odrzucenia 0,04714–0,05336; maksimum nR=nW=198, średnie 4,2, różny rozrzut i asymetria, MCSE 0,000711, punktowy 95% Wilson 0,05198–0,05477. Pięć indywidualnych przedziałów ma dolną granicę >0,05, bez jednoczesnej korekty; 0 statystyk niedostępnych. Nie stanowi to kwalifikacji Welch na pełnej złożonej H0 ani dowodu przekroczenia błędu IUT. Wskazuje konieczność dalszej kwalifikacji H1, w tym alternatyw odpornych na kształt i braki. Python 3.12.16/NumPy 2.3.5/SciPy 1.17.0; 4/4 testów PASS (w tym zgodność z referencją SciPy, replay checkpointu i brak wariancji). Poprzedni paired replay H2 CI [51503417264](https://github.com/MatPomGit/arc-neuro/actions/runs/51503417264) PASS HEAD/merge. T05 PARTIAL, T06 BLOCKED; bez danych, kwalifikacji N i zmiany zgód.

2026-12-24: [H1 Hoeffding, kandydat konserwatywny](protocol/T05.md#h1-granica-hoeffdinga) — 2,5 mln replik granicznych i 5000 replik sparowanych; koszt mocy koniunkcji 20,36% vs 83,06% dla Welch+Fisher. T05 PARTIAL, T06 BLOCKED.
