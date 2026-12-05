# Runbook msc-pain

## Przygotowanie
Sprawdź `git rev-parse HEAD`, `git status --short`, [AGENTS.md](../AGENTS.md), uprawnienia, protokół i dostępne zasoby. Używaj izolowanego środowiska; wersje zależności zgodnie z [CI](../.github/workflows/research-quality.yml). Nie uruchamiaj niezaufanych PR na stałym runnerze.

## Weryfikacja i odtwarzanie
```bash
python -m pip install 'PyYAML>=6,<7'
make check
make -C manuscripts/01_core_model
```

Kompilacja wymaga LaTeX, apa7, BibLaTeX i Biber. Audyt i syntetyczne prototypy nie dowodzą trafności empirycznej. Przed analizą lub rekrutacją zweryfikuj protokół i zgodę etyczną.

## Diagnostyka i zatrzymanie
Przy FAIL zapisz pierwszy błąd, dokładny SHA, polecenie i wersje narzędzi. Napraw przyczynę i powtórz właściwy test. Zatrzymuj tylko własne procesy, zachowaj wyniki częściowe. Brak danych lub środowiska oznacz NOT_RUN/UNAVAILABLE.

## Odtworzenie i odbiór
Zabezpiecz konfiguracje i wyniki w uprawnionym magazynie; odtwórz poprzedni zweryfikowany SHA w osobnym katalogu i ponownie uruchom kontrole. Nie wykonuj force-push ani automatycznego usuwania danych. W PR zapisz wyniki PASS/FAIL/NOT_RUN oraz blokady. Publikacja i zmiany produkcyjne wymagają odrębnej zgody.
