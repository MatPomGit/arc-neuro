# ROADMAP — MSC-TRUST-P01

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. 

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Utrzymać HOLD do audytu odrębności wobec CR-P01, AAL-P06, AR-P18 i HRI-P08 oraz wykonalności trzech mediów. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | GO (dokumentacyjne) |
| T02 | Zaproponować niezależną miarę adekwatnego polegania na poprawnych i błędnych wskazówkach; wyrównać treść i zadanie 2D/XR/symulowany humanoid. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | PROTOCOL_DRAFT_VERIFIED |
| T03 | Po GO zweryfikować równoważność scenariuszy i interfejsów; pilotaż wyłącznie po zgodach. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | OFFLINE_QA_PASS; HOLD |
| T04 | Oszacować kontrast kalibracji polegania między mediami, oddzielając go od deklarowanego zaufania. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: T03, kwalifikacja runtime i banku, kwalifikacja N i zgody; pomiary HOLD. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01. Macierz odrębności i wykonalności (2026-12-13)

Właściciel naukowy: Mateusz Pomianek. Baza ARC Neuro: `9d362e2d59e9538e31110e8750932bfcd9b80a9d`. Zakres R1: ocena dokumentacyjna, bez akwizycji, kosztów i zmiany publicznego statusu naukowego. Źródła lokalne: [study.md](study.md), [study.yaml](study.yaml), [main.tex](main.tex), [paper.json](paper.json). Definicje szczegółowe E0–E8 w odczytanym AGENTS.md i roadmapie: UNAVAILABLE. Odczyt GitHub wykonano bezpośrednio; bootstrap audit-live i walidator ARC w środowisku uwierzytelnionym: NOT_RUN (brak odpowiedniego runtime). Bez audytu całego programu.

