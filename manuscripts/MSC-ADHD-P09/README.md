# MSC-ADHD-P09 — Selektywna utrata danych a zgodność pomiaru czasu powrotu do celu: analiza syntetyczna

**Właściciel naukowy i autor szkicu:** Mateusz Pomianek (`MatPomGit`). Współautorów należy wskazywać zgodnie z potwierdzonym wkładem; repozytorium kanoniczne jest odrębną informacją.

**Rodzaj pracy:** `IDEA`. **Etap badań:** `DEFER`; wykonano odrębną analizę metodologiczną na danych syntetycznych. Nie wykonano pomiaru sprzętowego ani badania klinicznego.

[Manuskrypt](main.tex) · [PDF](MSC-ADHD-P09.pdf) · [projekt](study.md) · [roadmap](ROADMAP.md) · [cele publikacyjne](journal-targets.md).

**Wersja 0.3.0:** cztery deterministyczne kontrprzykłady, 476 konfiguracji maskowania (148 z dostępnością ≥90%), granice identyfikacji i osobne kryterium odbioru całego bloku. Utrata jednego z 25 epizodów mogła ukryć kontrast 1000 ms. 476/476 prawd w obliczonych granicach. 15 testów syntetycznych zaliczonych (11 replay i 4 nowe). Konfiguracje nie są częstościami populacyjnymi.

Odtworzenie (Python 3.12, standard library), z katalogu repozytorium:

```bash
python -m unittest discover -s manuscripts/MSC-ADHD-P09/tests/synthetic -v
python manuscripts/MSC-ADHD-P09/analysis/selection_bounds.py > /tmp/selection-bounds.json
cmp /tmp/selection-bounds.json manuscripts/MSC-ADHD-P09/results/selection-bounds.json
```

[Skrypt](analysis/selection_bounds.py) · [JSON](results/selection-bounds.json). Historyczny replay i empiryczny plan T02 pozostają odrębne; nie dokonano zamrożenia protokołu, zmiany zgód ani awansu statusu naukowego.

**Odbiór PDF:** 5 stron A4, Tectonic 0.17.0, BibLaTeX 3.17/Biber 2.17, styl APA; wszystkie 6 cytowań i odwołania rozwiązane. Weryfikacja wizualna 5/5 stron, polskie znaki poprawne, brak przepełnień i brakujących glifów; jedynie ostrzeżenie o przestarzałej komendzie stylu APA. SHA-256 PDF: `68c6c3beee569133786d89ab49e1cb90680e74e9c99aeafdf1e3e146f5d15e10`. Kompilacja: `tectonic --keep-logs --keep-intermediates main.tex` z Biber 2.17 na PATH lub standardowy LaTeX/Biber. LaTeX jest źródłem kanonicznym. Nie deklarowano gotowości do zgłoszenia.
