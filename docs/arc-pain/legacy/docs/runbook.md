# Runbook PAIN — historyczne artefakty P01–P06

## Przygotowanie
Sprawdź `git rev-parse HEAD`, `git status --short`, [AGENTS.md](../AGENTS.md), uprawnienia, protokół i dostępne zasoby. Używaj izolowanego środowiska; wersje zależności zgodnie z [CI ARC Neuro](../../../../.github/workflows/arc-contract-tests.yml). Nie uruchamiaj niezaufanych PR na stałym runnerze.

## Weryfikacja i odtwarzanie
```bash
 # Z katalogu głównego arc-neuro, w izolowanym venv:
python -m pip install -r docs/arc-pain/legacy/scripts/requirements-ci.txt
python docs/arc-pain/legacy/scripts/audit_research.py
python docs/arc-pain/legacy/scripts/check_manuscripts.py
python -m unittest discover -s docs/arc-pain/legacy/scripts -p 'test_*.py' -v
(cd docs/arc-pain/legacy/simulations && python -m unittest discover -s tests -v)
python docs/arc-pain/legacy/scripts/verify_synthetic_baselines.py
make -C manuscripts/MSC-PAIN-P01
```

W datowanych raportach M01–M06 katalogi `simulations/`, `docs/` i `research/` są względne wobec `docs/arc-pain/legacy/`. Dawne ścieżki `protocols/Mxx/` i `manuscripts/` rozwiązuje [audyt](../scripts/audit_research.py). Weryfikuj bazowe wyniki bez nadpisywania; odtwarzanie przez `run_benchmarks.py` wykonuj tylko w osobnym katalogu na przypiętej rewizji.

Aktualny program: [P01–P10](../../PROGRAM.md). Pełny zestaw kontroli zgodnie z nadrzędną polityką CI; polecenia powyżej nie zastępują bramek HEAD i merge. Kompilacja wymaga LaTeX, apa7, BibLaTeX i Biber. Audyt i syntetyczne prototypy nie dowodzą trafności empirycznej. Przed analizą lub rekrutacją zweryfikuj protokół i zgodę etyczną.

## Diagnostyka i zatrzymanie
Przy FAIL zapisz pierwszy błąd, dokładny SHA, polecenie i wersje narzędzi. Napraw przyczynę i powtórz właściwy test. Zatrzymuj tylko własne procesy, zachowaj wyniki częściowe. Brak danych lub środowiska oznacz NOT_RUN/UNAVAILABLE.

## Odtworzenie i odbiór
Zabezpiecz konfiguracje i wyniki w uprawnionym magazynie; odtwórz poprzedni zweryfikowany SHA w osobnym katalogu i ponownie uruchom kontrole. Nie wykonuj force-push ani automatycznego usuwania danych. W PR zapisz wyniki PASS/FAIL/NOT_RUN oraz blokady. Publikacja i zmiany produkcyjne wymagają odrębnej zgody.
