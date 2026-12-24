# MSC-CR-P05 — Wspólne wsparcie i selektywność polegania na poradach AI

**Program:** `arc-neuro` · **obszar:** `cognition` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `PROSPECTIVE`.

## Rewizja zakresu, 24.12.2026

Wprowadzono metodologiczny benchmark syntetyczny zamiast porównania rozwojowego. Pierwotne badanie grup 10–12, 15–17 i 20–30 lat pozostaje DEFER; [pełny wcześniejszy prospekt, protokół i metadane](https://github.com/MatPomGit/arc-neuro/tree/b1f56ee863c8a325df4067081013df4ec035552f/manuscripts/MSC-CR-P05). Nie rozpoczęto rekrutacji ani nie zmieniono zgód.

**Pytanie:** jak trafność bazowa, niejednakowe wsparcie banku, DIF i braki wpływają na estymację selektywności polegania na poradach AI? Docelowy kontrast to różnica średnich po równoważnie ważonym wspólnym banku warunkowych składników korekty i pogorszenia. Weryfikacja obejmuje oddzielne mianowniki, nieestymowalność, błąd, pokrycie i niepewność Monte Carlo. [Manuskrypt](main.tex), [formalny plan](study.yaml), [stan i kryteria](ROADMAP.md).

**Materiał:** dotychczasowy ekran wsparcia jest syntetyczny; dalsze scenariusze z generowaniem Z są prospektywne. Nie przypisuje się wyników grupom wieku ani rzeczywistym użytkownikom. Wystarczy lokalny Python; stanowisko ST-07 i aplikacje pozostają opcjonalnymi zależnościami wyłącznie dla odroczonego prospektu. Nie są potrzebne do benchmarku.

**Decyzja po recenzji:** wyłącznie binarne zadania i wybór między własną odpowiedzią a poradą. H1 dla zmian $c\ne e$, dla przyrostu $c+e>0$. Nowa siatka N=60/102/162/222/300 zapewnia pełne trójki; historyczne 100/160/220 pozostają wyłącznie ekranem opisowym. Wnioskowanie warunkowe na banku używa bootstrapu całych bloków w grupie (999 replik, próg 95% estymowalnych); raportować mianowniki wszystkich prób i oddzielnie wydanych przedziałów, bez imputacji brakującego wsparcia.

**Warunek realizacji:** zamrozić parametry generatora, porównania, kryteria i odrębne ziarna; przed publikacją potwierdzić wkład wobec istniejących metod i odtwarzalność. Brak danych empirycznych nie jest wynikiem zerowym. Zgłoszenie wymaga odrębnej decyzji autora.
