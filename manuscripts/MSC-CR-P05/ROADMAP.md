# ROADMAP — MSC-CR-P05 — Rozwojowa mapa zaufania i samodzielnego myślenia wobec AI

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Przed realizacją odczytaj aktualny protokół, istniejące Issues i dowody; nie duplikuj prac. Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-CR-P05 | Macierz dowodów i GO/NO-GO | brak | GO |
| T02 | Zoperacjonalizować zaufanie i samodzielność poznawczą w grupach rozwojowych. | Jawne definicje, estymand i protokół | T01 GO | READY |
| T03 | Sprawdzić niezmienniczość pomiaru i równoważność zadań między grupami wieku. | Reprodukowalna procedura lub kod Python i testy | T02 | BLOCKED |
| T04 | Opracować protokół z odrębnymi zabezpieczeniami dla małoletnich i zgodami. | Raport wykonalności, wymagane zgody i manifest dowodów | T03 | BLOCKED |
| T05 | Oszacować różnice rozwojowe z kontrolą doświadczenia AI i bez nadinterpretacji przyczynowej. | Wyniki z niepewnością i ograniczeniami | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: T02, opracować datowaną propozycję zmiany rodzaju pracy na benchmark wspólnego wsparcia i selektywności, przed nową symulacją ustalić scenariusze i porównywane estymatory. Pierwotne badanie rozwojowe odroczone; nie zmieniać hipotezy ani bramek bez jawnej rewizji.

## T01. Macierz dowodów i decyzja, 2026-12-04

Odczyt GitHub: main `0f233e6c86fc40b7ca2685b80d4e49c821415030`, wejściowy HEAD PR #115 `c5ae18a6014b735ba90399f7c46c0c1f43f50f8a`. Właściciel naukowy: Mateusz Pomianek. R0: dokumentacja, bez kontaktu z uczestnikami.

