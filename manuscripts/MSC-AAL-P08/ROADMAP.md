# ROADMAP — MSC-AAL-P08 — Pamięć prospektywna po przerwaniu zadania: przypomnienia kontekstowe wobec czasowych

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Przed realizacją odczytaj aktualny protokół, istniejące Issues i dowody; nie duplikuj prac. Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-AAL-P08 | Macierz dowodów i GO/NO-GO | brak | REVIEW_PENDING |
| T02 | Zdefiniować intencję prospektywną, przerwanie i okno wznowienia; wyrównać ekspozycję przypomnień. | Jawne definicje, estymand i protokół | T01 GO | BLOCKED |
| T03 | Zbudować scenariusze przypomnień kontekstowych i czasowych z kontrolą opóźnienia. | Reprodukowalna procedura lub kod Python i testy | T02 | BLOCKED |
| T04 | Przeprowadzić pilotaż kontrbalansowania i weryfikację bezpieczeństwa po wymaganych zgodach. | Raport wykonalności, wymagane zgody i manifest dowodów | T03 | BLOCKED |
| T05 | Oszacować prawdopodobieństwo i czas wznowienia, uwzględniając cenzorowanie. | Wyniki z niepewnością i ograniczeniami | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: odebrać macierz T01 i decyzję GO/NO-GO w przeglądzie E3; T02 dopiero po odbiorze. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Ustalenia wstępne T01/T1 (2026-11-30/12-01)

Odrębność wewnętrzna została oceniona wstępnie, nowość zewnętrzna pozostaje warunkowa. Zawęzić pytanie do kontrolowanego wpływu rodzaju przypomnienia na realizację odroczonego zamiaru po przerwaniu; wyrównać moment i ekspozycję przypomnień oraz odróżnić realizację zamiaru od wznowienia zadania. Weryfikacji wymaga bibliografia dotycząca przypomnień kontekstowych, w tym wskazany wcześniej trop Robertson i in. (2015); nie traktować go jako zweryfikowanego cytowania. GO wyłącznie dla dokumentacji T01, NO-GO dla eksperymentu; HOLD bez zmian.

Zachowano wyłącznie dostępne streszczenie wcześniejszego przeglądu dokumentacyjnego. Pełna macierz dowodów i pierwotne materiały nie są dostępne; aktualny audyt źródeł i testy nie zostały wykonane. Notatka nie zmienia kryteriów odbioru, statusu naukowego ani zgód.

## T01: macierz dowodów (2026-12-02)

Ryzyko R1, audyt dokumentacyjny. Base main 13a51a9e9018313f85d8d7fdb938a6e1acff3009; materiały porównawcze na 193708f3566e72175a52221de4f27e88f0f10659. Celowana kwerenda internetowa, indeksy PubMed, strony wydawców i instytucji. Zapytania m.in. `prospective memory context aware reminders time based reminders experiment interruption context reminders Robertson 2015`, `prospective memory interruptions resuming interrupted tasks reminders cues prospective memory Trafton interruption study`, `context aware reminders time based activity based prompting prospective memory smart home comparison 2015 2020 2024`, `contextual reminders facilitate prospective memory throughout target learning increase vulnerability removal 2026 authors doi`. Dobór celowy: bezpośrednie porównania, przerwania i wskazówki, aktualne badania i ryzyko ubocznych efektów. Nie ustalono liczby wszystkich rekordów, nie przeszukano odrębnie Scopus/WoS. Dowody na poziomie abstraktów i fragmentów stron, bez kompletnej oceny ryzyka błędu; nie jest to przegląd systematyczny.

