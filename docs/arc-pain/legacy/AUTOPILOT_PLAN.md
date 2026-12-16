# Historyczny plan realizacji: arc-pain

**ARCHIWUM (2026-12-05):** dokument opisuje snapshot z 13.10.2026 i wyłącznie dawny podprogram M01–M06. Symbole P01–P10 w tabeli oznaczają historyczne identyfikatory zadań, a nie artykuły MSC-PAIN-P01–P10. Dokument nie jest aktywną kolejką. Bieżące zadania i zakresy: [PROGRAM.md](../PROGRAM.md) oraz ROADMAP.md każdego artykułu. Nie uruchamiać dawnych zadań ponownie bez uzgodnienia z aktualnymi dowodami.

**Wersja dokumentu: 1.0.0. Data: 2026-10-13.**
**Status: plan prac, zadania poniżej nie są oznaczone jako wykonane.**

Plan jest rozwinięciem aktualnego PROJECT_STATE.yaml i istniejących protokołów. Nie zmienia hipotez, kryteriów, zamrożonych metod ani statusu zgłoszeń. Źródła naukowe oraz dowody pozostają w dotychczasowych rejestrach. Przed wykorzystaniem historycznych ustaleń porównaj je z bieżącym main i właściwą roadmapą.

**Przeanalizowany main SHA:** `688512bc54a30173fd5fddb4b2b325d573e20fa7`

**Stan odczytany ze źródeł:** Sześć kierunków: teoria, modele i syntezy źródeł. M01 ma pełny szkic, lecz niezależna ocena nowości i część kontroli pełnych tekstów pozostają otwarte.

**Pierwszy pakiet:** Domknąć audyt źródeł M01 i przygotować materiał do niezależnej oceny nowości

## Źródła i istniejące instrukcje

