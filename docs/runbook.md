# Procedura utrzymania ARC Neuro

**Stan:** publiczne repozytorium katalogowe, puste zatwierdzone rejestry i nieuruchomione Pages. Dozwolone kontrole offline nie wymagają prywatnych projektów.

## Przed zmianą

Odczytaj Issues, PR, dokładny `main` i HEAD, aktualny WIP, `PROJECT_STATE.yaml`, `manuscripts/catalog.json` i indywidualne `article.yaml` oraz [stan ochrony gałęzi](https://github.com/MatPomGit/arc-neuro/issues/7). Sprawdź, czy planowany wpis jest publiczny i rzeczywiście zatwierdzony.

## Weryfikacja offline

```bash
python scripts/validate_repository.py --phase scaffold
python scripts/validate_documentation.py
python scripts/validate_pages.py
python scripts/validate_issues.py
python -m unittest discover -s tests -v
python scripts/build_public_catalog.py
git diff --exit-code -- site/projects.md
```
## Budowa PDF-ów

W Windows można uruchomić `build-pdfs.bat`; na Linux/POSIX `./build-pdfs.sh`. Oba launchery kompilują wszystkie manuskrypty w nowym katalogu roboczym pod `build/`. Po sprawdzeniu przez `pdfinfo` (Poppler) atomowo zastępują tylko poprawnie skompilowane `<MSC-ID>.pdf` obok odpowiedniego `main.tex`. Błąd kompilacji lub zapisu pozostawia poprzedni PDF danego manuskryptu; pozostałe PDF-y są aktualizowane. Niespójny katalog blokuje wszystkie podmiany; każdy błąd skutkuje niezerowym kodem zakończenia.

```bash
python scripts/compile_manuscripts.py
python scripts/compile_manuscripts.py --pdf-dir build/manuscript-pdfs
python scripts/compile_manuscripts.py --in-place
```

Pierwsza komenda wykonuje kontrolną kompilację bez trwałego eksportu. `--pdf-dir` tworzy `build/manuscript-pdfs/<MSC-ID>.pdf`; `--in-place` zapisuje `<MSC-ID>/<MSC-ID>.pdf` po kompilacji w izolowanym katalogu pod `build/`. Na Windows `latexmk` może zostać zastąpiony bezpośrednim przebiegiem `pdflatex -> biber -> pdflatex`, jeśli wystąpi znana awaria interpretera `latexmk`.

CI działa na przypiętym SHA PR oraz syntetycznej rewizji scalającej, bez sekretów. Wyniki kontroli źródeł nie potwierdzają skuteczności metod, rzeczywistej recenzji właściciela ani poprawności aktualnego ustawienia ruleset.

## Publikacja

Nie publikuj `docs/` lub całego repo. Tylko `site/` może wejść do źródła Pages po walidacji allowlisty, sprawdzeniu wygenerowanego HTML, odnośników, licencji i rzeczywistej zgody na dane oraz oddzielnym zatwierdzeniu wdrożenia. Nie twórz automatycznego deploy.

## Odbiór

Każdy PR do main wymaga sukcesu `contract (head)` oraz `contract (merge)` na aktualnych rewizjach. Brak wyniku, FAIL i SKIPPED blokują merge. Ruleset 27658007 pozostaje CI_NOT_ENFORCED (pusta lista wymaganych statusów, bypass always); [#7](https://github.com/MatPomGit/arc-neuro/issues/7) śledzi konfigurację administracyjną. Nie traktuj zielonego CI jako dowodu egzekwowania reguły.

Dla każdego PR zapisz komendy i wyniki `PASS/FAIL/NOT_RUN/UNAVAILABLE`, finalny SHA, recenzenta, zgodę lub blokadę i kolejny bezpieczny krok. Po merge ponownie odczytaj `main`; nie usuwaj cudzych gałęzi, worktree ani historycznych rejestrów.
