# ROADMAP — MSC-AAL-P08 — Pamięć prospektywna po przerwaniu zadania: przypomnienia kontekstowe wobec czasowych

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Brak zweryfikowanego dedykowanego Issue. Status i zgody bez zmian.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-AAL-P08 | Macierz dowodów i GO/NO-GO | brak | GO |
| T02 | Zdefiniować intencję prospektywną, przerwanie i okno wznowienia; wyrównać ekspozycję przypomnień. | Jawne definicje, estymand i protokół | T01 GO | PASS |
| T03 | Zbudować scenariusze przypomnień kontekstowych i czasowych z kontrolą opóźnienia. | Reprodukowalna procedura lub kod Python i testy | T02 | PASS |
| T04 | Przeprowadzić pilotaż kontrbalansowania i weryfikację bezpieczeństwa po wymaganych zgodach. | Raport wykonalności, wymagane zgody i manifest dowodów | T03 | BLOCKED |
| T05 | Oszacować prawdopodobieństwo i czas wznowienia, uwzględniając cenzorowanie. | Wyniki z niepewnością i ograniczeniami | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

T02 E5 (03.12): F01–F07 PASS na `109e9ba7b8dc1ff2086bd4f2e19f67a815c2727e`; study.md, study.yaml, main.tex 0.9.3. HOLD.

T03 E5 (03.12): 22/22 PASS, CI #47110148554, `0f233e6c86fc40b7ca2685b80d4e49c821415030` (kod i testy identyczne na PR #115); F01–F08 PASS. Wyłącznie offline, T04 BLOCKED.

30.11–01.12: warunkowa nowość; pierwotna macierz niedostępna.

## T01: macierz dowodów (2026-12-02, E4)

