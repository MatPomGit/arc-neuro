# MSC-EEG-P01 — Source-relative semantic verification of EEG workflows: a reproducible benchmark of Neurolyze

**Właściciel naukowy i autor szkicu:** Mateusz Pomianek (`MatPomGit`). Współautorów należy wskazywać zgodnie z potwierdzonym wkładem; repozytorium kanoniczne jest odrębną informacją.

**Rodzaj pracy:** `IDEA`. **Etap badań:** `PROPOSED`.

[Manuskrypt LaTeX](main.tex) zawiera odrębny tytuł, pytanie badawcze i projekt analizy. Jest to szkic badawczy; brak w nim niezweryfikowanych wyników empirycznych.

Temat i status odpowiadają jednoznacznemu identyfikatorowi MSC w rejestrze portfolio. Materiały źródłowe i dowody eksperymentalne zachowują właściciela we właściwym projekcie badawczym.

## Pakiet metod 1.0.0

[Manuskrypt](main.tex), [bibliografia](references.bib) i [wyniki benchmarku](spectral-benchmark.csv) opisują syntetyczną weryfikację implementacji Welcha w [źródle Neurolyze](https://github.com/MatPomGit/app-eeg-neurolyze/tree/fb9191f2710f642f91b2de60adfaba527a239496). Użyto Pythona 3.12, NumPy 2.3.5 i SciPy 1.17.0. Dane syntetyczne generuje [skrypt](spectral_benchmark.py) z ziarnem 27112026.

Z przypiętego checkoutu Neurolyze udostępnij katalog `src` przez `PYTHONPATH` i uruchom `python -B spectral_benchmark.py` w katalogu manuskryptu. W checkoutcie Neurolyze uruchom `PYTHONPATH=src python -B -m unittest discover -s tests -p 'test_spectral.py' -v` oraz analogiczny przebieg dla `test_eyes_open_closed.py`. Budowanie PDF uruchamia `latexmk -norc -pdf main.tex`. Wynik benchmarku dotyczy numerycznej zgodności na wejściach syntetycznych.

## Odtwarzanie benchmarku i testy brzegowe

W powłoce Bash, z katalogu manuskryptu, przy dostępie do repozytorium Neurolyze:

```bash
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-benchmark.txt
python -m pip check
git clone https://github.com/MatPomGit/app-eeg-neurolyze.git /tmp/neurolyze-eeg-p01
git -C /tmp/neurolyze-eeg-p01 checkout --detach fb9191f2710f642f91b2de60adfaba527a239496
test "$(git -C /tmp/neurolyze-eeg-p01 rev-parse HEAD)" = fb9191f2710f642f91b2de60adfaba527a239496
export PYTHONPATH=/tmp/neurolyze-eeg-p01/src
python -B spectral_benchmark.py > /tmp/eeg-p01-replay.csv
cmp spectral-benchmark.csv /tmp/eeg-p01-replay.csv
python -B -m unittest discover -s . -p 'test_spectral_edges.py' -v
```

Porównanie bajtowe dotyczy przypiętego środowiska; różnice między platformami należy oceniać również względem tolerancji numerycznej. Testy brzegowe nie stanowią walidacji klinicznej ani walidacji EEG-BIDS.

## Odtworzenie 22.12.2026 (1.2.0)

Przypięty kod fb9191f2710f642f91b2de60adfaba527a239496, Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0. Historyczne 18 przypadków: `cmp` PASS (identyczny bajtowo CSV). `test_spectral_edges.py`: 4/4 PASS, w tym 36 niezależnych przypadków bezpośredniej DFT + Parseval; maks. błąd PSD 3.375077995e−14 µV²/Hz, mocy pełnopasmowej 8.881784197e−15 µV². Źródłowe `test_spectral.py` 9/9 i `test_eyes_open_closed.py` 3/3 PASS. Wszystkie wejścia syntetyczne. Nie walidowano sprzętu.

## Odtworzony syntetyczny eksport EEG-BIDS

W tym samym środowisku zainstaluj `mne==1.13.2 mne-bids==0.21.0 pybv==0.8.1 bids-validator-deno==3.1.1` w izolowanym venv; przy tym samym `PYTHONPATH` uruchom `python -B -m unittest -v test_bids_workflow`. Wynik 22.12.2026: 4 kanały, 1152 próbek/kanał, 128 Hz, 4 zdarzenia; maks. błąd odczytanych próbek 7.566563482e−7 µV, źródło niezmienione; validator 3.1.1 schema 2.0.1, 0 błędów, 50 ostrzeżeń (metadane zalecane, nie fabrykować danych). Pełny czas okresów czytać z events.tsv, nie punktowych znaczników BrainVision. Źródłowe test_bids.py 4/4 PASS. Test działa na plikach tymczasowych wyłącznie syntetycznych.

## Porównanie EDF i kontrola semantyczna (1.3.0)

Z zachowaniem środowiska MNE/BIDS powyżej pobierz dwa pliki z [PhysioNet EEGMMIDB 1.0.0](https://physionet.org/content/eegmmidb/1.0.0/S001/) (ODC-By 1.0; DOI 10.13026/C28G6P), do katalogu poza repozytorium. Uruchom:

```bash
python -B real_eeg_benchmark.py /tmp/eeg-data
python -B test_bids_semantics.py
```

[Wyniki porównania](real-eeg-benchmark.json): 2 × 64 kanały, 257 binów na kanał, wszystkie zgodne przy tych samych ustawieniach; maks. różnica PSD 2.7284841053187847e−12 µV²/Hz, alfa 1.8189894035458565e−12 µV². [Kontrola semantyczna](bids-semantics.json): ten sam syntetyczny eksport, siedem osobnych mutacji oraz trzy kontrole negatywne. Kontrola wykryła 7/7 usterek i zaakceptowała 3/3 kontroli; sześć usterek bez błędów walidatora. Kontrola nie jest funkcją wydania Neurolyze. Dane źródłowe poza Git, bez rekrutacji.

Zakres pomocy generatywnej w bieżącym opracowaniu: przygotowanie i redakcja tekstu, projekt porównania oraz kod procedur porównawczych, ich wykonanie i interpretacja w granicach udokumentowanych wyników. Autor przed ewentualnym zgłoszeniem samodzielnie sprawdza tekst, kod, wnioski i deklaracje wymagane przez redakcję.

## English manuscript 1.5.0

[main.tex](main.tex) is the authoritative English source for the intended Journal of Neuroscience Methods submission, with [highlights](highlights.txt) (four bullets, each below 85 characters). The source is not an accepted or submitted article. The method is source-relative verification; the numerical comparisons demonstrate concordance, not novel spectral estimation. No participant recruitment or device qualification is claimed.

[Rendered manuscript PDF](MSC-EEG-P01.pdf): Tectonic 0.17.0 and BibTeX (see render receipt below). Rebuild from source with `tectonic main.tex` or standard LaTeX/BibTeX. Technical render accepted; final scholarly review and submission decision separate.

Reprodukcja 1.5.0: Python 3.12.16; [requirements-benchmark.txt](requirements-benchmark.txt) zawiera dokładne wersje wszystkich zainstalowanych zależności tego przebiegu (Linux x86_64). Pin źródła i SHA-256 EDF są egzekwowane. Odtworzenie obu JSON oddzielnie i porównanie bajtowe PASS; statystyki odchyleń osobno PSD i alfa, brak przekroczeń tolerancji. ENBW 0.752351 Hz. Nie jest to walidacja fizyczna ani estymacja czułości.

Render 1.5.0: 8 A4 pages; all 8 visually reviewed, no overfull boxes or unresolved citations/references. PDF SHA-256: `0460cd0c0a4e904e96b62a05573fbf243691c7f6d9bc45ee0fb277838db763f1`. The existing canonical PDF is retained to support the repository's manuscript catalog and convenient author review; no duplicate or release/Pages publication. The LaTeX remains authoritative.

## Bezpieczeństwo środowiska benchmarku

[Dependabot #1](https://github.com/MatPomGit/arc-neuro/security/dependabot/1): Pillow 13.0.0, podatność ImageMath dotycząca dzielenia całkowitego i modulo, wpływ na dostępność (CVSS 5.7 według alertu). Na 24.12.2026 w dostarczonym alercie nie wskazano wersji naprawionej. Historyczny lock pozostaje niezmieniony dla reprodukowalności.

Przegląd statyczny czterech skryptów benchmarku oraz modułu wizualizacji Neurolyze w rewizji `fb9191f2710f642f91b2de60adfaba527a239496` nie wykazał bezpośredniego użycia ImageMath ani wejść TIFF. Nie jest to dowód nieosiągalności przez zależności pośrednie; testów dynamicznych bezpieczeństwa nie wykonano.

Do czasu poprawki uruchamiać benchmark w izolowanym środowisku bez uprawnień administracyjnych, wyłącznie na opisanych wejściach EEG i danych syntetycznych. Nie przetwarzać niezaufanych obrazów w tym środowisku. Po wydaniu poprawki zweryfikować zgodność zależności i odtworzyć benchmark w nowym środowisku, zachowując historyczny lock jako dowód reprodukcji. Alert pozostaje otwarty; ocena ekspozycji nie oznacza usunięcia podatności ani formalnej akceptacji ryzyka.
