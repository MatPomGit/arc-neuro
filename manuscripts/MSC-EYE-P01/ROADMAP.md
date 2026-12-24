# ROADMAP — MSC-EYE-P01

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: PLANNED; bez zmiany statusu ani zgód. Przed realizacją uzgodnić aktualne Issues, protokół i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować błąd punktowy w pikselach i stopniach kąta oraz powtarzalność między sesjami; rozdzielić od klasyfikacji ROI P03. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Przygotować niezależną referencję, kalibrację i kontrolę geometrii telefonu, odległości, oświetlenia i ruchu głowy. | Jawny protokół, mierzalne kryteria, reprodukowalny kod Python i testy | T01 GO | BLOCKED |
| T03 | Po GO i zgodach przeprowadzić sparowane sesje testowe; raportować dokładność, precyzję, powtarzalność i brak obserwacji. | Raport dowodów, niepewności i ograniczeń; wymagane zgody | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: Pilotaż 20, cele precyzji 0,5 stopnia i 5 pp, scenariusz główny 60. Szczegóły main.tex i study.yaml. Bez nowej walidacji, zamrożenia i zgód.

22.12.2026: T01 częściowa dokumentacyjna ocena podstaw: Kaduk i in. (2024), DOI 10.3758/s13428-023-02237-8, precedens porównania kamery z niezależną referencją; odrębność P01 wobec P02/P03, rozdzielenie celu i osi wzroku. Przeniesiono parametry istniejącego E01 do main.tex, rozwinięto model, niepewność i plan symulacji. Zweryfikowany alias repozytorium źródłowego: app-mobile-eyetracking, ten sam ID i przypięty commit. T01 NOT_VERIFIED, brak odbioru E00 i fizycznej kwalifikacji; bez akwizycji.

22.12.2026: audyt aktualnego app-mobile-eyetracking main f05a66e2. CameraX, geometria/czas i agregaty diagnostyczne są zaimplementowane, lecz brak toru rzeczywistego estymatora z obrazu do kalibracji i eksportu próbek. E00 pozostaje NO-GO. Po odbiorze E00 i dopuszczeniu procedury: demonstracja na jednym telefonie, autor jako operator, dwa uruchomienia × dwa bloki × 12 celów (48 prób). Bez rekrutacji i bez uogólnienia populacyjnego. E01 zachowany wyłącznie dla późniejszego celu populacyjnego.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** walidacja pomiaru. Bramka wejściowa: T04; rzeczywisty tor gaze z referencją, osobne sesje; minimalna kwalifikacja systemu bez generalizacji populacyjnej. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

24.12.2026: [T01-evidence-review.md](T01-evidence-review.md) dokumentuje macierz dwóch istniejących źródeł, odrębność P01/P02/P03 oraz warunkową decyzję GO dla przygotowania metodologicznego i DEFER dla pomiarów. Potwierdzono niezmieniony HEAD aplikacji f05a66e2120ea7274b6baeae8bfd722e3a17b984; E00 NO-GO. Nie przeprowadzono ponownej weryfikacji pełnych tekstów ani fizycznej kwalifikacji. T01 pozostaje NOT_VERIFIED; zależności T02–T04 i status PLANNED bez zmian. PR #227.
