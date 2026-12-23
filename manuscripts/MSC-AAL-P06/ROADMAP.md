# Roadmap MSC-AAL-P06

Stan: IDEA / NEW_UNVERIFIED_IDEA. Plan nie zamraża protokołu ani nie autoryzuje akwizycji. Właściciel naukowy: Mateusz Pomianek.

- [x] T1: Potwierdzić nowość i odrębność wobec MSC-AAL-P02/P03; przegląd literatury i decyzja GO.
- [ ] T2: Populacje, bank, niezależny klucz i trafność treściowa. [Procedura](protocol/scenarios.md); panel.py, testy; panel otwarty.
- [ ] T3: Wybrać i uzasadnić narzędzia obciążenia i kontroli (polska wersja, licencja, trafność); odróżnić deklarowane zaufanie od polegania na alarmie. [Plan](protocol/measurement.md): RTLX 0.1.0 wybrany; oceny otwarte.
- [ ] T4: Zamrozić estymand H1, mianownik zbędnych eskalacji, plan modeli i braków; symulacja liczebności w Pythonie. [Plan](protocol/analysis.md): wybrano RD komórkowy, GLMM wrażliwość; H1 160, H2 320 + osobne pilotaże po 20 warunkowo. Zamrożenie po T2/T3 i weryfikacji mocy/braków.
- [ ] T5: Uzyskać wymagane zgody; pilotaż scenariuszy; dopiero po GO badanie główne i raport APA.

Bramka końcowa: udokumentowane dowody, testy na dokładnym SHA, ocena metodologiczna i decyzja właściciela. Statusy naukowe nie zmieniają się automatycznie.

## Historia T1 (2026-11-30/12-01)

Wstępna ocena P02/P03 i H1/H2 dała warunkowe GO dla koncepcji. Nie zachowano wtedy pełnej macierzy dowodów. 

## T1: nowość i wykonalność (2026-12-02)