| Dowód | Ustalenie | Granica wnioskowania |
| --- | --- | --- |
| [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex), [paper.json](paper.json), [README](README.md) | Kanoniczny szkic prospektywny. Kandydat na wynik główny: różnica polegania na poprawnych i błędnych poradach przy własnym uzasadnieniu; formalny estymand nieustalony. | Brak zamrożonego protokołu, danych, potwierdzonych zgód i prerejestracji. |
| [P01](../MSC-CR-P01/main.tex), [P02](../MSC-CR-P02/main.tex), [P03](../MSC-CR-P03/main.tex), [P04](../MSC-CR-P04/main.tex), [P06](../MSC-CR-P06/main.tex) | Odpowiednio: jakość dowodu i retoryka, transfer u dorosłych, dyfuzja norm, założenia i ramowanie, efekt szkolenia. P05 dotyczy przekrojowych różnic wieku w selektywności polegania na AI. | Odrębność pytania, nie dowód niezależności przyszłych próbek. |
| [P07](../MSC-CR-P07/main.tex), [P08](../MSC-CR-P08/main.tex), [P09](../MSC-CR-P09/main.tex) | P07 mierzy podobną selektywność, ale manipuluje tonem u dorosłych; P08 koduje naturalne prompty uczniów, P09 dotyczy odpowiedzialności rówieśniczej. | W P05 utrzymać stały neutralny ton, nie testować efektu szkolenia ani jakości promptów; unikać podwójnego raportowania tych samych uczestników. |
| [Flanagan i in., 2024](https://pubmed.ncbi.nlm.nih.gov/38763071/) | Porównanie dzieci 4–7 lat i dorosłych w grze z omylnym robotem lub człowiekiem; dzieci w wieku szkolnym były bardziej sceptyczne wobec błędnych robotów niż dorośli. | Porównanie rozwojowe nie jest samo w sobie nowością; nie utożsamiać robotów z tekstowym AI. |
| [Girouard-Hallam i Danovitch, 2022](https://pubmed.ncbi.nlm.nih.gov/35343713/) | Zależność wyboru asystenta głosowego od wieku i domeny informacji. | Wybór źródła nie jest tym samym co zmiana własnej decyzji po poradzie. |
| [Brown i Gummerum, 2025](https://doi.org/10.1111/bjdp.12559) | U starszych nastolatków większa selektywność zaufania wobec stron internetowych zawierających błędy. | Inny typ źródła i zadania; nie zakładać monotoniczności efektu wieku wobec AI. |
| [Cao i in., 2026](https://doi.org/10.1037/dev0002252) | Metaanaliza 20 badań, 27 eksperymentów, 8772 dzieci w wieku 3–10 lat; heterogeniczność zależna m.in. od wieku, domeny i typu informatora. | Nie wykazano uniwersalnej przewagi zaufania do technologii; kontrola domeny i wspólnego paradygmatu jest niezbędna. |
| [Schemmer i in., 2023](https://publikationen.bibliothek.kit.edu/en/1000158077) | Rozdzielenie adekwatnego korzystania z poprawnej porady AI i adekwatnego zachowania poprawnego osądu własnego. | Miary behawioralne nie są czystą miarą deklarowanego zaufania ani niezależności poznawczej. |
| [Generational differences in anthropomorphism and trust calibration for large language models](https://research.google/pubs/generational-differences-in-anthropomorphism-and-trust-calibration-for-large-language-models/) | Porównanie pokoleń dorosłych w zadaniu z symulowanym LLM i manipulacją wskazówkami antropomorficznymi. | Nie deklarować pierwszego badania wieku i kalibracji LLM; odrębność P05 wymaga wspólnego protokołu także dla małoletnich oraz pomiaru osądu przed poradą i po niej. |
| [ST-07 i app-study-web](study.md) | Zadania z zamrożonymi poradami, bez konieczności płatnego API ani specjalistycznej aparatury. | Gotowość platformy i stanowiska NOT_VERIFIED; prawa do bodźców i zabezpieczenia wymagają T03/T04. |

**GO T02:** przekrojowe grupy wieku, wspólne zadania z kluczem, własna odpowiedź i uzasadnienie przed poradą, losowa poprawność neutralnej porady AI, odpowiedź po niej. Kontrast: różnica prawdopodobieństw zmiany na poradę poprawną vs błędną wśród początkowej niezgodności. Raportować składniki i trafność bazową; odmienne mianowniki binarne uniemożliwiają interpretację jako czystej przyczynowej reakcji na poprawność porady. Ustalić populację, wspólne wsparcie, jednostkę, rozumienie instrukcji, minimalne mianowniki, doświadczenie AI i ocenę uzasadnień niezależną od języka. T03: porównywalność pomiaru, nie utożsamiać nieistotności z równoważnością. Wiek nierandomizowany: brak wniosku o zmianie wewnątrzosobniczej lub wpływie wieku.

**NO-GO dla rekrutacji, pilotażu z ludźmi, akwizycji i publikacji** do spełnienia odpowiednich kryteriów oraz zgód, w szczególności zgody przedstawiciela ustawowego i świadomej zgody/akceptacji dziecka według wieku, dobrowolności, minimalizacji danych, neutralnych nieszkodliwych przykładów i wyjaśnienia celowo błędnych porad. Nie używać otwartego czatu z żywym modelem ani zbierać identyfikujących danych uczestników w repozytorium.

Przegląd celowany metadanych, nie systematyczny ani pełna ocena ryzyka błędu. Prywatna proweniencja i audit-live UNAVAILABLE; nie wykonano bootstrap.py --mode audit-live. Odczyt dokumentacji i PR PASS; dedykowany Issue niezweryfikowany; definicje E0–E8 UNAVAILABLE. Macierz i decyzja projektowa kompletne, zachowane ID, zależności, status i zgody; CI exact osobno.

Decyzja T02 (2026-12-13): selektywność, globalny kontrast trzech grup wieku, wspólny bank, pilotaż 20/grupę warunkowo. [Manuskrypt](main.tex). Bez zatwierdzenia próby, zgód i akwizycji; porównywalność i symulacja wymagane. E4.0: zadania binarne, dwa warunkowe składniki selektywności i reguła nieestymowalności przy braku wsparcia (main.tex, study.yaml).

22.12.2026: rozwinięto T02 koncepcyjnie w main.tex, wraz z kandydackim bankiem 36 zadań, odrębną kwalifikacją DIF, kontrastem globalnym oraz symulacją wsparcia/mocy. Źródła Brown i Gummerum 2025 oraz Schemmer i in. 2023 zweryfikowano. T03 i pozostałe bramki bez zmiany, nie wykonano kwalifikacji ani symulacji.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T06; różnice rozwojowe z kontrolą doświadczenia AI, bez nadinterpretacji przyczynowej. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

2026-12-24: PR #217, Python 3.12.16: 6/6 testów lokalnych PASS. Diagnostyka odrzuca niespójny przydział tej samej osoby do grup oraz raportuje trafność bazową i mianowniki także dla zgodnych prób i brakującej odpowiedzi końcowej. Testy: bieżące wsparcie jest nadal opisowe, nie kwalifikacją GLMM. T02 READY, T03 BLOCKED, bez danych; CI 51504010219 HEAD+merge PASS.

Analiza braków: surowe ryzyko w komórce ograniczono przez n/(d+m) i (n+m)/(d+m), gdzie n to przejścia, d obserwowane niezgodności, m brakujące wyniki. Brak wszystkich obserwacji nie daje wsparcia, a przedział [0,1] nie jest estymatą punktową. 9/9 testów Python PASS; 75 konfiguracji, w tym 464 niepuste uzupełnienia. To diagnostyka, nie standaryzacja GLMM ani kwalifikacja liczebności.

## T02: ekran wsparcia (2026-12-24)

[Generator](support_screen.py), [wyniki](support_screen.json), [testy](test_support_screen.py): 20 000 badań syntetycznych (4 scenariusze × 5 N × 1000), seedy z drzewa 20261224. Zrównoważone bloki trzyosobowe: każda pozycja dwukrotnie/blok, 8 zadań i 4 poprawne porady w domenie losowane niezależnie od odpowiedzi. Intercepty skalibrowano marginalnie do założonych trafności; osoba i wspólna pozycja mają efekty losowe. Liczono obecność obserwowanej niezgodności dla każdej z 36 pozycji w każdej z sześciu komórek.

| Scenariusz | N=60 | 100 | 160 | 220 | 300 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Trafność równa 0,70, SD=0,4 | 559 | 947 | 998 | 1000 | 1000 |
| Równa, SD=0,8; 10% MCAR | 74 | 501 | 834 | 960 | 983 |
| 0,55/0,70/0,85, SD=0,4 | 53 | 536 | 914 | 987 | 998 |
| Różna, SD=0,8; 10% MCAR | 1 | 84 | 406 | 646 | 823 |

Liczby oznaczają replikacje z pełnym wsparciem banku z 1000. W ostatnim scenariuszu przy N=300 dolna granica Wilsona wyniosła 0,798, a kwantyl 5% najmniejszej liczby obserwacji w komórce pozycja×grupa×porada wyniósł 0 mimo ok. 400 obserwacji w najmniej licznej całej komórce. Kwantyl 95% największej szerokości granic surowego S przy brakach wyniósł 0,225. Nie kwalifikowano mocy ani inwariancji; najpierw dostosować trudność banku bez doboru na danych końcowych, nie zwiększać automatycznie N. Ekran nie obejmuje generowania Z, dopasowania GLMM ani minimalnych progów liczebności. Python 3.12.16/NumPy 2.3.5, 14/14 testów PASS (5 nowych, niezależna kwadratura i zgodność z surowym trial_support). SHA-256 JSON `cad58966336a467199f50eed25cb097db7709a77af185c0f0363fd630488b93f`. Powtórzenie identyczne bajtowo. T02 READY, T03 BLOCKED, PROSPECTIVE.

## Decyzja metodologiczna i ścieżka niskokosztowa (2026-12-24)

**Wybór: artykuł metodologiczny o wspólnym wsparciu i selektywności polegania na poradach AI; badanie rozwojowe DEFER.** Pełne porównanie 3 grup wieku wymaga kwalifikacji DIF, 60 osób w pilotażu i osobnych zgód; nawet 300/grupę dało 823/1000 pełnego wsparcia w niekorzystnym scenariuszu, dolna Wilson 0,798, granice braków p95 0,225. Nie zwiększać mechanicznie N, nie zamieniać dzieci na dorosłych pod tym samym pytaniem. Dane wtórne tylko gdy zawierają początkową decyzję, poprawność porady, końcową decyzję, wiek i porównywalny bank. Przed zmianą kierunku zapisać rewizję rodzaju pracy; wykorzystać ekran 20 000 badań, wygenerować Z przy tych samych S i różnych c/e, porównać naiwne uśrednianie zmian z warunkową selektywnością i marginalną standaryzacją wspólnego banku przy heterogeniczności, DIF i brakach. Raportować bias, pokrycie, błąd I, odsetek niewspartych komórek; niezależne seedy. Wyłącznie własności metody i granice identyfikacji, nie rozwój dzieci. Jeśli wkład odrębny niepotwierdzony, HOLD zamiast kolejnej publikacji. [ADEMP](https://doi.org/10.1002/sim.8086).

Nie zmienia statusów naukowych ani zgód. Rewizja ewentualnej zmiany zakresu przed wykonaniem; koszt publikacji sprawdzić w PUB1.
