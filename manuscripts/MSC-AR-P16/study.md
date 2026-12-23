# MSC-AR-P16 — Paradoks emocjonalnej adaptacji: ochrona przed dyskomfortem a tolerancja frustracji

**Program:** `arc-neuro` · **obszar:** `affect` · **rodzaj:** `IDEA` · **etap źródłowy:** `IDEA_UNREVIEWED`.

Właściciel naukowy (`scientific_owner`): Mateusz Pomianek.

## Projekt badania

**Przedmiot:** Paradoks emocjonalnej adaptacji: ochrona przed dyskomfortem a tolerancja frustracji.

- **Proponowany wynik główny:** Prawdopodobieństwo poprawnego wznowienia zadania po wyłączeniu adaptacji, w ciągu 30 s od standardowego zakłócenia (H2, zgodnie z [manuskryptem](main.tex) i [planem](study.yaml)). H1 dotyczy deklarowanej frustracji podczas treningu, ocenianej odrębnie po treningu. Estymand, kryteria poprawności, jednostka analizy i zasadność progu wymagają doprecyzowania przed akwizycją.
- **Zakres i odrębność:** Wstępny audyt [T01](ROADMAP.md) potwierdza odrębność hipotez od MSC-AR-P08: wznowienie po zakłóceniu wobec poprawności nowego zadania po odroczeniu. Wznowienie nie jest swoistą miarą tolerancji frustracji. Pełna nowość i trafność konstruktu pozostają niepotwierdzone.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-AR-P08`.

## Operacjonalizacja T02 (projekt prospektywny)

Ochrona przed dyskomfortem oznacza politykę redukującą trudność w odpowiedzi na zdefiniowany sygnał frustracji, a nie cechę uczestnika. Komparator aktywny utrzymuje wyzwanie w bezpiecznych granicach; warunek statyczny jest dodatkowym punktem odniesienia. Szczegóły polityk i granice bezpieczeństwa należą do T03.

H1: frustracja sytuacyjna oznacza deklarowane nasilenie frustracji związanej z treningiem. Kandydat miary: pojedyncza skala numeryczna 0–10 (0: brak frustracji, 10: maksymalna odczuwana frustracja), bezpośrednio po treningu, z identycznym pytaniem w każdej grupie: „Jak silną frustrację odczuwałeś(-aś) podczas właśnie zakończonego treningu?” Nie jest to zwalidowana skala cechy. Kontrast: średnia w grupie redukcji trudności minus średnia w grupie utrzymania wyzwania; oczekiwany znak ujemny.

H2: behawioralny wskaźnik tolerancji frustracji oznacza wznowienie działania po wspólnym zakłóceniu, bez adaptacji. Jednostka analizy: uczestnik, jedna uprzednio określona próba główna. Początek okna: moment ponownego udostępnienia działania po zakończeniu zakłócenia; zdarzenie: pierwsza poprawna odpowiedź zgodna z regułą zadania, do 30 s włącznie. Y=1 dla zdarzenia; Y=0 dla pełnego obserwowanego okna bez zdarzenia. Awaria, wycofanie zgody lub przerwanie ze względów bezpieczeństwa przed klasyfikacją oznaczają brak wyniku, nie automatycznie Y=0. Raportować przyczyny i liczebności według przydziału. Próg 30 s pochodzi z istniejącej H2, pozostaje roboczy; ocena wrażliwości i wykonalności przed zamrożeniem protokołu.

Kandydat estymandu głównego: różnica marginalnych prawdopodobieństw Y=1 między przydziałem do utrzymania wyzwania a przydziałem do redukcji trudności, w populacji randomizowanej; oczekiwany znak dodatni. Analiza według przydziału; braki mogą być informacyjne, zwłaszcza przerwania bezpieczeństwa. Raportować je według przydziału i przyczyny; dla binarnego H2 przedstawić granice skrajne różnicy ryzyka, przypisując brakom w każdej grupie kolejno 0 lub 1. Nie zastępować tych granic analizą kompletnych przypadków. Dla H1 analogiczne granice wykorzystują zakres 0–10. Analizę główną i założenia identyfikacyjne ustalić przed akwizycją z uwzględnieniem zasad zgody i retencji danych. Wynik nie identyfikuje samodzielnie mechanizmu emocjonalnego. Kontrolować kompetencje bazowe przez pomiar przed randomizacją, rejestrować osobno latencję pierwszej próby działania (niezależnie od poprawności), poprawność i latencję pierwszej poprawnej odpowiedzi oraz deklarowaną frustrację; nie uzależniać głównego kontrastu od zmiennych potreningowych.

Paradoks oznacza współwystępowanie oczekiwanych kierunków H1 i H2, a nie różnicę między wynikami o różnych jednostkach. Wniosek o paradoksie wymaga dowodów dla obu kontrastów; sam H2 nie wystarcza. Proponowana reguła koniunkcyjna (intersection-union test, IUT): oba jednostronne testy muszą odrzucić odpowiednio H0F: różnica średnich ≥ 0 i H0Y: różnica ryzyka ≤ 0 przy alfa=0,05 każdy. Globalne p to maksimum obu p; korekta Bonferroniego nie jest wymagana dla samej koniunkcji. Osobne twierdzenia potwierdzające poza koniunkcją wymagają odrębnej kontroli wielokrotności. Raportować oba efekty z przedziałami ufności i wrażliwość na braki; minimalne efekty praktyczne i plan mocy ustalić przed zamrożeniem. Brak danych, zgody i walidacji pomiaru; projekt nie jest zatwierdzonym protokołem.

## Procedura T03

[Projekt warunków i bezpieczeństwa](protocol/T03.md) oraz [model offline](protocol/policy.py). Parametry wymagają zatwierdzenia; model nie steruje ekspozycją ludzi.

## Pomiar odroczony T04

[Projekt retencji i bliskiego transferu](protocol/T04.md): proponowany T1 po 7 dniach, okno 6–8 dni, dwie równoważone próby bez adaptacji. Wyniki eksploracyjne; H2 pozostaje pierwszorzędowy. Okno T1: 144–192 godzin od zakończenia T0 do rozpoczęcia T1; poza oknem brak w analizie docelowej i osobna analiza wrażliwości. Kolejność losowana w zrównoważonych parach w obrębie grupy. Przy równoczesnym przerwaniu i odpowiedzi lub końcu okna pierwszeństwo ma przerwanie; przyczynę rejestrować odrębnie zgodnie ze zgodą. [Klasyfikator offline](protocol/transfer.py) służy wyłącznie testom syntetycznym.

## Stanowisko badawcze

**`ST-03`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-xr`** (`APP-ARC-07`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-audio`**: status `SCOPE_CONSOLIDATED_PLAN`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.
- **`lib-track`**: status `NEW_SCAFFOLD_EXISTS`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.
- **`lib-unity`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.
- **`lib-vis`**: status `RENAMED_ARCHITECTURE_ONLY`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.
- **`OptiCore`**: status `PRIVATE_REPOSITORY_EXISTS`, proponowana zależność przez `app-xr`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Źródłowe materiały rozwija publiczny projekt [`arc-xr`](https://github.com/MatPomGit/arc-xr); oryginalny identyfikator `XR-IDEA-10`.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

Decyzja projektowa 2026-12-13 ([T05](protocol/T05.md)): Robocze cele praktyczne: 1 punkt frustracji (10% zakresu skali) i 0,15 różnicy ryzyka wznowienia (15 dodatkowych wznowień na 100 uczestników). To cele projektowe, nie zwalidowane MCID. Przy SD frustracji ≤3,33, około 10% braków i dotychczasowym przybliżeniu 191 obserwowanych na ramię, scenariusz rekrutacji wynosi 220 R + 220 W + 60 S (500 łącznie); S tylko opisowy/eksploracyjny. Ustalić końcowe N wielokrotności 20 po niezależnej kalibracji SD, bazowego ryzyka, braków i dokładnej symulacji mocy IUT; nie zwiększać efektu, aby dopasować N. Brak odporności znaku na skrajne braki wyklucza twierdzenie o odporności na MNAR.


## T05: symulacja planistyczna IUT (2026-12-23)
Wykonano 72 scenariusze po 5000 replik syntetycznych (360000 replik); kod i pełny CSV: [iut_planning.py](protocol/iut_planning.py), [iut_planning.csv](protocol/iut_planning.csv). Dla roboczych efektów 1 pkt/0,15, 220 na ramię i 10% MCAR: moc koniunkcji 0,8394–0,8598; przy 20% MCAR 0,7792–0,8166. Maksimum odrzucenia w badanych scenariuszach zerowych 0,0554 (MC SE około 0,0031 przy p=0,05). Wynik modelowy, bez danych ludzi; nie stanowi zamrożenia protokołu, zatwierdzenia N ani odporności na MNAR. T05 PARTIAL, T06 BLOCKED. Berger i Hsu (1996, sekcja 3, tw. 1), pełny tekst autora; Soderstrom i Bjork (2015, s. 176–177, pożądane trudności), pełny tekst autorów. 