Stan T1: GO dokumentacyjne (02.12.2026), F01–F04 odebrane zakresowo. R1. Baza: 13a51a9e9018313f85d8d7fdb938a6e1acff3009. [Recenzja E3](https://github.com/MatPomGit/arc-neuro/pull/112#pullrequestreview-6142111181).

### Kwerenda

Celowany przegląd internetowy, 2026-12-02, nie systematyczny. Wstępne terminy: AAL, smart home, remote activity monitoring, caregiver alerts, false alarms, escalation, autonomy, privacy, user confirmation, explainable AI, appropriate reliance. W E4 dodatkowo wyszukano:

- `("ambient assisted living" OR "smart home") caregiver alert escalation explanation decision user confirmation experiment`
- `caregiver alarm decision signal detection contextual explanation false alarm home monitoring`

Odczytano strony wydawców i PMC. Włączano prace dotyczące alarmów, decyzji, kontroli i obciążenia. Brak pełnego rejestru pierwotnych zapytań i wyników, deduplikacji, niezależnej selekcji i systematycznej kwerendy bazowej. Ponowny dostęp do tekstu Nahid i in. ograniczony przez CAPTCHA; dodatkowa praca z 2026 dostępna tylko we fragmencie wyniku wydawcy (błąd otwarcia). Nie wykazano nieistnienia równoważnego eksperymentu.

### Macierz dowodów (13 pozycji)

| Źródło | Zakres i wynik | Granica wnioskowania |
| --- | --- | --- |
| Berridge i Wetle (2020). https://doi.org/10.1093/geront/gnz068 | Wywiady z osobami starszymi i ich dziećmi; różnice preferencji monitorowania i prywatności. | Rozdzielić perspektywy; bez kontrastu H2. |
| Zmora i in. (2021). https://doi.org/10.3928/00989134-20201208-03 | Analiza mieszana reakcji opiekunów osób z demencją na powiadomienia RAM; znaczenie kontekstu. | Nie izoluje uzasadnienia przy stałym priorytecie. Errata PMID 33497444; bez zapożyczania liczb. |
| Gaugler i in. (2021). https://doi.org/10.1186/s12877-021-02634-8 | Randomizowana ocena całego systemu RAM i wyników opiekunów. | Obciążenie długotrwałe nie jest obciążeniem po bloku alarmów. |
| Schemmer i in. (2023). https://doi.org/10.1145/3581641.3584066 | Koncepcja i operacjonalizacja adekwatnego polegania na AI. | Sama częstość trafnych eskalacji nie mierzy adekwatnego polegania. |
| Fok i Weld (2024). https://doi.org/10.1002/aaai.12182 | Synteza niejednorodnych skutków wyjaśnień AI. | Nie zakładać korzyści ani bezpieczeństwa. |
| Fritz, R. L., Nguyen-Truong, C. K. Y., Phipps, J., Hinderlie, E. E., Rodriguez, Y. L., Nguyen, T. H., Barling, G., Mishuk, A., Schoonover, H., Zuber, C., & Rantz, M. (2026). A Community-in-the-Loop Approach to Smart Home Monitoring for Aging in Place: Mixed Methods Evaluation of a Co-Designed Prototype. JMIR Aging, 9, e88290. https://doi.org/10.2196/88290 | Ewaluacja prototypu u starszych mieszkańców; etapowe przekazywanie powiadomień. | Eskalacja znana; nie zidentyfikowano izolowanego kontrastu H1/H2. |
| Detels, L., Zhai, M., Cai, Z., & Trenz, M. (2026). Renegotiating autonomy and safety: disentangling tensions emerging for older adults living with smart monitoring systems. npj Health Systems, 3, 96. https://doi.org/10.1038/s44401-026-00154-4 | Badanie jakościowe napięć autonomia/bezpieczeństwo; propozycja powiadamiania najpierw użytkownika. | H2 może stanowić test ilościowy, nie nowy pomysł. |
| Ong i Coiera (2011). https://pmc.ncbi.nlm.nih.gov/articles/PMC3243147/ | Porównanie klinicznych powiadomień ustnych i pisemnych, przestrzeganie procedur przy transporcie pacjentów; SDT. | Inna populacja, zadanie i manipulacja. |
| Mitseva i in. (2012). https://doi.org/10.1155/2012/401705 | Badanie kontrolowane systemu gerontechnologicznego; akceptacja i satysfakcja opiekunów nieformalnych osób z zaburzeniami poznawczymi; eskalacja po braku reakcji. | Ocena pakietu funkcji, nie izolowane uzasadnienie ani kontrola potwierdzenia. |
| Fernandes, Miles i Lucena (2020). https://doi.org/10.2196/15407 | Symulacja ICU; algorytm szacuje prawdopodobieństwo fałszywego alarmu i oznacza komunikat. | Walidacja algorytmu, nie eksperyment zachowania opiekuna domowego. |
| Nahid, Ahad i Inoue (2025). https://doi.org/10.3390/s25216560 | Kontekstowe alarmowanie LLM/reguły w placówkach opieki. | Precedens techniczny; szczegóły wyników niezweryfikowane ponownie. |
| Muñoz, Serrano, Villa, Valdés i Botía (2012). https://doi.org/10.3390/s120506282 | AAL: tekstowe uzasadnienie, wykresy czujników i symulacja 3D wspierają ocenę alarmu. Demonstracja dwóch rzeczywistych przypadków; eksperymenty efektywności wskazano jako przyszłe. | Najbliższy precedens H1. Potencjalnie nowy jest kontrolowany kontrast treści przy stałym priorytecie i niezależnym kluczu, nie samo wyjaśnianie. |
| System initiative visibility and explanatory support depth shape older adults’ trust and decision acceptance in smart homes (2026). https://doi.org/10.1038/s41598-026-73748-5 | Według wyniku wydawcy: eksperyment 2 × 3, 96 osób starszych, widoczność inicjatywy i głębokość wyjaśnień; zaufanie i postrzegana kontrola. | Bliski H2; pełny tekst UNAVAILABLE. Akceptacja decyzji nie jest trafnością eskalacji opiekuna. Zweryfikować przed zamrożeniem protokołu. |

### Odrębność programu

- [P02: main.tex](https://github.com/MatPomGit/arc-neuro/blob/13a51a9e9018313f85d8d7fdb938a6e1acff3009/manuscripts/MSC-AAL-P02/main.tex): adaptacja interfejsu i wysiłek poznawczy użytkownika. P06 bada decyzję eskalacyjną opiekuna i odrębnie kontrolę użytkownika.
- P03 (arc-ai): [study.md](https://github.com/MatPomGit/arc-ai/blob/88c8f113544ca1639339d8d6396938e9265704e0/manuscripts/MSC-AAL-P03/study.md), [study.yaml](https://github.com/MatPomGit/arc-ai/blob/88c8f113544ca1639339d8d6396938e9265704e0/manuscripts/MSC-AAL-P03/study.yaml): benchmark ADL; YAML proponuje czułość zdarzeniową przy zadanym poziomie fałszywych alarmów, choć study.md nie ustala miary. P06 ocenia człowieka, nie detektor. Odczytano te trzy odnośniki na przypiętych SHA.
- P06 ([study.yaml](study.yaml), [main.tex](main.tex)): H1 różnica prawdopodobieństw trafnej eskalacji przy tym samym priorytecie, H2 osobny blok potwierdzania przekazania niepilnego alarmu. Bez wnioskowania o skuteczności klinicznej, związku H1/H2 lub walidacji detektora.

### Kryteria GO i warunki metodologiczne

F01: większy odsetek trafnych eskalacji może wynikać z liberalniejszego kryterium odpowiedzi, nie większej zdolności rozróżniania sytuacji. Zachować estymand H1; interpretować wraz z odsetkiem zbędnych eskalacji w ocenialnych próbach bez potrzeby interwencji. Analiza SDT (np. d′ i kryterium c) do rozważenia w T4, nie nowa hipoteza. Klucz referencyjny panelu nie może być ujawniony uczestnikowi. W T2 kontrolować priorytet, koszt przerwania, długość, ilość i trafność informacji; odróżnić efekt treści od formy.

F03: H2 dotyczy postrzeganej kontroli nad przekazaniem, nie autonomii ogólnej, obciążenia opiekuna ani bezpieczeństwa. Pozostałe cechy interfejsu równoważne; wyłącznie niepilne scenariusze. Reguła braku odpowiedzi, limit czasu i awaryjna eskalacja do ustalenia w T2, bez realnych powiadomień. Zaufanie deklarowane oddzielić od decyzji.

GO dla dokumentacyjnego T2. Potencjalny wkład: kontrolowany kontrast uzasadnienia przy stałym priorytecie i niezależnym kluczu oraz osobny test kontroli przekazywania. F02: nie deklarować pierwszeństwa wyjaśniania, eskalacji ani autonomii. Po ujawnieniu równoważnego eksperymentu zawęzić wkład do replikacji lub ponownie ocenić GO. NO-GO dla akwizycji i wdrożeń do właściwych zgód. Bez zmiany hipotez, statusu naukowego, protokołu i zakresu T1–T5.

### Dowody techniczne

F04: zachowano historię, przypięte źródła, zapytania E4 i ograniczenia dostępu. Zmiana tylko ROADMAP.md, PR #112. Audit-live i checkout UNAVAILABLE w poprzedniej iteracji (DNS); lokalnych testów na nowym HEAD nie wykonywano. Odbiór zbiorczy E5 i pełny CI HEAD/merge pozostają wymagane. Nie prowadzono badań, nie zatwierdzono ST-06 ani zgód.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T1–T5 i końcowy odbiór; autonomia, zaufanie i obciążenie opiekuna przy eskalacji; nie utożsamiać testu systemu z efektem użytkowym. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T1–T5 i końcowy odbiór, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

### Uzupełnienie 2026-12-23 (bez zmiany statusów)
T4: przygotowano model interpretacyjny i 48 ilustracyjnych kombinacji dwóch częstości eskalacji, z testami odtwarzalności. Model nie kwalifikuje próby ani nie zastępuje walidacji banku, skali, zgód lub odbioru naukowego.
