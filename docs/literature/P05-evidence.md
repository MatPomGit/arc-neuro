# P05-M0: wstępny audyt literatury
Data: 2026-12-03. Status: PARTIAL. Przegląd ukierunkowany, niesystematyczny; nie dowodzi pierwszeństwa.

## Źródła i ograniczenia
- [Higher cognitive load interferes with head-hand coordination (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10582046/): obciążenie wpływa na koordynację czasową głowy i ręki; nie dowodzi wartości predykcyjnej samej dłoni.
- [Additional cognitive load decreases performance but not adaptation to a visuomotor transformation (2022)](https://pubmed.ncbi.nlm.nih.gov/35427929/): rozdzielić wykonanie ruchu od adaptacji.
- [The role of cognitive load on interlimb differences in motor coordination in older adults (2024)](https://pubmed.ncbi.nlm.nih.gov/39625449/): dominacja ręki i wymagania zadania są istotne dla interpretacji.
- [Is Hand Selection Modulated by Cognitive-perceptual Load? (2017)](https://pubmed.ncbi.nlm.nih.gov/29129794/): wybór ręki i przygotowanie ruchu mogą zależeć od wymagań poznawczych.
- [Weichert i wsp. (2013)](https://pubmed.ncbi.nlm.nih.gov/23673678/) oraz [Guna i wsp. (2014)](https://pubmed.ncbi.nlm.nih.gov/24566635/): charakterystyka dokładności starszych wersji Leap Motion; nie przenosić liczbowych parametrów na niezweryfikowany sprzęt.
- [Analysis of Precision and Stability of Hand Tracking with Leap Motion Sensor (2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7436110/): pozycja i stabilność śledzenia wymagają lokalnej kontroli.

## Hipoteza i kontrola zakłóceń
Nowość warunkowa: przyrost predykcji eksperymentalnie przypisanej klasy wymagań poznawczych ponad model ruchowy, oceniany na odłożonych sesjach i zadaniach. Nie jest to pomiar latentnego obciążenia ani diagnoza. Proponowany estymand: różnica strat predykcyjnych modelu ruchowego i rozszerzonego na tych samych odłożonych obserwacjach (np. log-loss). Rozszerzenie: jerk, entropia pozy i dynamika czasowa; bez zamrożenia definicji na tym etapie.

Kontrole: liczba i geometria gestów, długość trajektorii, prędkość, czas ruchu, dominacja ręki, znajomość zadania, kolejność i zmęczenie, położenie względem sensora, okluzja i utrata klatek. Uzgodnić kryteria jakości przed analizą; raportować brakujące obserwacje według warunku. Dopasowanie i normalizacja wyłącznie na danych treningowych. Kontrola intensywności po manipulacji ma interpretację predykcyjną, nie przyczynową. Negatywna kontrola: zmiana wymagań ruchowych bez zmiany instrukcji poznawczej. N=1–3 nie uzasadnia populacyjnego wnioskowania.

## Audyt dostępu Leap
[LeapC](https://docs.ultraleap.com/api-reference/tracking-api/leapc-guide.html) udostępnia dane śledzenia; [migracja Gemini](https://docs.ultraleap.com/hand-tracking/gemini-migration.html) opisuje zgodność API; [Python bindings](https://github.com/ultraleap/leapc-python-bindings) mają licencję Apache 2.0, która nie zastępuje warunków SDK i EULA. Dokładna generacja urządzenia, firmware, system, wersja SDK, warunki licencji, dostęp fizyczny i lokalna jakość: NOT_VERIFIED. Nie wykonywano instalacji ani rejestracji. Przed akwizycją udokumentować identyfikację urządzenia, wersje, uprawnienia, jednostki, znaczniki czasu, stabilność, utratę klatek i okluzje. G0–G4: NOT_VERIFIED; GO dla dalszego przeglądu dokumentacji, brak GO dla pomiarów. audit-live: UNAVAILABLE (nie wykonano).

## Wyszukiwanie
2026-12-03: wyszukiwanie internetowe fraz hand movement kinematics cognitive load dual task reaching jerk; Leap Motion hand tracking accuracy limitations occlusion; Ultraleap Gemini LeapC SDK license. Dobór celowy, bez pełnego screeningu baz bibliograficznych. Brak danych empirycznych i testów aparaturowych.
