# MSC-EEG-P02 — Kandydat: walidacja techniczna urządzeń EEG w EEG Neurolyze

**Właściciel naukowy i autor szkicu:** Mateusz Pomianek (`MatPomGit`). Współautorów należy wskazywać zgodnie z potwierdzonym wkładem; repozytorium kanoniczne jest odrębną informacją.

**Rodzaj pracy:** `IDEA`. **Etap badań:** `PROPOSED`.

[Manuskrypt LaTeX](main.tex) zawiera odrębny tytuł, pytanie badawcze i projekt analizy. Jest to szkic badawczy; brak w nim niezweryfikowanych wyników empirycznych.

Temat i status odpowiadają jednoznacznemu identyfikatorowi MSC w rejestrze portfolio. Materiały źródłowe i dowody eksperymentalne zachowują właściciela we właściwym projekcie badawczym.

## Protokół 1.0.0

[Protokół i mapa dowodów](protocol.md) dokumentują kwalifikację oprogramowania oraz wymagania pomiarów fizycznych. PDF buduje `latexmk -norc -pdf main.tex`.

## Diagnostyka modelowa 1.2.0

`python timing_identifiability.py timing_identifiability.csv` odtwarza 45 niezależnie zdefiniowanych przypadków syntetycznych, nie pomiarów sprzętu. Granice identyfikacji wymagają par czasowych i niezależnej granicy opóźnienia. Szczegóły w main.tex; żadnej zmiany bramek i protokołu fizycznego.

