# ROADMAP — MSC-CR-P12

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex); nie zastępuje źródłowego protokołu, nie zmienia statusu naukowego ani zgód. Przed realizacją uzgodnić aktualne Issues i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Odczytać novelty.md i protocol.md; utrzymać IDEA_REVIEW, zweryfikować odrębność wobec P01/P06 i uzyskać GO. | Macierz dowodów, decyzja GO/DEFER/STOP | brak | COMPLETED |
| T02 | Zachować proponowany estymand: różnica zmian d′ od baseline do dnia 14, uśredniona po dwóch nietrenowanych dziedzinach; zweryfikować plan randomizacji i mocy. | Jawny protokół, estymand lub metryka i plan analizy | T01 GO | NOT_VERIFIED |
| T03 | Walidować równoważność bodźców, pomiar d′ i brak przecieku między domenami; pomiary dopiero po zgodach. | Reprodukowalna procedura, dowody QA i wymagane zgody | T02 | BLOCKED |
| T04 | Analizować zgodnie z protocol.md, raportować niepewność, odchylenia i brak transferu, jeśli wystąpi. | Raport wyników, niepewności i ograniczeń; skrypty Python, jeśli dotyczy | T03 | BLOCKED |
| T05 | Audyt redakcyjny, reprodukowalność i kompilacja | Zgodność twierdzeń z dowodami, decyzja właściciela | T04 | BLOCKED |

Następne zadanie: przygotować warianty kwalifikacji T02 zgodnie z GO właściciela dla dalszych prac koncepcyjnych. Wykonanie badania pozostaje wstrzymane. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: Decyzja projektowa: 20 wywiadów poznawczych, odrębny pilotaż 80 osób. Efekt planistyczny 0,20 d′; N=640 wyłącznie scenariusz do kwalifikacji, gdyż historyczne obliczenia nie gwarantują mocy 0,80 w całym zakresie. Przed zamrożeniem wybrać najmniejsze N podzielne przez 20 zapewniające moc co najmniej 0,80 w uprzednio określonych wiarygodnych warunkach, przy skalibrowanym błędzie I rodzaju i estymatorze właściwego modelu probitowego; zachować istniejące kryteria diagnostyczne. Pilotaż nie służy do wybierania efektu na podstawie obserwowanej różnicy ramion. Bez wykonania nowej symulacji, zamrożenia protokołu ani zmiany statusu.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T05; równoważność bodźców, d′, niepewność i brak transferu, jeśli wystąpi. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T05, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

## Uzupełnienie koncepcyjne 23.12.2026

