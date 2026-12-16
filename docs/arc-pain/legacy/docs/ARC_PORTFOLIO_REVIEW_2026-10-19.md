# Przegląd repozytoriów ARC, 19.10.2026

Zakres: dziewięć repozytoriów konta MatPomGit o nazwach zaczynających się od
`arc`. Odczytano bieżące README, PROJECT_STATE.yaml, otwarte issues i PR.
To przegląd gotowości i kolejki prac; nie wykonano audytu całego kodu każdego
projektu ani niezależnego potwierdzenia statusów redakcyjnych.

Liczby poniżej dotyczą odczytu przed rozpoczęciem tej sesji. Otwarte issues
obejmują epiki i zadania warunkowe, więc nie są miarą ilości niezależnej pracy.

| Repozytorium | Issues / PR | Stan zapisany w repozytorium | Najbliższe potrzebne prace |
| --- | ---: | --- | --- |
| [arc-pain](https://github.com/MatPomGit/arc-pain) | 9 / 1 | M01: pełny szkic teoretyczny; M02/M06: symulacje; M03–M05: przeglądy/wykonalność | PR #15 i odtwarzalność #22; odporność M02 #17; rzeczywiste wyszukiwanie i selekcja M03 #16; wykonalność M04 #18; niezależny przegląd M01 #6 |
| [arc-mobile-eyetracking](https://github.com/MatPomGit/arc-mobile-eyetracking) | 11 / 1 | Szkielet UI Android; kamera, estymator, kalibracja i eksport niezaimplementowane | Ocenić stary planistyczny PR #2 względem istniejących issues; implementacja #4–#8; potem zamrożenie E01 #9 |
| [arc-context-ndd](https://github.com/MatPomGit/arc-context-ndd) | 5 / 1 | A01 opisany jako zgłoszony; A02 bez wyników empirycznych | PR #28 i zakres runnera #33; sprawdzić zamrożony pipeline #30; rozstrzygnąć prospektywne wymagania etyczne #29; śledzić status A01 #31 |
| [arc-attachment-dynamics](https://github.com/MatPomGit/arc-attachment-dynamics) | 6 / 1 | Program M01–M04; gotowość przed zbieraniem danych; protokoły i estymandy wymagają odrębnych bramek | Sprawdzić źródła i wnioski PR #55 / #51; identyfikowalność M02 #50; audyt źródeł/nowości M01 #49; dalsze M03/M04 warunkowe |
| [arc-hri-safety](https://github.com/MatPomGit/arc-hri-safety) | 96 / 0 | Wspólny kod i program M01–M08; brak potwierdzonego fizycznego E00 i danych potwierdzających | Zadania replay i analizy do seminarium 25.11; kwalifikacja G1 i niezależne bramki bezpieczeństwa; runner #126; nie traktować symulacji jako walidacji sprzętowej |
| [arc-sapiens-research](https://github.com/MatPomGit/arc-sapiens-research) | 36 / 0 | Plan sześciu eksperymentów HRI; EXP-001 niezamrożony, brak danych pilotażowych | Minimalny zakres dowodów #14; pipeline syntetyczny #10; scenariusz/instrument #9; precyzja i moc #19; kwalifikacja techniczna i gotowość #16–#21 |
| [arc-adhd-game](https://github.com/MatPomGit/arc-adhd-game) | 21 / 0 | Kotlin Core z lokalnym dziennikiem technicznym; participant_ready=false | Zamrożenie pomiaru #54; kompletność Core #55; rzeczywiste urządzenia #56; ochrona/eksport #57; podpisany prerelease #58; governance #53 |
| [arc-s4d-tam](https://github.com/MatPomGit/arc-s4d-tam) | 6 / 0 | Referencyjny benchmark; model uczony i dowody z rzeczywistych zbiorów nieukończone | Zamrożony kohort danych #50 → odtworzone baseline #51 → modele/ablacje #52 → ocena offline #53 → warunkowe SIL/HIL #54 |
| [arc-ai-cognitive-resilience](https://github.com/MatPomGit/arc-ai-cognitive-resilience) | 18 / 2 | Bodźce, scoring i pipeline dostępne; niezależna walidacja i pilotaż oczekują | PR #5 / #24: bank pozycji i mapowanie; stary planistyczny PR #6 sprawdzić względem aktywnych issues; testy syntetyczne #9; governance #8; potem walidacja #10 |

## Wybrany projekt i wykonane działania

Wybrano ARC-PAIN: istniejący PR miał niewielki zakres, a kolejne zadanie P0
można wykonać na standardowym CPU bez danych osobowych i nowych kosztów.
PR #15 sprawdzono, powtórzono 7 testów i pełną analizę multiseed, porównano
SHA-256 obu wyników oraz tożsamość Git blob SHA kodu/testów między wskazanym
źródłem a aktualnym main. PR scalono jako
`cbcdcc79b09b5200a249d966876311bf109ef68f`, a #22 zamknięto po weryfikacji.

Dla #17 dodano oddzielny, eksploracyjny audyt równoważności skali,
skorelowanego błędu zmiennych i predykcji na odłożonych kontekstach.
[Raport M02](M02_COVARIATE_STRESS_2026-10-19.md) opisuje 1728 dopasowań,
wyniki negatywne i ograniczenia. Nie zmieniano manuskryptów i protokołów.
Pozostałe repozytoria w tej sesji wyłącznie odczytano.

Źródła stanów: README.md i PROJECT_STATE.yaml w main każdego podlinkowanego
repozytorium oraz wymienione issues/PR. Informacje o zgłoszeniach wymagają
osobnej weryfikacji w systemie redakcyjnym; tutaj raportowany jest zapis repo.
