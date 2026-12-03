# Odtwarzalność i aktualność

| Tryb | Definicja | Działanie |
| --- | --- | --- |
| `reproduce` | Migawka historycznego eksperymentu | inicjalizacja submodułów przy ich **przypiętych** SHA |
| `audit-live` | Bieżący stan programu badawczego | `git ls-remote` dla zarejestrowanych gałęzi źródłowych; bez zmian w checkoutach |

Przypisanie wersji: `program commit -> project snapshot SHA -> manuscript source -> app/lib version@SHA -> equipment_id/contract_version -> dataset manifest/checksum -> wynik/DOI`.

`STALE` oznacza tylko nowszy zdalny commit; to nie dowodzi błędu ani nieważności historycznego eksperymentu. `UNAVAILABLE` oznacza brak podstaw do pełnego aktualnego audytu. Aktualizacja przypiętych SHA wymaga osobnego, przetestowanego i zatwierdzonego PR; migawki trwającego eksperymentu pozostają niezmienione.

Dla programów otwartych publikuj wyłącznie przefiltrowany katalog i publiczne informacje. GitHub Pages nie służy do gromadzenia danych od uczestników.

## Lokalna kompilacja PDF

W systemie Linux uruchom dwuklikiem wykonywalny plik `build-pdfs.sh` w katalogu głównym repozytorium lub poleceniem `./build-pdfs.sh`. Menedżer plików musi zezwalać na uruchamianie skryptów; w środowisku z `x-terminal-emulator` skrypt spróbuje otworzyć terminal. W razie błędu uruchomienia emulatora lub kompilacji zwróci niezerowy kod i komunikat diagnostyczny (także powiadomienie, jeśli dostępne jest `notify-send`). Nie ponawia automatycznie kompilacji po błędzie emulatora. Wymagania: Python 3, pdflatex, latexmk, biber i pakiety TeX Live zgodne z workflow ARC. Skrypt nie instaluje zależności.

Kompilacja wieloprzebiegowa przez latexmk rozwiązuje odwołania i cytowania, a ich niezdefiniowane wartości blokują eksport. Kompilowane są wszystkie katalogowe pliki `manuscripts/MSC-*/main.tex`. Wyniki `MSC-...pdf` zapisują się obok źródeł dopiero po poprawnej kompilacji całego zbioru; każdy PDF jest zastępowany atomowo. Pliki pomocnicze powstają w katalogach tymczasowych, automatycznie usuwanych także przy zwykłym błędzie kompilacji. Zachowane zostają pliki źródłowe, grafiki, wcześniejsze wersjonowane PDF i pliki istniejące przed uruchomieniem. W razie błędu kompilacji wcześniejsze PDF-y pozostają bez zmian. Lokalny eksport nie publikuje dokumentów w Pages ani nie zmienia statusu naukowego.
