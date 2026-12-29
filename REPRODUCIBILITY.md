# Odtwarzalność i aktualność

| Tryb | Definicja | Działanie |
| --- | --- | --- |
| `reproduce` | Migawka historycznego eksperymentu | inicjalizacja submodułów przy ich **przypiętych** SHA |
| `audit-live` | Bieżący stan programu badawczego | `git ls-remote` dla zarejestrowanych gałęzi źródłowych; bez zmian w checkoutach |

Przypisanie wersji: `program commit -> project snapshot SHA -> manuscript source -> app/lib version@SHA -> equipment_id/contract_version -> dataset manifest/checksum -> wynik/DOI`.

`STALE` oznacza tylko nowszy zdalny commit; to nie dowodzi błędu ani nieważności historycznego eksperymentu. `UNAVAILABLE` oznacza brak podstaw do pełnego aktualnego audytu. Aktualizacja przypiętych SHA wymaga osobnego, przetestowanego i zatwierdzonego PR; migawki trwającego eksperymentu pozostają niezmienione.

Dla programów otwartych publikuj wyłącznie przefiltrowany katalog i publiczne informacje. GitHub Pages nie służy do gromadzenia danych od uczestników.

## Lokalna kompilacja PDF

Na Windows uruchom `build-pdfs.bat` dwuklikiem lub w terminalu:

```powershell
.\build-pdfs.bat
```

Launcher kompiluje wszystkie manuskrypty w osobnym katalogu roboczym pod `build/`. Po poprawnej kompilacji całego zbioru zapisuje każdy PDF obok jego źródła jako `<MSC-ID>.pdf`, zastępując poprzedni plik atomowo. Nie zmienia wersjonowanych PDF-ów z dodatkowym sufiksem. Równoważne polecenie bez launchera:

```powershell
python scripts\compile_manuscripts.py --in-place
```

Opcjonalny eksport samych kandydatów poza źródłami:

```powershell
python scripts\compile_manuscripts.py --pdf-dir build\manuscript-pdfs
```

Wymagania: Python 3.10 lub nowszy, `pdflatex`, `latexmk` i dla manuskryptów z bibliografią `biber`. Pakiety TeX muszą zawierać używane klasy i biblioteki. Skrypt nie instaluje zależności.

Kompilowane są wszystkie katalogowe pliki `manuscripts/MSC-*/main.tex`. `latexmk` rozwiązuje odwołania i cytowania; przy awarii MiKTeX/Windows, komunikacie `Corrupted regexp opcode` lub kodzie 4294967295 skrypt przełącza się na bezpośrednią sekwencję `pdflatex -> biber -> pdflatex`. Niezdefiniowane odwołania i cytowania blokują eksport.

Domyślne uruchomienie pozostawia PDF-y w katalogu tymczasowym i nie tworzy docelowych plików. Przy `--pdf-dir` eksportem jest nowy bezpośredni katalog pod `build/` z plikami `<MSC-ID>.pdf`. Przy `--in-place` kompilacja korzysta z nowego izolowanego katalogu `build/arc-neuro-pdf-*`. Po pomyślnej kompilacji całego zbioru każdy plik docelowy jest zastępowany atomowo. Błąd kompilacji pozostawia poprzednie PDF-y bez zmian; błąd zapisu może pozostawić część plików zastąpionych. Katalog roboczy i pliki pomocnicze są usuwane. Lokalny eksport nie publikuje dokumentów w Pages ani nie zmienia ich statusu naukowego.

Na systemach z powłoką POSIX użyj launchera `./build-pdfs.sh`; on również wywołuje tryb `--in-place`.