[Analiza skali](analysis_sdt_scale.py) i [testy](test_sdt_scale.py): 36 komórek ilustracyjnych, rozdzielenie kontrastu warunkowego od marginalnego, kontrprzykład H3. Benjamin, Diaz i Wee (2009), [tekst pełny, teoria i eksperyment pamięciowy](https://pmc.ncbi.nlm.nih.gov/articles/PMC2862236/), DOI 10.1037/a0014351. Nie zamyka T01 ani kwalifikacji modelu; T02–T05 pozostają BLOCKED, brak danych i decyzji GO.

## T01 — ocena wykonalności 24.12.2026

| Kryterium | Dowód i ocena |
| --- | --- |
| Odrębność P01 | [Karta P01](../MSC-CR-P01/study.md): interakcja diagnostyczności i retoryki; P12 randomizuje trening i mierzy odroczoną zmianę czułości. |
| Odrębność P06 | [Karta P06](../MSC-CR-P06/study.md): bezpośrednia trafność bez AI; P12 bada odroczone rozróżnianie porad w dwóch nietrenowanych domenach. |
| Obciążenie | [Protokół](protocol.md): 3 fale × 3 domeny × 16 prób = 144 próby/osobę; przy scenariuszu N=640 maksymalnie 92 160 prób pomiarowych i 5 120 ćwiczeń. Osobno 20 wywiadów i pilotaż 80 osób. |
| Moc | Historyczny test Welcha nie kwalifikuje hierarchicznego estymatora probitowego; N=640 pozostaje scenariuszem. |
| Infrastruktura | Prototyp lokalny nie potwierdza serwerowej randomizacji, powrotu ani bezpiecznego zapisu. |
| Wkład | Odroczony transfer z rozdzieleniem czułości i kryterium; bez roszczenia do pierwszeństwa. |

Rekomendacja: warunkowe GO dla przygotowania koncepcji, DEFER dla rozpoczęcia badania. Formalne GO właściciela dla T01 niepotwierdzone; zachować IDEA_REVIEW, T01 częściowo udokumentowane, T02–T05 BLOCKED. Bez nowych danych, zgód, kwalifikacji mocy ani zamrożenia. Porównanie dokumentacyjne, nie pełny audit-live ani niezależna recenzja literatury.


## T01: odbiór koncepcji 29.12.2026

Oceniono źródła na rewizji `a1e5c5ddc443b417aa822a456caa1b6acfdf61e6`, porównano karty P01 i P06 oraz ponownie sprawdzono bank kandydacki. Uzupełnienie [przeglądu](novelty.md#aktualizacja-29122026) obejmuje także bliski precedens z grudnia 2026 r. Wkład P12 pozostaje odrębny: indywidualnie randomizowany trening, pomiar z poradami w dwóch domenach bez treningu po 14 dniach i rozdzielenie czułości od kryterium. Nie oznacza to pierwszeństwa ani szerokiego transferu umiejętności.

| Dowód | Wynik i ograniczenie |
| --- | --- |
| [Testy banku i kontrastów](test_simulation.py), [skala SDT](test_sdt_scale.py) | 144/144 kluczy zgodnych z niezależną kontrolą polecenia, przesłanek i mapowania odpowiedzi, 144/144 symetrycznych par porad, po 8 kluczy A/B w każdej z 9 komórek domeny i formy. Testy deterministyczne obejmują też odrzucenie zmienionego polecenia, kolejności odpowiedzi przy niezmienionym kluczu i jednostki miary. Nie zastępują oceny uczestników. |
| Konstrukcja bodźców | Trzy domeny stosują tę samą regułę kwalifikacji i optymalizacji; rodziny 0/1 i 2/3 różnią się kolejnością prezentacji. Bank służy testom oprogramowania, nie wykazuje zróżnicowania mechanizmów błędu ani równoważności psychometrycznej. |
| Estymand i obciążenie | Bez zmiany H1–H4 i estymandu. 144 prób pomiarowych i 8 ćwiczeń oznacza 97 280 pozycji w scenariuszu 640 osób (bez pytań wiedzy, oddzielnego pilotażu i wywiadów). To górna liczba planowanych obserwacji, nie kosztorys ani ustalone N. |
| Moc i infrastruktura | Dotychczasowy test Welcha ma charakter przybliżony; model hierarchiczny i kwalifikacja mocy pozostają otwarte. Lokalna demonstracja nie potwierdza bezpiecznej obsługi badania. |

Decyzja właściciela naukowego Mateusza Pomianka (29.12.2026): GO dla dalszych prac koncepcyjnych i kwalifikacji T02, zgodnie z rekomendacją recenzji. Badania z udziałem ludzi pozostają DEFER. T01 ma stan COMPLETED; T02 jest dopuszczone do kwalifikacji, ale jeszcze niezweryfikowane. Zachowano IDEA_REVIEW, brak danych i brak zamrożenia.

### Minimalna ścieżka dalszej kwalifikacji

1. Bez kosztów i rekrutacji: rozszerzyć przyszły bank kandydacki o rzeczywiście odmienne rodziny błędów, np. inną jednostkę porównania, brak przesłanki, sprzeczne ograniczenia, ocenę alternatywy. Pary porad i klucze muszą pozostać sprawdzalne. Nie mieszać banku treningowego z testowym.
2. Przed rozwojem nowego systemu: na istniejącym prototypie z fikcyjnymi rekordami sprawdzić rotację form, bilans trafnych i błędnych porad, spójność identyfikatorów oraz odtwarzanie kontrastów. Dopiero po pozytywnej kwalifikacji koncepcji ocenić zatwierdzoną platformę instytucjonalną; bez płatnego LLM, nowej aplikacji czy dodatkowej aparatury.
3. Porównać w T02 projekt obecny z oszczędniejszym wariantem ograniczenia liczby prób w komórce i zachowania obu domen oraz pomiaru odroczonego. Wariant krótszy wymaga niezależnej kalibracji rzetelności, równowagi pozycji, mocy i błędu I rodzaju. Redukcja do jednej sesji lub jednej domeny zmieniłaby pytanie H1, dlatego pozostaje odrębnym, niepreferowanym wariantem. Nie zmieniono protokołu.
4. Najpierw zakwalifikować estymator na danych syntetycznych przy jawnych założeniach o rozkładach i brakach; w razie braku wykonalnego wariantu odroczyć pełne badanie. Symulacja może uzasadnić decyzję projektową, lecz nie jest dowodem skuteczności treningu.

T02 obejmuje wyłącznie kwalifikację koncepcji i planu analizy; T03–T05 oraz PUB1–PUB3 pozostają BLOCKED. Nie rekrutować, nie wykonywać pomiarów, nie zamrażać protokołu. Plan koncepcyjny nie zastępuje niezależnej kontroli merytorycznej i wymogów etycznych.