- [AGENTS.md](https://github.com/MatPomGit/arc-pain/blob/688512bc54a30173fd5fddb4b2b325d573e20fa7/AGENTS.md)
- [PROJECT_STATE.yaml](https://github.com/MatPomGit/arc-pain/blob/688512bc54a30173fd5fddb4b2b325d573e20fa7/PROJECT_STATE.yaml)
- [README.md](https://github.com/MatPomGit/arc-pain/blob/688512bc54a30173fd5fddb4b2b325d573e20fa7/README.md)
- [docs/research_workflow.md](https://github.com/MatPomGit/arc-pain/blob/688512bc54a30173fd5fddb4b2b325d573e20fa7/docs/research_workflow.md)
- [manuscripts/01_core_model/READINESS.md](https://github.com/MatPomGit/arc-pain/blob/688512bc54a30173fd5fddb4b2b325d573e20fa7/manuscripts/01_core_model/READINESS.md)
- [manuscripts/publication_matrix.yaml](https://github.com/MatPomGit/arc-pain/blob/688512bc54a30173fd5fddb4b2b325d573e20fa7/manuscripts/publication_matrix.yaml)
- [protocols/README.md](https://github.com/MatPomGit/arc-pain/blob/688512bc54a30173fd5fddb4b2b325d573e20fa7/protocols/README.md)

## Kolejność zadań

Zadania bez zależności można przygotowywać niezależnie. Właściwe badanie wymaga spełnienia wszystkich bramek jego istniejącego protokołu. AI przygotowuje materiały i analizy; operator wykonuje pomiary urządzeń, a zespół badawczy badania uczestników.

| ID | Zadanie | Wykonawca | Poprzedniki / warunki | Rezultat | Kryterium ukończenia |
| --- | --- | --- | --- | --- | --- |
| P01 | Sprawdzić wszystkie aktualnie cytowane źródła M01 w pełnym tekście oraz korekty i wycofania | AI | brak | Aktualizacja istniejącego audytu źródło–twierdzenie | Każde źródło ma poziom weryfikacji i lokalizację dowodu; brak dostępu oznaczony jawnie |
| P02 | Przygotować zestaw różnic względem konkurencyjnych teorii i pytania do niezależnego badacza | AI, następnie niezależny badacz | P01 | Ocena nowości i kontrargumentów M01 | Różnica naukowa przetrwała krytykę albo zapisano REVISE/NO-GO; autopilot nie zastępuje wymaganej oceny ludzkiej |
| P03 | Uzgodnić deklaracje autora, aktualne wytyczne czasopisma i zbudować końcowy PDF M01 | AI + autor | P02 | READINESS i wersjonowany PDF | APA7, odnośniki, wszystkie strony i metadane sprawdzone; zgłoszenie pozostaje decyzją autora |
| P04 | Zamrozić rozwojowy zakres M02; zbadać wolną temperaturę, szum, błędny generator i odzyskiwanie modeli | AI + lokalne obliczenia | brak, niezależnie od P01 | Raport wieloseedowy i manifest M02 | Raport zawiera niepewność, nieudane odzyskanie i porównania; nie tylko przypadek znanych parametrów |
| P05 | Wykonać rzeczywiste wyszukiwanie M03, deduplikację, screening i ekstrakcję według protokołu | AI + weryfikator screeningu | protokół M03 ustalony prospektywnie | Rejestr wyszukiwania, decyzje, macierz i PRISMA-ScR | Liczby wynikają z eksportów baz, a wykluczenia mają powody |
| P06 | Sprawdzić wykonalność M04 na dostępnych efektach i ich kowariancji | AI | odpowiednie pełne teksty | protocols/M04/feasibility_gate.md i ekstrakcja | GO tylko dla porównywalnych niezależnych efektów; w przeciwnym razie rewizja lub STOP |
| P07 | Po GO ustalić model agregacji M04 i wykonać syntezę z analizami wrażliwości | AI + ocena metodologiczna | P06 GO + prospektywny freeze/rejestracja | Raport analizy wtórnej M04 | Zachowano jednostkę analizy, zależności efektów i brakujące dane |
| P08 | Uzupełnić macierz zadań i kontrastów M05; sprawdzić odwrotne wnioskowanie oraz odrębność wkładu | AI | źródła pierwotne | protocols/M05/evidence_matrix.csv i decyzja GO/REVISE | Nowy wkład metodologiczny; jeśli brak, połączenie z M01 zgodnie z mapą publikacji |
| P09 | Dokończyć ODD M06 i reguły agentów; porównać alternatywne polityki, sieci, seedy i ablacje | AI + lokalne obliczenia | zamrożona specyfikacja | Raport M06, konfiguracje i manifest | Wynik nie jest wyłącznie efektem zakodowanego wzorca; raport obejmuje granice i wyniki zerowe |
| P10 | Dla każdego projektu z GO wygenerować liczby/figury, uzupełnić claim ledger i przejść kontrolę manuskryptu | AI + autor | odpowiednie P03–P09 | Pakiety publikacyjne per M01–M06 | Każdy artykuł ma własny wkład i odtwarzalne wsparcie twierdzeń |

## Ścieżki publikacyjne

To istniejące kierunki programu, w tym kandydaci warunkowi. Ich liczba nie jest obietnicą liczby publikacji. Zakres artykułu wynika z rzeczywistych dowodów.

| Manuskrypt | Kroki | Bramka / ograniczenie interpretacji |
| --- | --- | --- |
| M01 | Pełne teksty → krytyka rywali → niezależna ocena nowości → PDF/deklaracje → decyzja autora | Niezależny ludzki review pozostaje wymagany |
| M02 | Model i nuisance parameters → odzyskiwanie wieloseedowe → misspecification → niepewność → artykuł | Syntetyczny zakres dowodów |
| M03 | Protokół → eksporty baz → deduplikacja → screening → charting → synteza | Nie zastępować przeglądu mapowaniem punktowym |
| M04 | Ekstrakcja wykonalności → GO/STOP → prospektywny plan → metaanaliza → artykuł | Warunkowy, bez wymuszonej metaanalizy |
| M05 | Macierz zadań/kontrastów → audyt wnioskowania → ocena nowości → synteza | Warunkowy, możliwość połączenia z M01 |
| M06 | ODD → alternatywne polityki → symulacje → ablacje i wrażliwość → artykuł | Bez rekrutacji uczestników |

## Zapis wyniku każdego zadania

1. Zweryfikuj bieżący SHA, AGENTS.md, PROJECT_STATE.yaml i właściwy protokół
2. Wykonaj jeden zakres prac z powyższej tabeli i zapisuj wyniki w jego istniejącej lokalizacji
3. Uruchom właściwe testy lub analizę; zapisz dokładne polecenie, wersję, wynik i ograniczenia
4. Zarejestruj rzeczywisty artefakt i jego sumę; zaktualizuj istniejący TODO, evidence/claim ledger oraz PROJECT_STATE.yaml tylko w zakresie faktycznej zmiany
5. Zamknij zadanie dopiero po spełnieniu kryterium; jeśli jest zablokowane, zapisz brak i przejdź do zadania bez tej zależności

Dodatkowy koszt usług: 0. Ciężkie obliczenia wymagają zweryfikowanej gotowości lokalnego sprzętu. Andromeda nie jest uruchamiana automatycznie. Nie przechowuj danych uczestników, sekretów ani licencjonowanych pełnych tekstów w Git.

## Weryfikacja tego planu

Użyto funkcji analyse_paths z research_repo_audit.py oraz compile_status z research_portfolio_status.py projektu research-autopilot. Odczytano przypięte źródła, zweryfikowano ich Git blob SHA i kompletność drzewa plików. Kontrola struktury nie ocenia jakości naukowej i nie zastępuje kontroli pełnych tekstów, danych ani metod.

Przed dopisaniem do tego dokumentu zwiększ numer wersji zgodnie ze schematem 1.x.x. Nie zmieniaj historycznego SHA tak, aby wyglądał na nowy audyt.
