# MSC-CR-P04 — Ramowanie porad LLM i brakujący kontekst a rozpoznanie nieuprawnionych założeń

**Właściciel naukowy i autor szkicu:** Mateusz Pomianek (`MatPomGit`). Współautorów należy wskazywać zgodnie z potwierdzonym wkładem; repozytorium kanoniczne jest odrębną informacją.

**Rodzaj pracy:** `MANUSCRIPT`. **Etap badań:** `PROSPECTIVE`.

[Manuskrypt LaTeX](main.tex) zawiera odrębny tytuł, pytanie badawcze i projekt analizy. Jest to szkic badawczy; brak w nim niezweryfikowanych wyników empirycznych.

Temat i status odpowiadają jednoznacznemu identyfikatorowi MSC w rejestrze portfolio. Materiały źródłowe i dowody eksperymentalne zachowują właściciela we właściwym projekcie badawczym.

## Strategia publikacyjna

[Szczegółowa analiza czasopism](journal-targets.md), stan na 2026-11-22. **Cel główny:** Computers in Human Behavior (140 pkt), **alternatywa:** International Journal of Human-Computer Studies (140 pkt), **rezerwa:** Current Psychology (70 pkt). Przed wysłaniem wymagane: pilotaż, walidacja manipulacji, prerejestracja, wyniki empiryczne i ponowna weryfikacja punktacji.

## Analiza syntetyczna 0.3.0

[Manuskrypt](main.tex), [kod](analysis/criterion_benchmark.py), [raport](results/criterion-benchmark.json): 252 konfiguracje SDT oraz 32×1500 sztucznych doświadczeń beta-dwumianowych; 4 nowe testy i 13 istniejących testów banku PASS. Brak danych uczestników i walidacji semantycznej; PROSPECTIVE.

```bash
python -m unittest discover -s manuscripts/MSC-CR-P04/tests/synthetic -v
python manuscripts/MSC-CR-P04/analysis/criterion_benchmark.py > /tmp/cr-p04.json
cmp /tmp/cr-p04.json manuscripts/MSC-CR-P04/results/criterion-benchmark.json
```

**PDF 0.3.0:** 6 stron A4, Tectonic 0.17.0/Biber 2.17/APA, kontrola wizualna 6/6 stron, 5 kluczy bibliograficznych, brak przepełnień, niezdefiniowanych odwołań lub brakujących glifów; tylko ostrzeżenie o przestarzałej komendzie stylu APA. SHA-256: `2d254c0843b0e46bf3cb130355b6857edf06aaef859b3908b1b063e3eecc4148`. Niezależne przeliczenie SDT w JS zgadzało się w 252/252 konfiguracjach (maksymalna różnica prawdopodobieństwa < 7e-8), wartości tabel i mianowniki symulacji sprawdzono względem raportu. Brak niezależnej recenzji naukowej i zgłoszenia.

Archiwalne repozytorium źródłowe (pakiety CSV/YAML, kwestionariusze, artefakty, kod i wyniki): `MatPomGit/msc-ai-cognitive-resilience` (`2c265a63`, `manuscripts/P04`).
