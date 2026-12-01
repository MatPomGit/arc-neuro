# Roadmap MSC-AAL-P06

Stan źródłowy: IDEA / NEW_UNVERIFIED_IDEA. Plan proponowany, nie stanowi zamrożenia protokołu ani autoryzacji akwizycji. Właściciel naukowy: Mateusz Pomianek.

- [ ] T1: Potwierdzić nowość i odrębność wobec MSC-AAL-P02/P03; przegląd literatury i decyzja GO.
- [ ] T2: Ustalić populacje, scenariusze i niezależny klucz poprawności; ocenić trafność treściową.
- [ ] T3: Wybrać i uzasadnić narzędzia obciążenia i kontroli (polska wersja, licencja, trafność); odróżnić deklarowane zaufanie od polegania na alarmie.
- [ ] T4: Zamrozić estymand H1, mianownik zbędnych eskalacji, plan modeli i braków; symulacja liczebności w Pythonie.
- [ ] T5: Uzyskać wymagane zgody; pilotaż scenariuszy; dopiero po GO badanie główne i raport APA.

Bramka końcowa: udokumentowane dowody, testy na dokładnym SHA, ocena metodologiczna i decyzja właściciela. Statusy naukowe nie zmieniają się automatycznie.

## Ustalenia wstępne T01/T1 (2026-11-30/12-01)

Wstępnie przeanalizowano odrębność wobec P02/P03 oraz hipotezy H1–H2. Przegląd literatury był niepełny; warunkowe GO dotyczy dalszego opracowania koncepcji, nie rozpoczęcia badania. T1 pozostaje otwarte: konieczne jest potwierdzenie nowości i kryteriów odrębności na źródłach.

Zachowano wyłącznie dostępne streszczenie wcześniejszego przeglądu dokumentacyjnego. Pełna macierz dowodów i pierwotne materiały nie są dostępne; aktualny audyt źródeł i testy nie zostały wykonane. Notatka nie zmienia kryteriów odbioru, statusu naukowego ani zgód.


## T1: celowana weryfikacja nowości i wykonalności (2026-12-02)

**Stan:** materiał do odbioru E3; zadanie pozostaje otwarte do oceny dowodów. Właściciel: Mateusz Pomianek. Ryzyko R1. Baza main: 13a51a9e9018313f85d8d7fdb938a6e1acff3009. Odczytano AGENTS.md, kartę study.md, study.yaml, main.tex, katalog i istniejący PR #112. Nie zmieniono hipotez ani statusu naukowego.

### Metoda i zakres kwerendy

Celowana kwerenda internetowa z 2026-12-02, nie przegląd systematyczny. Zapytania anglojęzyczne łączyły: ambient assisted living / smart home / remote activity monitoring; caregiver alerts / false alarms / escalation; autonomy / privacy / user confirmation; explainable AI / appropriate reliance / decision accuracy. Dobór źródeł według bezpośredniości związku z H1/H2 i obecności empirycznych danych lub syntezy krytycznej. Odczytano dostępne abstrakty i fragmenty pełnych tekstów; nie przeprowadzono kompletnego wyszukiwania bazowego, deduplikacji ani niezależnego screeningu. Wynik nie dowodzi braku wcześniejszych identycznych eksperymentów.

### Macierz dowodów