| Źródło i poziom dostępu | Wynik istotny dla T01 | Granica wnioskowania |
| --- | --- | --- |
| [Robertson i in. (2015)](https://doi.org/10.3233/THC-151033), abstrakt | 42 zdrowych dorosłych, 12 czynności w inteligentnym domu; sygnały na przejściach między czynnościami wobec sygnałów co 5 min. Częstsza reakcja na pierwszy sygnał i korzystniejsza ocena wariantu kontekstowego. | Bezpośredni precedens porównania; nie izoluje skutku po standaryzowanym przerwaniu ani tego samego wyniku głównego. Nie deklarować pierwszego porównania. |
| [Przerwania i skojarzenia kontekstowe (2014)](https://doi.org/10.1002/acp.2960), abstrakt | Przywrócenie kontekstu łagodziło ujemny wpływ przerwania na realizację odroczonej reakcji. | Przywrócenie kontekstu nie jest regułą planowania powiadomień. |
| [Effects of aging, planning, and interruption (2013)](https://pubmed.ncbi.nlm.nih.gov/22973855/), abstrakt | Manipulacje przerwaniem i planowaniem w symulacji domowej obejmują trzy typy zadań PM; przerwanie pogarszało czasową PM. | Typ zamiaru to nie typ przypomnienia. Sama symulacja domowa nie stanowi nowości. |
| [Dodhia i Dismukes (2009)](https://doi.org/10.1002/acp.1441), abstrakt | Przerwanie tworzy konieczność zapamiętania powrotu do zadania. | Zamiar wznowienia i odrębny zamiar odroczony muszą być rozróżnione. |
| [Gilbert (2015)](https://doi.org/10.1080/17470218.2014.972963), fragmenty wydawcy | Zewnętrzne wskazówki wspierają realizację odroczonych intencji. | Samodzielne ustanawianie przypomnienia różni się od przypisanej reguły dostarczenia. |
| [Effects of delay and reminders (2024)](https://doi.org/10.1080/09658211.2024.2371615), abstrakt | Badanie naturalistycznej czasowej PM, opóźnień i rodzaju przypomnienia. | Inny horyzont i manipulacja; konieczność pomiaru czasu dostarczenia. |
| [Strategic reminder setting (2025)](https://doi.org/10.3758/s13421-025-01708-x), abstrakt | Odciążenie czasowych intencji zależy m.in. od wymagań poznawczych i metapoznania. | Nie testuje przypisanego wyzwalacza kontekstowego po przerwaniu. |
| [Li i in. (2026)](https://www.sciencedirect.com/science/article/pii/S0023969026001335), indeksowane fragmenty | Kontekstowe przypomnienia i uczenie celów; ryzyko zależności od kontekstu wskazówki. | Pełny tekst UNAVAILABLE (403); nie ekstrapolować do porównania wyzwalaczy. |
| [The offloading paradox (2026)](https://doi.org/10.1080/09658211.2026.2757051), abstrakt | Przypomnienia mogą poprawiać wykrywanie celów przy pogorszeniu monitorowania wykonania. | Ryzyko powtórzeń wymaga osobnego wskaźnika; brak dowodu przewagi jednej reguły. |
| [Ho i Intille (2005)](https://www.media.mit.edu/publications/using-context-aware-computing-to-reduce-the-perceived-burden-of-interruptions-from-mobile-devices/), opis instytucjonalny | Większa akceptacja wiadomości na przejściach aktywności niż w losowym czasie. | Akceptacja nie jest skutecznością pamięci prospektywnej. |

Odrębność wewnętrzna na podstawie kart study.md oraz źródeł: MSC-AAL-P02 (main.tex) porównuje statyczny i adaptacyjny interfejs, kandydat na wynik główny: deklarowane wymagania umysłowe; P06 (study.md) ocenia trafną eskalację alarmów przy jawnym uzasadnieniu; MSC-ADHD-P01 (study.md i sections/07a_estimand_robustness.tex) dotyczy regulacji i odzyskania sprawności po zmianie reguły u dzieci z ADHD, z odrębnym klinicznym punktem końcowym. P08 dotyczy wykonania oddzielnej intencji prospektywnej u dorosłych po przerwaniu przy dwóch regułach dostarczenia sygnału. Nie współdzielić pierwszorzędowego kontrastu ani traktować latencji wznowienia jako miary regulacji emocji. Odrębność robocza, nie dowód rozłączności przyszłych danych.

Wykonalność: study.yaml i main.tex zawierają już roboczą hipotezę dwustronną, różnicę marginalnych ryzyk i jednostkę okazji; nie powielać tych prac w T02. ST-07 niezweryfikowane. Odczyty repozytoriów app-2d-desktop i app-carehome zwróciły 404 (UNAVAILABLE, nie dowód nieistnienia); integracja bibliotek niepotwierdzona. Prosta symulacja 2D z deterministycznym zegarem i zdarzeniami jest koncepcyjnie wykonalna bez specjalistycznej aparatury, lecz nie potwierdzono implementacji. Lokalny checkout i wymagane audit-live UNAVAILABLE (DNS github.com); odczyt źródeł przez uwierzytelniony konektor dostępny.

Decyzja T01: NO-GO dla twierdzenia o nowości prostego porównania, GO warunkowe dla dokumentacyjnego T02 po odbiorze T01, NO-GO dla pilotażu i badań do czasu spełnienia warunków oraz zgód. Potencjalny wkład: efekt przypisania reguły dostarczenia komunikatu po wystandaryzowanym przerwaniu przy równoważnej treści, liczbie i widoczności komunikatów oraz kontrolowanym rozkładzie opóźnień. Gdy sygnały różnią się momentem, jest on częścią interwencji; nie usuwać go post hoc jako zwykłej kowariaty. T02 powinno zdefiniować wspólną okazję do działania niezależnie od przypomnienia, odrębne punkty czasowe intencji i wznowienia, rejestr awarii oraz reguły cenzorowania. Rozważyć dopasowane czasowo scenariusze (yoking); jeżeli pełne wyrównanie znosi manipulację, interpretować efekt całej strategii, a nie izolowanego mechanizmu. Zachować dwustronną H1. Status naukowy i zgody bez zmian.

T01 pozostaje REVIEW_PENDING do E3; T02 nadal BLOCKED do odbioru. Nie wykonano testów repozytorium ani badań. Dalsza recenzja: sprawdzenie źródeł bezpośrednich, adekwatności kontrastu i aktualnego CI na dokładnym SHA.
