# MSC-PAIN-P10 — Otwarty audyt błędów wnioskowania odwrotnego w neurokognicji

**Właściciel naukowy i autor szkicu:** Mateusz Pomianek (`MatPomGit`). Współautorów należy wskazywać zgodnie z potwierdzonym wkładem; repozytorium kanoniczne jest odrębną informacją.

**Rodzaj pracy:** `IDEA`. **Etap badań:** `IDEA_REVIEW`.

[Manuskrypt LaTeX](main.tex) zawiera wykonany benchmark syntetyczny; prospektywna walidacja instrukcji pozostaje odrębnym etapem. Brak wyników empirycznych.

Temat i status odpowiadają jednoznacznemu identyfikatorowi MSC w rejestrze portfolio. Materiały źródłowe i dowody eksperymentalne zachowują właściciela we właściwym projekcie badawczym.

## Shared research resources

[Kanoniczny rejestr zasobów](../../docs/arc-pain/resource-register.csv) określa rolę, źródło i proweniencję każdego odnośnika. Powiązania dokumentują kontekst lub odtwarzalność, nie nowe wyniki empiryczne. Zob. [granice wkładów programu](../../docs/arc-pain/PROGRAM.md#granice-wkładów-i-przepływ-wiedzy).

- [Programme and contribution boundaries](../../docs/arc-pain/PROGRAM.md) (`PAIN-R001`).
- [Literature and evidence matrix](../../docs/arc-pain/legacy/docs/LITERATURE_REVIEW_2026-10-08_M04_M06_MATRIX.md) (`PAIN-R019`).
- [Construct and outcome glossary](../../docs/arc-pain/legacy/docs/terminology_glossary.md) (`PAIN-R063`).
- [P05 contrast-by-construct evidence-matrix template](../MSC-PAIN-P05/evidence_matrix.csv) (`PAIN-R123`).
- [P05 neuroscience synthesis scope](../MSC-PAIN-P05/study.md) (`PAIN-R124`).

Wykorzystanie kontekstu naukowego nie zastępuje odrębnego protokołu, danych ani walidacji planowanego badania.

## Aktualny stan (2026-12-05)

Szkic eksperymentu porównania instrukcji kodowania; brak gotowego korpusu, rubryki, klucza kontrolnego i ocen koderów. Szczegółowe dowody i pozostałe kryteria: [ROADMAP](ROADMAP.md) i [karta badania](study.md). [Program P01–P10](../../docs/arc-pain/PROGRAM.md). [Czasopisma](journal-targets.md). [PDF](MSC-PAIN-P10.pdf) zbudowano z aktualnego źródła wersji 1.1.0. Izolowana kompilacja źródeł i testy manuskryptów w [CI PR #117](https://github.com/MatPomGit/arc-neuro/actions/runs/47525515828) zakończyły się PASS; nie oznacza to ukończenia badania lub gotowości do zgłoszenia.

## Analiza syntetyczna 1.1.0

[Manuskrypt](main.tex) zawiera wykonany benchmark Bayesa i nominalnej alfy Krippendorffa. 100 konfiguracji, 30 deterministycznych macierzy, pięć testów PASS; niezależny klucz ludzkich ocen, rzeczywisty korpus i zgody nadal nieustalone.

```bash
python -m unittest discover -s manuscripts/MSC-PAIN-P10/tests/synthetic -v
python manuscripts/MSC-PAIN-P10/analysis/audit_benchmark.py > /tmp/paintest.json
cmp /tmp/paintest.json manuscripts/MSC-PAIN-P10/results/audit-benchmark.json
```

[Raport](results/audit-benchmark.json) nie dokumentuje częstości błędów w publikacjach ani skuteczności rubryki dla koderów.

Analiza przedziałowa: 100 dziedzin ilustracyjnych parametrów, 13 przypadków wsparcia progu, 49 sprzecznych i 38 nierozstrzygniętych; granice sprawdzone przez enumerację ośmiu narożników.

**Odbiór PDF 1.1.0:** 6 stron A4, Tectonic 0.17.0/Biber 2.17/APA, kontrola wizualna 6/6 stron, 6 kluczy bibliograficznych, bez przepełnień, niezdefiniowanych odwołań lub brakujących glifów; tylko ostrzeżenie o przestarzałej komendzie stylu APA. SHA-256 PDF: `21eecac1cc25b2e975f19d423741a14065de24bebfd3e0ee5cc5637aff912780`. Niezależne przeliczenie punktowych i przedziałowych kryteriów Bayesa oraz wszystkich 30 macierzy potwierdziło raport. Brak odbioru naukowego i zgłoszenia.