Ryzyko R1, audyt dokumentacyjny. Base main 13a51a9e9018313f85d8d7fdb938a6e1acff3009; materiały porównawcze na [193708f](https://github.com/MatPomGit/arc-neuro/tree/193708f3566e72175a52221de4f27e88f0f10659/manuscripts). Celowana kwerenda internetowa, indeksy PubMed, strony wydawców i instytucji. Zapytania m.in. `prospective memory context aware reminders time based reminders experiment interruption context reminders Robertson 2015`, `prospective memory interruptions resuming interrupted tasks reminders cues prospective memory Trafton interruption study`, `context aware reminders time based activity based prompting prospective memory smart home comparison 2015 2020 2024`, `contextual reminders facilitate prospective memory throughout target learning increase vulnerability removal 2026 authors doi`. E3/E4: `context aware time based prompting activity transitions smart home prospective memory comparative experiment interruptions reminder timing Robertson Fallahzadeh`. Dobór celowy: bezpośrednie porównania, przerwania i wskazówki, aktualne badania i ryzyko ubocznych efektów. Brak rejestru wszystkich rekordów, osobnego Scopus/WoS i oceny ryzyka błędu; przegląd nie jest systematyczny.

| Źródło i poziom dostępu | Wynik istotny dla T01 | Granica wnioskowania |
| --- | --- | --- |
| [Robertson i in. (2015), Prompting technologies](https://doi.org/10.3233/THC-151033), abstrakt i fragmenty | 42 zdrowych dorosłych, 12 czynności; rejestracja zakończonych czynności w elektronicznym notatniku, sygnały na przejściach lub co 5 min. Częstsza reakcja na pierwszy sygnał kontekstowy. | Nie mierzy poprawności odrębnej odroczonej intencji po standaryzowanym przerwaniu. Odczyt PMC4803438 zablokowany (CAPTCHA). |
| [Aminikhanghahi i in. (2020), Context-Aware Delivery of Ecological Momentary Assessment](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059357/), metody i wyniki | SEP-EMA, 19 osób; 536 sygnałów losowych i 537 kontekstowych; średnia odpowiedzi 78,62% vs 84,26%. | Liczba niemal równa w całej próbie, nie dowód równości na osobę. Wynik EMA to nie PM. Wyrównanie liczby i wyzwalanie na przejściach nie są nowością. |
| [Cook i in. (2014), The Role of Interruptions and Contextual Associations in Delayed-Execute Prospective Memory](https://doi.org/10.1002/acp.2960), abstrakt | Przywrócenie kontekstu łagodziło ujemny wpływ przerwania na realizację odroczonej reakcji. | Przywrócenie kontekstu nie jest regułą planowania powiadomień. |
| [Shum i in. (2013), Effects of aging, planning, and interruption](https://pubmed.ncbi.nlm.nih.gov/22973855/), abstrakt | Manipulacje przerwaniem i planowaniem w symulacji domowej obejmują trzy typy zadań PM; przerwanie pogarszało czasową PM. | Typ zamiaru to nie typ przypomnienia. Sama symulacja domowa nie stanowi nowości. |
| [Dodhia i Dismukes (2009), Interruptions create prospective memory tasks](https://doi.org/10.1002/acp.1441), abstrakt | Przerwanie tworzy konieczność zapamiętania powrotu do zadania. | Zamiar wznowienia i odrębny zamiar odroczony muszą być rozróżnione. |
| [Gilbert (2015), Strategic offloading of delayed intentions](https://doi.org/10.1080/17470218.2014.972963), fragmenty wydawcy | Zewnętrzne wskazówki wspierają realizację odroczonych intencji. | Samodzielne ustanawianie przypomnienia różni się od przypisanej reguły dostarczenia. |
| [Black i McBride (2024), Effects of delay and reminders](https://doi.org/10.1080/09658211.2024.2371615), abstrakt | Badanie naturalistycznej czasowej PM, opóźnień i rodzaju przypomnienia. | Inny horyzont i manipulacja; konieczność pomiaru czasu dostarczenia. |
| [Strategic reminder setting (2025)](https://doi.org/10.3758/s13421-025-01708-x), abstrakt | Odciążenie czasowych intencji zależy m.in. od wymagań poznawczych i metapoznania. | Nie testuje przypisanego wyzwalacza kontekstowego po przerwaniu. |
| [Li i in. (2026)](https://www.sciencedirect.com/science/article/pii/S0023969026001335), indeksowane fragmenty | Kontekstowe przypomnienia i uczenie celów; ryzyko zależności od kontekstu wskazówki. | Pełny tekst niezweryfikowany; dostęp do fragmentów; nie ekstrapolować do porównania wyzwalaczy. |
| [Dupre i in. (2026), The offloading paradox](https://doi.org/10.1080/09658211.2026.2757051), abstrakt | Przypomnienia mogą poprawiać wykrywanie celów przy pogorszeniu monitorowania wykonania. | Ryzyko powtórzeń wymaga osobnego wskaźnika; brak dowodu przewagi jednej reguły. |
| [Ho i Intille (2005)](https://www.media.mit.edu/publications/using-context-aware-computing-to-reduce-the-perceived-burden-of-interruptions-from-mobile-devices/), opis instytucjonalny | Większa akceptacja wiadomości na przejściach aktywności niż w losowym czasie. | Akceptacja nie jest skutecznością pamięci prospektywnej. |

Odrębność wewnętrzna na podstawie kart study.md oraz źródeł: MSC-AAL-P02 (main.tex) porównuje statyczny i adaptacyjny interfejs, kandydat na wynik główny: deklarowane wymagania umysłowe; P06 (study.md) ocenia trafną eskalację alarmów przy jawnym uzasadnieniu; MSC-ADHD-P01 (study.md i sections/07a_estimand_robustness.tex) dotyczy regulacji i odzyskania sprawności po zmianie reguły u dzieci z ADHD, z odrębnym klinicznym punktem końcowym. P08 dotyczy wykonania oddzielnej intencji prospektywnej u dorosłych po przerwaniu przy dwóch regułach dostarczenia sygnału. Nie współdzielić pierwszorzędowego kontrastu ani traktować latencji wznowienia jako miary regulacji emocji. Odrębność pytania nie dowodzi rozłączności danych; kanoniczna własność przyszłego protokołu niepotwierdzona. Pliki źródłowe wskazano na przypiętej rewizji.

Wykonalność: [study.yaml](https://github.com/MatPomGit/arc-neuro/blob/193708f3566e72175a52221de4f27e88f0f10659/manuscripts/MSC-AAL-P08/study.yaml) i main.tex zawierają już roboczą hipotezę dwustronną, różnicę marginalnych ryzyk i jednostkę okazji; nie powielać tych prac w T02. ST-07 niezweryfikowane. Odczyty repozytoriów app-2d-desktop i app-carehome zwróciły 404 (UNAVAILABLE, nie dowód nieistnienia); integracja bibliotek niepotwierdzona. Prosta symulacja 2D z deterministycznym zegarem i zdarzeniami jest koncepcyjnie wykonalna bez specjalistycznej aparatury, lecz nie potwierdzono implementacji. Wcześniejszy checkout/audit-live UNAVAILABLE (DNS); konektor dostępny.

Decyzja T01: NO-GO dla twierdzenia o nowości prostego porównania, GO dla dokumentacyjnego T02, NO-GO dla pilotażu i badań do czasu spełnienia warunków oraz zgód. Potencjalny wkład: efekt przypisania reguły dostarczenia komunikatu po wystandaryzowanym przerwaniu przy równoważnej treści, liczbie i widoczności komunikatów oraz kontrolowanym rozkładzie opóźnień. Gdy sygnały różnią się momentem, jest on częścią interwencji; nie usuwać go post hoc jako zwykłej kowariaty. Nie jest to interakcja przypomnienia z przerwaniem (wymagałaby warunku bez przerwania, poza zakresem). T02: wspólny początek zegara i okazja niezależna od sygnału, odrębne czasy intencji i wznowienia, reguła braku kwalifikującego kontekstu; niedostarczenie jako zdarzenie strategii bez selekcji postrandomizacyjnej; osobno awarie, nieobserwowalność i cenzorowanie. Rozważyć dopasowane czasowo scenariusze (yoking); jeżeli pełne wyrównanie znosi manipulację, interpretować efekt całej strategii, a nie izolowanego mechanizmu. Zachować dwustronną H1. Status naukowy i zgody bez zmian.

02.12: T01 F01–F04 odebrane; T02 dokumentacyjne. HOLD.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T06; prawdopodobieństwo i czas wznowienia z uwzględnieniem cenzorowania. Obecne odroczenie/HOLD pozostaje w mocy; kolejne etapy możliwe tylko po dopuszczeniu odpowiedniego zakresu przez właściciela.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
