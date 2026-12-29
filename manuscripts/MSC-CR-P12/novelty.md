# Odrębność MSC-CR-P12

Ocena zakresowa opiera się na bieżącym publicznym drzewie ARC Neuro oraz opisach źródeł wydawców i publikacji. Lokalizacja robocza jest wskazana w katalogu programu. Pusty rejestr portfolio nie ustala właściciela kanonicznego odrębnego repozytorium. Stan wymagający weryfikacji dotyczy pełnego protokołu sprzed migracji, jeżeli istnieje.

| Projekt | Różnica względem P12 |
| --- | --- |
| P01 | Eksperymentalna jakość dowodu × retoryka LLM i bieżący osąd. P12 kontroluje styl i manipuluje treningiem. |
| P02 | Naturalne korzystanie z AI, późniejszy osąd bez AI u dorosłych. P12 testuje rozróżnianie rekomendacji podczas używania AI. |
| P03 | Językowa dyfuzja norm w sieciach społecznych z AI. |
| P04 | Ramowanie i brakujące przesłanki. P12 porównuje uogólnienie treningu, przy ustalonej prezentacji porad. |
| P05 | Rozwojowe różnice zaufania i samodzielności. P12 obejmuje dorosłych i randomizowany przydział treningu. |
| P06 | Niezależność poznawcza po krótkiej edukacji o AI. Najbliższe podobieństwo projektu. Pierwszorzędowy wynik P06 to bezpośredni osąd bez AI. P12 wykorzystuje odroczony kontrast SDT z poprawną oraz błędną poradą. |
| P07 | Pewny ton pierwszej porady. P12 zachowuje stały ton. |
| P08 | Naturalne prompty uczniów i uzasadnienia. P12 stosuje zamrożone porady oraz wynik behawioralny przyjęcia. |
| P09 | Porady AI, odpowiedzialność i relacje rówieśnicze. |
| P10 | Moderacja przez etap edukacji, osąd bez AI. P12 testuje zmianę domeny i utrzymuje wspólną populację. |
| P11 | Benchmark automatyczny oceny argumentów i retoryki. P12 mierzy reakcje ludzi. |

## Porównanie z literaturą

Barnett i Ceci (2002), część o wymiarach transferu, uzasadniają jawne określenie zmian domeny, formatu i czasu. Gick i Holyoak (1983), abstrakt i opis eksperymentów, wskazują rolę porównań w indukcji schematu. Halpern (1998), abstrakt, opisuje monitorowanie, strukturę i dyspozycje jako składniki treningu. Sala i Gobet (2019), abstrakt, oceniają transfer w treningach zdolności poznawczych, czyli klasę interwencji inną niż ocena porad.

Roozenbeek i współpracownicy (2022), abstrakt i opis badań, dostarczają precedensu treningu technik manipulacji w mediach społecznościowych. Buçinca i współpracownicy (2021), sekcje dotyczące interwencji i badania użytkowników, badają wymuszanie refleksji przy bieżącej decyzji. Schemmer i współpracownicy (2023), opis konstruktu, rozdzielają adekwatne poleganie na AI i na własnej odpowiedzi w sytuacji rozbieżności. Fleming i Lau (2014), sekcje o bias, sensitivity i efficiency, stanowią podstawę rozdzielenia pewności, trafności i czułości metapoznawczej. Lee i See (2004), abstrakt, wiążą deklarowane zaufanie z poleganiem i charakterystykami systemu. Skitka i współpracownicy (1999), abstrakt, opisują pominięcia i błędy działania przy automatycznym wsparciu.

