# ARC-PAIN: program dziesięciu artykułów

**Aktualizacja organizacyjna:** 2026-12-16. **Stan historyczny opisany poniżej:** 2026-12-05. Właściciel naukowy: Mateusz Pomianek. Kanoniczny zakres P01–P10; starsza dokumentacja M01–M06 zachowuje proweniencję i odnosi się do podprogramu P01–P06. Brak nowych wyników ludzkich, ukończonej metaanalizy i autoryzacji rekrutacji.

## Układ zasobów

Ten plik jest kanonicznym indeksem dziesięciu artykułów P01–P10, niezależnym od P01. [Archiwum robocze P01–P06](legacy/README.md) zachowuje audyty, wspólne rejestry, procedury oraz wykonywalny kod i dane syntetyczne. Metody, statusy, protokoły i zadania poszczególnych artykułów pozostają w ich odrębnych katalogach `manuscripts/MSC-PAIN-Pxx/`. Bibliografia jest wspólna dla repozytorium. Nie ma drugiej kopii manuskryptów ani nowej kolejki zadań.

Bez zmian w danych, modelach, hipotezach, autorstwie i decyzjach naukowych. Historyczne ścieżki i identyfikatory w rejestrach dowodowych zachowano; rozwiązuje je [audyt ścieżek](legacy/scripts/audit_research.py). Wersje sprzed przeniesienia są dostępne w [migawce Git 3811bce](https://github.com/MatPomGit/arc-neuro/tree/3811bcee84951cb98197af4019de7bd72582c784). Z dawnego katalogu zachowano wszystkie 104 pozostałe pliki; jedyny identyczny duplikat to pełny tekst CC BY 4.0, dostępny w [głównej licencji repozytorium](../../LICENSES/CC-BY-4.0.txt). Testy obu współdzielonych zestawów pozostają w obowiązkowym CI; zob. [runbook](legacy/docs/runbook.md).

### Rejestr zasobów (v1.1.0, 2026-12-16)

[Rejestr powiązań zasobów](resource-register.csv) obejmuje 104 przeniesione pliki, 12 dokumentów dodanych w PR #168 oraz 13 kanonicznych odwołań między artykułami (bez kopiowania źródeł). Jest to kanoniczny indeks lokalizacji i zakresów, nie nowy rejestr twierdzeń ani dowodów. `applicable_articles` wskazuje uzasadniony zakres tematyczny, także historyczny, a nie potwierdzone wykorzystanie ani wynik badania. `readme_articles` i `readme_label` określają rzeczywiste odnośniki w jednolitej sekcji `Shared research resources`; nie wszystkie dopuszczalne zasoby muszą być bezpośrednio podlinkowane. Statusy opisują rolę zasobu; status dowodu pozostaje w jego źródle. W article.yaml sekcje study.description i roadmap.plan wskazują właściwe zasoby w kontekście badania i zadań, a study.provenance zachowuje odwołanie do wspólnego indeksu bez powielania schematu. Historyczne ścieżki w protocol.yaml rozwiązuj przez `resolve_path` istniejącego audytu. Identyfikatory zasobów są trwałe. Puste pola źródłowe oznaczają nowy dokument programu lub istniejące źródło między artykułami; przy kontynuacjach wskazują oryginalny plik rodzicielski i jego Git blob SHA sprzed migracji. [Historyczny indeks artefaktów](legacy/docs/RESEARCH_ARTIFACT_INDEX.md) zachowuje datowaną proweniencję i nie jest drugim aktualnym rejestrem. Sam CSV nie jest pozycją inwentarza. Istniejący [audyt Python](legacy/scripts/audit_research.py) kontroluje zgodność rejestru z nawigacją P01–P10, brakujące zasoby, historyczne aliasy oraz integralność 104 par ścieżka–blob i zachowanych wyników syntetycznych. Testy są częścią wspólnego zestawu ARC, bez drugiego rejestru.

## Fundamental question

How can experience or expectation of suffering produce (i) self-punitive norms, (ii) demands for unnecessarily painful treatment of innocent others, (iii) justified justice restoration toward wrongdoers, or (iv) compassion and burden relief? **Self-directed suffering deservingness (SSD) -> moralized hardship (MH) -> interpersonal suffering norms (ISN) -> avoidable suffering imposition (OSI)** is one *untested candidate path*, not a law.

Compare rival pathways: trauma/adversity -> empathy and help; perceived injustice -> justified restitution; moral conviction -> punitive or compassionate outcomes; intolerance of uncertainty -> threat expectation **without** deservingness; religious delegation of punishment -> less human punishment. For every choice outcome distinguish innocent target vs wrongdoer, punishment vs restitution/help, proportional obligation vs avoidable suffering, anger vs aggression and facts vs values.

## Dziesięć artykułów i wyłączność wkładu

Stan odczytany po scaleniu [PR #117](https://github.com/MatPomGit/arc-neuro/pull/117), [main d43f2e3](https://github.com/MatPomGit/arc-neuro/commit/d43f2e3aef192fab60da59d99630e2cfd22632e6). CI HEAD i merge, w tym testy manuskryptów i kompilacja, PASS. P01/P02/P03/P06/P07 mają `research_state: active` z uwagi na rzeczywiście opracowane artefakty; nie oznacza to rozpoczęcia rekrutacji. P07 ma etap `protocol` (projekt, nie zarejestrowany protokół); P01–P06 `draft`, P08–P10 `concept`. P03: ACTIVE z częściową ekstrakcją. Każdy ROADMAP rozlicza konkretne dowody i pozostałe kryteria. Zachowane PDF-y wymagają odrębnego sprawdzenia zgodności ze źródłami.

| ID | Rodzaj | Własny wkład | Stan dowodów |
| --- | --- | --- | --- |
| [P01](../../manuscripts/MSC-PAIN-P01/article.yaml) | Integracyjna teoria | Taksonomia porównawcza ról, trybów działania i konkurencyjnych wyjaśnień; warunkowy model norm cierpienia | Szerszy szkic teoretyczny; audyt źródeł i odbiór naukowy otwarte |
| [P02](../../manuscripts/MSC-PAIN-P02/article.yaml) | Symulacja modeli wyboru | Identyfikowalność czterech generatorów i modelu zerowego | 2304 wiersze ledgeru, 1728 dopasowań stresowych; zamrożenie i pełna reprodukcja otwarte |
| [P03](../../manuscripts/MSC-PAIN-P03/article.yaml) | Przegląd zakresowy PCC | Religijność, treść norm, delegowanie sankcji i role celu | Częściowa ekstrakcja; formalne logi wyszukiwania i selekcji puste |
| [P04](../../manuscripts/MSC-PAIN-P04/article.yaml) | Warunkowa metaanaliza danych zastanych | Sparowane efekty korekty na fakty i normy | Protokół i pusty schemat ekstrakcji; wykonalność nierozstrzygnięta |
| [P05](../../manuscripts/MSC-PAIN-P05/article.yaml) | Krytyczna synteza neuronaukowa | Macierz kontrast × konstrukt, granice dowodów o mechanizmach P01 | Krytyczny szkic; macierz dowodowa pusta, bez nowych EEG/fMRI |
| [P06](../../manuscripts/MSC-PAIN-P06/article.yaml) | Symulacja agentowa | Dynamika sieci i rozróżnianie polityk sankcji, pomocy i naprawy | Sześć polityk, 32 konteksty, sieć 12 agentów/40 rund; odporność otwarta |
| [P07](../../manuscripts/MSC-PAIN-P07/article.yaml) | Planowany eksperyment wyboru | Interakcja koszt × obserwowalność, uśredniona po korzyści; 24 próby 2×2×2 | PROSPECTIVE / REVISE; projekt prerejestracji i 9000 replikacji mocy; N niezatwierdzone |
| [P08](../../manuscripts/MSC-PAIN-P08/article.yaml) | Planowany eksperyment korekty | Interakcja warunek × czas × rodzaj oceny | IDEA_REVIEW; przed GO |
| [P09](../../manuscripts/MSC-PAIN-P09/article.yaml) | Planowany eksperyment winietowy z etapem symulacyjnym | Kontrast intencji przy kontrolowanej szkodzie; możliwość naprawy | IDEA_REVIEW; przed GO |
| [P10](../../manuscripts/MSC-PAIN-P10/article.yaml) | Planowana walidacja metodologiczna | Różnica alf Krippendorffa dla dwóch instrukcji; trafność na przypadkach kontrolnych | IDEA_REVIEW; przed GO |

P01–P06 zachowują wcześniejsze protokoły i dowody. P07–P10 są pełnoprawnymi pozycjami programu, nie dodatkami do wcześniejszych publikacji. P07–P09 planują udział ludzi, P10 pracę z niezależnymi koderami; wszystkie wymagają właściwych decyzji, zgód i zamrożenia projektu. Nie ma autoryzacji rozpoczęcia rekrutacji. Nie wykazano jeszcze niezależnej nowości wszystkich publikacji.

### Granice wkładów i przepływ wiedzy

- P01 jest właścicielem taksonomii porównawczej oraz warunkowej teorii SSD/MH/ISN/OSI. P02, P03, P05 i P06 rozwijają odrębne komponenty; nie powtarzają jej jako własnego nowego modelu.
- P02 bada cztery generatory wyboru i model zerowy na danych syntetycznych. P07 przejmuje badanie kosztu, obserwowalności i korzyści; nie identyfikuje automatycznie czterech generatorów P02. Dawna opcja badania online P02 jest materiałem wejściowym P07, nie drugim protokołem rekrutacji. Niezbadane kontrasty generatorów pozostają przyszłą możliwością, nie rozszerzeniem P07.
- P03 syntetyzuje religijność i delegowanie sankcji na podstawie literatury; P09 bada intencję, szkodę i naprawę bez globalnych tez o religijności. Jest to relacja kontekstu teoretycznego, nie transfer danych. Nie ma udokumentowanej bezpośredniej zależności metodologicznej P03–P07.
- P04 wykorzystuje wyłącznie wyniki opublikowanych badań. P08 przejmuje historyczną opcję eksperymentu online P04. Decyzja z 2026-12-13 ([karta P04](../../manuscripts/MSC-PAIN-P04/article.yaml)): wybrano syntezę jakościową, a agregacja ilościowa pozostaje DEFER do audytu porównywalnych efektów. P04 nie duplikuje P08. P08 musi uzasadnić porównywalność skal, nie tylko jednakowy zakres.
- P05 syntetyzuje dowody neuronaukowe; P10 przejmuje formalną walidację rubryki audytu. Macierz P05 może pomóc zdefiniować rubrykę, ale nie jest niezależnym zbiorem walidacyjnym P10.
- P06 bada dynamikę syntetycznych sieci; P09 wykorzystuje reguły jako punkt odniesienia do kontrastów winietowych. Planowane odrębne symulacje P09 mają ocenić wykonalność; nie są powtórną publikacją wyników P06 i nie wykorzystują ich jako danych ludzi.
- Wspólne konstrukty i źródła należy cytować z identyfikacją właściciela, a ewentualne ponowne wykorzystanie danych i kodu jawnie dokumentować. Roadmapy są kanonicznym rejestrem zadań. Aktualizacja statusu PARTIAL odzwierciedla istniejący artefakt, nie decyzję GO ani ukończone badanie.


## Kontekst, zadania i kryteria

- [Kontekst literaturowy, czasopisma, zadania i kryteria odbioru](PROGRAM_CONTEXT.md)
