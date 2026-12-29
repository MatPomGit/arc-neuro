# Polityka GitHub Pages ARC Neuro

Jedynym źródłem witryny jest `site/` (`docs_dir: site` w `mkdocs.yml`), a katalogiem wynikowym `build/site/`. Dokumentacja operacyjna, manuskrypty, instrukcje dla agentów i inne zasoby repozytorium pozostają poza źródłem witryny.

`config/pages-policy.json` zawiera jawną listę dozwolonych plików oraz zatwierdzone zasoby motywu i grafiki. `scripts/validate_pages.py` kontroluje źródło, w tym instrukcje dla agentów, uwagi redakcyjne, polecenia do autora lub właściciela, odnośniki wewnętrzne, sekrety, symlinki i wybrane metadane obrazów. Witryna zawiera wyłącznie treści przeznaczone dla czytelników. Rozszerzenie listy wymaga recenzji.

`scripts/build_public_catalog.py` generuje `site/projects.md` z zatwierdzonych projektów. Zgody zapisuje się w `config/publication-approvals.json`; sama flaga `public_listing` nie stanowi zgody.

## Publikacja

Publikację wykonuje wyłącznie ręcznie uruchamiany `.github/workflows/pages-publish.yml` na `main` z `publication_authorized=true`, po osobnej zgodzie właściciela. Workflow waliduje źródło i wynik kompilacji, a następnie przekazuje wyłącznie `build/site/`. GitHub Pages musi być skonfigurowane jako GitHub Actions. Nie ma automatycznej publikacji po scaleniu.

Przed wdrożeniem sprawdza się treść, wynikowe HTML, prawa do grafik, metadane i ustawienia widoczności. PASS walidatora nie jest gwarancją poufności ani dowodem wdrożenia. Repozytorium jest publiczne niezależnie od konfiguracji Pages, w tym historia Git. Ujawnienie danych wrażliwych wymaga procedury incydentowej.

## Identyfikacja wizualna

Opcjonalne logo programu znajduje się w `site/assets/brand/logo.png` (lub WebP/JPEG), a logo projektu w `site/assets/projects/<project_id>.png` (lub WebP/JPEG). Każdy obraz wymaga wpisu w `public_files` i zatwierdzonego SHA-256 w `approved_image_sha256`. `python scripts/site_branding.py --apply` synchronizuje logo z konfiguracją MkDocs; CI kontroluje zgodność bez zapisu. Grafiki nie są automatycznie pobierane z innych repozytoriów.

## Manuskrypty PDF

Decyzja właściciela 2026-12-01: wszystkie lokalne publiczne manuskrypty z poprawnym PDF, w tym szkice, z rzeczywistym etapem z ówczesnego paper.json (obecnie article.yaml, publication.record). Eksport kandydatów: `python scripts/compile_manuscripts.py --pdf-dir build/manuscript-pdfs` (nowy katalog). Wyniki mają nazwy `<MSC-ID>.pdf`, nie `main.pdf`. Przed umieszczeniem w `site/pdf/MSC-*.pdf` sprawdzić aktualność, treść, metadane, prawa i brak materiałów wrażliwych lub uwag redakcyjnych. Rejestr public_files i approved_pdf_sha256 musi zawierać dokładne przejrzane pliki; `python scripts/build_public_catalog.py` generuje sekcję PDF. Test źródła i wynikowej witryny weryfikuje sumy. Eksport i kompilacja nie są publikacją ani dowodem empirycznym. Katalog pozostaje odrębny od potwierdzenia publikacji i wyników empirycznych.

## Układ katalogu artykułów

Każda pozycja w pięciu obszarach ma kompaktowy pogrubiony nagłówek czwartego poziomu z identyfikatorem i tytułem, pojedynczy opis o długości 200–300 znaków Unicode (ze spacjami), dłuższy niż tytuł, oraz poziomy separator. Separator poprzedza także nawigację powrotną. Test `test_article_catalog.py` sprawdza ten układ, długość opisów i zgodność identyfikatorów oraz tytułów z katalogiem. Standardowy Markdown zachowuje działanie wyszukiwania bez dodatkowych skryptów i arkuszy stylów.
