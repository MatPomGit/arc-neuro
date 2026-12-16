# Odtwarzalność i aktualność

| Tryb | Definicja | Działanie |
| --- | --- | --- |
| `reproduce` | Migawka historycznego eksperymentu | inicjalizacja submodułów przy ich **przypiętych** SHA |
| `audit-live` | Bieżący stan programu badawczego | `git ls-remote` dla zarejestrowanych gałęzi źródłowych; bez zmian w checkoutach |

Przypisanie wersji: `program commit -> project snapshot SHA -> manuscript source -> app/lib version@SHA -> equipment_id/contract_version -> dataset manifest/checksum -> wynik/DOI`.

`STALE` oznacza tylko nowszy zdalny commit; to nie dowodzi błędu ani nieważności historycznego eksperymentu. `UNAVAILABLE` oznacza brak podstaw do pełnego aktualnego audytu. Aktualizacja przypiętych SHA wymaga osobnego, przetestowanego i zatwierdzonego PR; migawki trwającego eksperymentu pozostają niezmienione.

Dla programów otwartych publikuj wyłącznie przefiltrowany katalog i publiczne informacje. GitHub Pages nie służy do gromadzenia danych od uczestników.

## Lokalna kompilacja PDF

Na Windows lub Linux uruchom kanonicznie:

```powershell
python scripts\compile_manuscripts.py
```

Opcjonalny eksport kandydatów poza źródłami:

```powershell
python scripts\compile_manuscripts.py --pdf-dir build\manuscript-pdfs
```

Normalizacja `--in-place` zapisuje wynik `<MSC-ID>.pdf` obok każdego `main.tex`:

```powershell
python scripts\compile_manuscripts.py --in-place
```

Wymagania: Python 3, `pdflatex`, `latexmk` i dla manuskryptów z bibliografią `biber`. Pakiety TeX muszą zawierać używane klasy i biblioteki. Skrypt nie instaluje zależności.

Kompilowane są wszystkie katalogowe pliki `manuscripts/MSC-*/main.tex`. `latexmk` rozwiązuje odwołania i cytowania; przy awarii MiKTeX/Windows, komunikacie `Corrupted regexp opcode` lub kodzie 4294967295 skrypt przełącza się na bezpośrednią sekwencję `pdflatex -> biber -> pdflatex`. Niezdefiniowane odwołania i cytowania blokują eksport.

Domyślne uruchomienie pozostawia PDF-y w katalogu tymczasowym i nie tworzy docelowych plików. Przy `--pdf-dir` eksportem jest nowy bezpośredni katalog pod `build/` z plikami `<MSC-ID>.pdf`. Przy `--in-place` wszystkie PDF-y są zastępowane atomowo dopiero po sukcesie całego zbioru; poprzednie PDF-y pozostają bez zmian po częściowym błędzie. Pliki pomocnicze powstają w katalogach tymczasowych i są usuwane. Lokalny eksport nie publikuje dokumentów w Pages ani nie zmienia ich statusu naukowego.

Na systemach z powłoką POSIX istnieje też launcher `./build-pdfs.sh`; wywołuje on identyczny tryb `--in-place`.
