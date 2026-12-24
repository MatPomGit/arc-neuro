# T01 — Ocena podstaw metodologicznych

Data: 2026-12-24. Ocena dokumentacyjna na podstawie main.tex, study.md i references.bib; bez ponownego odczytu pełnych tekstów.

| Źródło | Wkład | Granica transferu |
| --- | --- | --- |
| Krafka i in. (2016), Eye Tracking for Everyone | Precedens estymacji spojrzenia z kamery mobilnej | Nie kwalifikuje obecnego estymatora Android |
| Kaduk i in. (2024), DOI 10.3758/s13428-023-02237-8 | Precedens porównania kamery z EyeLink 1000 | Inna aparatura i geometria; brak podstaw do przeniesienia progów |

P01: ciągłe współrzędne, błąd pikselowy i kątowy względem celu, dyspersja, dostępność oraz różnice sparowane między sesjami. P02: selekcja wiarygodnych predykcji. P03: klasyfikacja ROI. Cel ekranowy nie jest niezależnym pomiarem osi wzroku.

Decyzja warunkowa: GO dla przygotowania metodologicznego; DEFER dla pomiarów do kwalifikacji E00 i wymaganych zgód. Nie jest to odbiór T01 ani zmiana statusu naukowego. Aktualna gotowość aplikacji i referencji pozostaje niezweryfikowana w tym przebiegu. Nie zmieniono estymandów, liczebności ani progów. Nie wykonano pomiarów.

## Aktualizacja E00 — 2026-12-24

Zdalny HEAD app-mobile-eyetracking main: `f05a66e2120ea7274b6baeae8bfd722e3a17b984`, identyczny z rewizją audytu 22.12. README tej rewizji potwierdza CameraX, syntetyczne dopasowanie afiniczne i eksport agregatów czasu klatek oraz brak landmarków, estymatora spojrzenia, kalibracji uczestnika i eksportu próbek. E00 pozostaje NO-GO; nie powtarzano audytu kodu ani nie wykonano kwalifikacji fizycznej. Źródło: https://github.com/MatPomGit/app-mobile-eyetracking/blob/f05a66e2120ea7274b6baeae8bfd722e3a17b984/README.md .
