# Historia zmian MSC-TRUST-P01

## 2026-11-29: punkt odniesienia dokumentacji

Założono rejestr zmian zgodny ze standardem ARC 1.0.0. Dotychczasowy stan źródeł: [migawka Git](https://github.com/MatPomGit/arc-neuro/tree/fe43fd9050995c0ca441392b437d5b5d4c82aef6/manuscripts/MSC-TRUST-P01). Wcześniejsza historia pozostaje dostępna w Git. Nie zmieniono wersji manuskryptu, hipotez, planu analizy, wyników ani statusu publikacji.

## 2026-12-13: T02, protokół 0.1.0 / manuskrypt 0.2.0

Zdefiniowano selektywność behawioralną, wspólną odpowiedź bazową przed randomizacją, trzy warunki, zrównoważony przydział, estymand na skali prawdopodobieństwa, GEE i obsługę braków. Wersję manuskryptu oznaczono 0.2.0 zgodnie z regułą ARC dla niezatwierdzonego szkicu (poprzedni numer 1.0.0 nie oznaczał zatwierdzenia). Zachowano hipotezy, HOLD i brak wyników empirycznych. Deterministyczne testy Python 3/3 PASS; lokalna kompilacja pdflatex dwukrotnie PASS, 3 strony, blob LaTeX 4dc06ff834fb212e4b8cc2d382d6553583b9f097. Walidator ARC i CI dokładnego HEAD pozostają do sprawdzenia.

## 2026-12-13: manuskrypt 0.2.1 / T03

D01–D07: wybrano warunkowy N=576, pilot 36, wzorzec efektu około 8 p.p., kwalifikację banku, CR1 i bramki interpretacji. H1/H2, estymand i historyczne symulacje bez zmian. HOLD dla akwizycji; bez zamrożenia.

## 2026-12-13: manuskrypt 0.2.2 / E4.0

R01–R02 (recenzja 6321244427): reguła wielokrotności 20, warunkowe N=580 i pilot 40, niepełne bloki, test generatora i wyjaśnienie wzorca efektu. Historyczne N=576 i wyniki symulacji bez zmian. HOLD.

## 2026-12-13: manuskrypt 0.2.3

Decyzja właściciela: N=580, pilot 20, łącznie 600. Pilot losuje 20 z 36 profili; pełne pokrycie sprawdza QA offline. Doprecyzowano ograniczenia pilotażu i test niepełnego bloku. Historyczne symulacje bez zmian. HOLD.

## 2026-12-15: manuskrypt 0.3.0

Rozbudowano podstawy teoretyczne, precedensy badań, procedurę, formalny estymand, wnioskowanie, analizę braków, opis historycznych symulacji, ograniczenia i interpretację możliwych wyników. Zachowano H1/H2, D01–D07 oraz N=580 + 20 jako plan warunkowy. Tabele planistyczna i symulacyjna zostały wyraźnie odróżnione od danych empirycznych. Nie powtarzano symulacji, nie zmieniono protokołu, zgód ani statusu publikacji.

Weryfikacja źródeł (2026-12-15): Lee i See (2004), s. 53–55, definicja i rozróżnienie postawy/zachowania; Parasuraman i Riley (1997), sekcja Misuse of Automation; Schemmer i in. (2023), pełnotekstowy preprint arXiv:2302.02187, sekcja 3.2, równania 1–3; Clements i in. (2023), pełny tekst PMC10683989, Study 4 i General discussion; Holbrook i in. (2024), pełny tekst wydawcy, Results i Discussion. Wang i Rau (2019): zweryfikowany abstrakt wydawcy oraz metadane; brak przeglądu pełnego tekstu, wniosek ograniczony do opisu projektu. Weryfikowano DOI wszystkich sześciu pozycji. Bibliografia w main.tex i references.bib zgodna. Decyzja redakcyjna REVISE: kwalifikacja T03 przed badaniem, bez nowych danych.

Kontrola lokalna: Tectonic (XeTeX), 12 stron A4, brak brakujących znaków i przepełnień; sprawdzono render wszystkich stron, zgodność sześciu DOI oraz limit ROADMAP. Zachowano wariant pdfLaTeX dla CI; jego lokalny format nie był dostępny. Wymagany wynik CI na dokładnym HEAD.