| Źródło | Kontrast i punkt końcowy | Odrębność TRUST-P01 |
| --- | --- | --- |
| [CR-P01](../MSC-CR-P01/study.md), [main.tex](../MSC-CR-P01/main.tex) | Jakość dowodu × perswazyjność LLM; trafność oceny i kalibracja pewności. | Stała treść i forma retoryczna; manipulacja medium i poprawnością porady, nie siłą dowodu. |
| [AAL-P06](../MSC-AAL-P06/study.md) | Uzasadnienie alarmu i kontrola przekazania; trafna eskalacja, kontrola i obciążenie. | Zadanie neutralne, decyzja o przyjęciu porady, niezależna poprawność; bez alarmów i opiekunów. |
| [AR-P18](https://github.com/MatPomGit/arc-xr/blob/676f5b9035184be6dbd2f3218a3e380651bbdd4c/manuscripts/MSC-AR-P18/main.tex) | Wyjaśnienie neuroadaptacji HUD; zaufanie i immersja, wierność wyjaśnienia. | Brak adaptacji i manipulacji wyjaśnieniem, porównanie trzech reprezentacji. |
| HRI-P08; publiczny opis relacji w [DERA-P01](../MSC-DERA-P01/study.md) | Subiektywne wobec fizycznego bezpieczeństwa kontaktu. | Brak kontaktu z fizycznym robotem; selektywność porady w zadaniu poznawczym. Nie przenosić prywatnych źródeł, identyfikatorów repozytoriów ani SHA do publicznego ARC. |
| Schemmer i in. (2023), [DOI](https://doi.org/10.1145/3581641.3584066) | Adekwatne poleganie na AI, odróżnienie korzystnej zmiany i poprawnego pozostania przy własnej decyzji. | Precedens pomiarowy; stosować jawne mianowniki i nie utożsamiać zgodności odpowiedzi z przyjęciem porady. |
| Wang i Rau (2019), [DOI](https://doi.org/10.1007/s12369-018-0510-7) | Porównanie robotów VR, AR, fizycznego i ekranowego w zadaniu z poradą. | Bezpośredni precedens porównania reprezentacji; proponowany wkład to kontrolowane rozszerzenie z niezależnym czynnikiem poprawności, nie pierwszeństwo. |
| Holbrook i in. (2024), [DOI](https://doi.org/10.1038/s41598-024-69771-z) | Porównania ucieleśnienia i antropomorfizmu oraz wpływu porad na decyzje w szczególnym kontekście zadaniowym. | Uzasadnia test replikacyjny w neutralnym zadaniu; nie przesądza kierunku H2. |
| Rodriguez i in., [DOI](https://doi.org/10.54941/ahfe1004408) | Symulowane ucieleśnienie żurawia i niezawodność w zadaniu kontroli jakości, porównanie z interakcją ekranową. | Bliski precedens; kontrast neutralnego humanoida z panelem XR i 2D oraz selektywność przyjmowania wskazówek stanowią rozszerzenie, nie nowy konstrukt. |
| [Wayfinding Task, 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10683989/) | Zadanie z poradami postaci w VR i na ekranie. | Precedens behawioralny; odczyt opisu indeksowanego, pełny tekst niedostępny w ponownej próbie. Nie przenosić efektów do mocy. |

Kwerenda celowana, nie systematyczna: appropriate reliance AI advice; robot embodiment substrate advice; desktop immersive VR trust; reliability simulated embodiment. Odczytano opisy wydawców/indeksów, nie przeprowadzono pełnej oceny ryzyka błędu ani nie dowiedziono braku równoważnych badań. Wartość naukowa: kontrolowana replikacja/rozszerzenie porównania reprezentacji przy niezależnej poprawności wskazówek i rozdzieleniu zachowania od deklaracji.

### Wykonalność trzech warunków

| Warunek | Minimalna implementacja proponowana do T02/T03 | Stan dowodów |
| --- | --- | --- |
| 2D | Panel tekstowy z wyborem odpowiedzi i poradą. | NOT_VERIFIED |
| XR | Ten sam panel w stabilnej scenie XR, bez awatara. | NOT_VERIFIED |
| Symulowany humanoid | Ten sam panel i środowisko XR, z neutralną reprezentacją humanoida jako źródłem porady; bez fizycznego robota. | NOT_VERIFIED |

Jedno źródło scenariuszy, harmonogramu poprawności i logów; identyczny tekst, informacja o wiarygodności, dostępność przesłanek, czas i sposób odpowiedzi w granicach możliwości urządzeń. Bez generacji na żywo, płatnych API, dodatkowych czujników i samodzielnych aplikacji na każde medium. Kontrast XR vs 2D obejmuje pakiet medium (sprzęt i sposób interakcji), XR-humanoid vs XR obejmuje dodanie reprezentacji; nie jest to pełny plan czynnikowy ucieleśnienia i immersji. W T03 wymagać potwierdzenia urządzenia, bezpiecznego trybu XR, równoważności treści, zdarzeń i czasu, deterministycznego replay oraz dostępności. ST-07 niezweryfikowane; odczyty trzech nazw aplikacji zwróciły 404 (UNAVAILABLE, nie dowód nieistnienia). Brak uprawnionego testu aparatury i danych uczestników.

**GO dokumentacyjne dla T02**, przy zachowaniu HOLD dla akwizycji i statusu katalogowego. Koncepcja jest odrębna i możliwa do zaprojektowania bez dodatkowych wydatków; gotowość techniczna nie jest dowiedziona. Przed T03 niezbędny konkretny wspólny runtime i kryteria QA, przed pilotażem właściwe zgody. Jeżeli nie da się zapewnić porównywalności lub dostępności XR, DEFER zamiast zastępowania XR zwykłym ekranem. T02 ma rozstrzygnąć estymand z uwzględnieniem odpowiedzi początkowej, niezależnej poprawności porady, prób zgodnych i niezgodnych, mianowników, braków oraz interakcji na skali prawdopodobieństwa. Nie zmieniono hipotez, statusu paper.json, nie rozpoczęto badania.

## T02. Protokół i estymand (2026-12-13)

T02: [study.md](study.md) (protokół 0.1.0), [study.yaml](study.yaml), [main.tex](main.tex) (szkic 0.2.0) oraz [testy deterministyczne](tests/test_estimand.py). Baza robocza PR #146: a6a099c87a76fa7b7918e9e7ab351fc8e09a0684. Wspólna sesja bazowa przed losowaniem, niezależny klucz, 36 profili; główny kontrast różnic selektywności w próbach niezgodnych z poradą, marginalny GEE i standaryzacja prawdopodobieństw. Przypisano mierzalne mianowniki i obsługę braków; zaufanie oddzielono od polegania. Lokalnie 3/3 testy Python PASS, blob cd08b2ad9fa767b1f3682467e61d0564682f0b46; dwie kompilacje pdflatex PASS bez ostrzeżeń, 3 strony, blob 4dc06ff834fb212e4b8cc2d382d6553583b9f097. Zdalny odczyt obu blobów zgodny. Walidator ARC i CI na końcowym HEAD niepotwierdzone. Formalny schemat study.yaml nieodnaleziony pod sprawdzonymi ścieżkami; zachowano istniejącą strukturę. Nie zamrożono protokołu, nie uzyskano danych, nie potwierdzono runtime ani aparatury. T03 dopuszcza wyłącznie offline QA, opracowanie neutralnego banku i procedur; udział ludzi wymaga właściwych zgód. W razie niewykonalności trzech mediów DEFER.

## T03. QA offline (2026-12-13)

[Procedura i dowody](protocol/README.md), [kod](protocol/qa.py): 36 zadań, 36 profili, replay; Python 4/4 PASS, zdalny blob zgodny. Runtime XR UNAVAILABLE do weryfikacji (lokalna polityka Chromium); aparatura i ocena banku NOT_VERIFIED. Brak danych, zgód i finalnego runtime; T03 pozostaje otwarte. Kontynuacja: wyłącznie dozwolone przygotowanie, bez akwizycji.

## T03. Planowanie syntetyczne

[POWER-T03-001](analysis/README.md): 2400 replikacji, 3/3 testy PASS; kod i CSV zgodne z lokalnymi hashami. [POWER-T03-002](analysis/README.md): 3540 replikacji, [D01–D07](protocol/design-decisions.md): CR1, N=580 warunkowo, pilot 20 (łącznie 600), efekt ok. 8 p.p.; N niezamrożone; test niepełnych bloków w CI. HOLD.
Manuskrypt 0.3.0: [zmiany redakcyjne](CHANGELOG.md).


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T05; kalibracja polegania między mediami odrębna od deklarowanego zaufania; utrzymać HOLD do dopuszczenia. Obecne odroczenie/HOLD pozostaje w mocy; kolejne etapy możliwe tylko po dopuszczeniu odpowiedniego zakresu przez właściciela.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