| Źródło i identyfikator | Co już wiadomo | Granica wnioskowania dla P06 |
| --- | --- | --- |
| Berridge i Wetle (2020), Why Older Adults and Their Children Disagree About In-Home Surveillance Technology, Sensors, and Tracking. https://doi.org/10.1093/geront/gnz068 | Wywiady z osobami starszymi i ich dziećmi wskazują różnice preferencji monitorowania i znaczenie prywatności oraz współdecydowania. | Uzasadnia rozdzielenie perspektyw; nie testuje kontrastu potwierdzenia alarmu w H2. |
| Zmora i in. (2021), Dementia Caregivers' Experiences and Reactions to Remote Activity Monitoring System Alerts. https://doi.org/10.3928/00989134-20201208-03 | Analiza mieszana powiadomień RAM wskazuje znaczenie kontekstu, trafności i sposobu dostarczenia alarmu. | Bezpośrednie uzasadnienie badania reakcji opiekuna; nie izoluje efektu wyjaśnienia przy stałym priorytecie. Istnieje errata (PMID 33497444); nie przenoszono wartości liczbowych. |
| Gaugler i in. (2021), Remote activity monitoring for family caregivers of persons living with dementia: a mixed methods, randomized controlled evaluation. https://doi.org/10.1186/s12877-021-02634-8 | Randomizowana ocena całego systemu RAM i wyników opiekunów, w tym obciążenia. | Nie utożsamiać efektu instalacji systemu z krótkotrwałym obciążeniem po bloku alarmów; nie zakładać korzyści. |
| Schemmer i in. (2023), Appropriate Reliance on AI Advice: Conceptualization and the Effect of Explanations. https://doi.org/10.1145/3581641.3584066 | Koncepcja i eksperymentalna operacjonalizacja adekwatnego polegania na rekomendacjach AI. | H1 obejmuje tylko trafne eskalacje; sama czułość decyzji nie wystarcza do wykazania adekwatnego polegania. Potrzebny równoległy wynik zbędnych eskalacji. |
| Fok i Weld (2024), In search of verifiability: Explanations rarely enable complementary performance in AI-advised decision making. https://doi.org/10.1002/aaai.12182 | Synteza pokazuje niejednorodne efekty wyjaśnień i ryzyko nadmiernego polegania na automatyzacji. | H1 jest falsyfikowalna; wyjaśnienie nie może automatycznie oznaczać lepszej decyzji ani większego bezpieczeństwa. |
| A Community-in-the-Loop Approach to Smart Home Monitoring for Aging in Place (2026). https://aging.jmir.org/2026/1/e88290 | Ewaluacja prototypu z etapowym kierowaniem niepotwierdzonych alarmów do osób wspierających i personelu; preferencja kontaktu ludzkiego. | Najbliższy funkcjonalny precedens: samo stopniowanie alarmów nie jest nowością. Nie wykazano w odczytanym materiale kontrolowanego kontrastu H1 ani H2 w rozumieniu P06. |
| Renegotiating autonomy and safety: disentangling tensions emerging for older adults living with smart monitoring systems (2026). https://doi.org/10.1038/s44401-026-00154-4 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13649674/ | Badanie jakościowe opisuje napięcia autonomia–bezpieczeństwo i proponuje kierowanie powiadomienia najpierw do użytkownika, gdy jest to możliwe. | H2 nie jest nową ideą projektową; potencjalny wkład stanowi jej kontrolowane, ilościowe sprawdzenie. |

### Odrębność w obrębie programu

- P02 (arc-neuro, manuscripts/MSC-AAL-P02/main.tex): manipulacja adaptacją interfejsu Smart Home, wynik dotyczący wysiłku poznawczego użytkownika. P06 manipuluje treścią alarmu i kontrolą przekazania, bada decyzję eskalacyjną opiekuna i odrębnie kontrolę użytkownika. Wspólna infrastruktura nie oznacza wspólnego wyniku głównego.
- P03 (arc-ai, manuscripts/MSC-AAL-P03/study.md i study.yaml): benchmark detekcji anomalii ADL, proponowana czułość zdarzeniowa przy zadanym poziomie fałszywych alarmów. P06 bada decyzję człowieka po otrzymaniu komunikatu, a nie trafność detektora. Wejściowe scenariusze i prawda referencyjna muszą być ustalone niezależnie od decyzji opiekuna.
- P06 (study.yaml, main.tex): H1 różnica prawdopodobieństw trafnej eskalacji przy tym samym priorytecie; H2 osobny blok potwierdzenia przekazania w sytuacjach niepilnych. Nie wolno deklarować wspólnej skuteczności klinicznej, przyczynowej zależności H1–H2 ani walidacji detektora na podstawie tych kontrastów.

### Kryteria i decyzja

Potencjalna nowość: kontrolowane oszacowanie efektu treści uzasadnienia przy stałym priorytecie alarmu i jawnej prawdzie referencyjnej, w kontekście decyzji opiekuna AAL; osobny test kontroli użytkownika nad przekazaniem niepilnego alarmu. Nie deklarować pierwszeństwa samego mechanizmu eskalacji, autonomii ani wyjaśnialności.

Warunkowe GO dla przygotowania T2 po odbiorze T1. Warunki: rozdzielenie trafnej i zbędnej eskalacji, kontrola treści i długości komunikatu oraz kosztu przerwania, niezależny klucz poprawności, brak opóźniania alarmów pilnych w H2, osobne traktowanie deklarowanego zaufania i decyzji. Przy wykryciu wcześniejszego równoważnego eksperymentu zawęzić wkład do replikacji lub ponownie ocenić GO. Nie zamrażać protokołu, nie deklarować skuteczności, nie rekrutować i nie uruchamiać badania. NO-GO dla akwizycji i wdrożenia do czasu właściwych zgód.

### Dowody techniczne i ograniczenia

Dostęp do repozytorium i gałęzi przez GitHub potwierdzony; istniejący PR #112 obejmował dotychczas P02. Lokalny git ls-remote zakończył się błędem DNS (Could not resolve host: github.com), zatem checkout i wymagany audit-live UNAVAILABLE w tym środowisku. Nie wykonywano badań, kompilacji ani testów Python na aktualnym HEAD. Weryfikacja CI i review dokładnej rewizji pozostaje bramką odbioru. Brak danych, zgód i walidacji ST-06 nie jest wynikiem negatywnym.