Najbliższe prace edukacyjne dotyczą cyfrowego treningu krytycznego rozumowania w internecie ([DOI](https://doi.org/10.1111/ijtd.12368)) oraz odroczonej skuteczności krótkiej interwencji przeciw dezinformacji ([CHB](https://www.sciencedirect.com/science/article/pii/S0747563224002061)). P12 łączy odroczony test w nowych dziedzinach z oddzielnym oszacowaniem korzyści i kosztu odrzucania rekomendacji. Dowód pierwszeństwa wymaga pełnotekstowego przeszukania materiałów ACM, APA, Scopus i cytowań w obu kierunkach. Dalsze zapytania powinny łączyć `AI advice`, `appropriate reliance`, `transfer`, `training` i `delayed`, uwzględniając także równoważne terminy z badań nad automatyzacją. Obecny przegląd potwierdza odrębność portfolio i formułuje weryfikowalny wkład bez roszczenia do pierwszeństwa.

## Aktualizacja 29.12.2026

Odczytano ponownie źródła pierwotne dotyczące interwencji w poleganiu na AI. Nie jest to przegląd systematyczny ani pełnotekstowy audyt wszystkich baz.

| Praca | Zakres dowodu | Odrębność i implikacja dla P12 |
| --- | --- | --- |
| [Buçinca i in. (2021)](https://doi.org/10.1145/3449287), [pełny tekst](https://arxiv.org/html/2102.09692), sekcje 3, 4 i 6 | Eksperyment N=199: wymuszenie zastanowienia w interfejsie ograniczało nadmierne poleganie na AI, przy koszcie subiektywnej oceny użyteczności. | P12 sprawdza przeniesienie strategii poza trening po upływie czasu, nie skuteczność bieżącej blokady interfejsu. |
| [Schemmer i in. (2023), ICIS](https://arxiv.org/abs/2310.02108), [pełny tekst](https://arxiv.org/pdf/2310.02108), s. 7–10 | N=100 rekrutowanych; uczenie na przykładach klasyfikacji ptaków, pomiar wiedzy przed i po jednej sesji, osobno RAIR i RSR. Wyniki po wykluczeniach obejmowały 94 osoby. | Uzależnienie decyzji od rozróżnienia trafności porad nie stanowi nowości P12. Odróżnia je 14-dniowy pomiar zmiany czułości w dwóch niećwiczonych dziedzinach. P12 zachowuje jawne mianowniki RAIR/RSR. |
| [Xiong i in. (2026), TRACE](https://doi.org/10.3389/fpsyg.2026.1979417), abstrakt wydawcy (pełny tekst przekierowuje do abstraktu) | Randomizacja 24 klas (480 studentów), cztery tygodniowe sesje. Wczesny transfer bez AI był niejednoznaczny w analizie klastrowej; odroczony transfer bez AI w 33. dniu był bliski zeru. W 35. dniu adekwatne poleganie na stałych poradach zawodowych było lepsze po AI+TRACE niż po samym AI: OR = 1,68 (95% CI 1,30–2,17; klastrowanie po klasie, Holm p = 0,00678). Nierówny odsetek ukończenia, sześć par klas i niska spójność między przypadkami ograniczają uogólnienie. | Bliski precedens dla rozdzielenia odroczonej samodzielności i polegania na AI. Wynik polegania na poradach nie jest dowodem transferu bez AI ani bezpośrednim oszacowaniem d′. Nie wolno przypisywać P12 pierwszeństwa. P12 proponuje test czułości i kryterium w dwóch innych dziedzinach oraz indywidualną randomizację, nie replikację interwencji TRACE. Pełny tekst wymaga późniejszego odbioru. |

Zachowanie tego samego logicznego zadania przy zmianie słownictwa i kontekstu stanowi ograniczoną formę transferu. Obecny generator ma trzy dziedziny, ale wszędzie wymaga selekcji według jawnego warunku i wyboru optimum. Różnice formatu i rodzin błędów w banku docelowym należy kwalifikować niezależnie od tematyki. Większa odległość transferu nie może zostać wywnioskowana z samych nazw dziedzin. Bez tego ograniczenia odroczony efekt mógłby oznaczać utrwalenie jednej reguły, a nie rozwój szerokiej odporności poznawczej.
