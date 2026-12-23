# ROADMAP — MSC-SYNC-P04

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: STOP_STANDALONE; bez zmiany statusu ani zgód. Przed realizacją uzgodnić aktualne Issues, protokół i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Utrzymać STOP_STANDALONE; ocenić nowość metrologicznej kalibracji przedziałów wobec SYNC-P01 i ADHD-P05 oraz zdecydować, czy wynik powinien pozostać częścią innego artykułu. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | VERIFIED_STOP |
| T02 | Wyłącznie po odrębnej decyzji o wznowieniu zdefiniować niezależną referencję zegarową i testy dryfu, utraty pakietów oraz offsetu. | Jawny protokół, mierzalne kryteria, reprodukowalny kod Python i testy | T01 GO | BLOCKED |
| T03 | Jeżeli wznowienie zostanie zatwierdzone, raportować pokrycie nominalnych 95% przedziałów i ich szerokość, z analizą scenariuszy; inaczej zachować STOP i nie uruchamiać odrębnej pracy. | Raport dowodów, niepewności i ograniczeń; wymagane zgody | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: brak dopuszczalnego zadania naukowego przy decyzji STOP. T02–T04 pozostają nieaktywne do odrębnej decyzji właściciela o wznowieniu. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01: ocena odrębności i wykonalności (2026-12-13)

Przegląd porównawczy źródeł kanonicznych, nie systematyczny przegląd literatury. Baza arc-neuro: `9d362e2d59e9538e31110e8750932bfcd9b80a9d`; baza arc-ai: `9365eaee0c93865d5d7c4fa917beb4326e372d50`.

| Źródło | Estymand i metoda | Znaczenie dla P04 |
| --- | --- | --- |
| [SYNC-P04: study.md](study.md), [main.tex](main.tex) | Pokrycie i szerokość nominalnych 95% przedziałów czasu zdarzenia; kontrast odchylenia pokrycia od 0,95 dla modelu dryfu i stałego offsetu, walidacja poza dopasowaniem, losowe i blokowe braki. | Odrębny cel metrologiczny, ale brak wyników, zatwierdzonego protokołu i kwalifikacji aparatury. |
| [SYNC-P01: main.tex](https://github.com/MatPomGit/arc-ai/blob/9365eaee0c93865d5d7c4fa917beb4326e372d50/manuscripts/MSC-SYNC-P01/main.tex), [study.md](https://github.com/MatPomGit/arc-ai/blob/9365eaee0c93865d5d7c4fa917beb4326e372d50/manuscripts/MSC-SYNC-P01/study.md) | Bezwzględny błąd czasu i propagacja do czasu recovery; modele naiwne, afiniczne i odcinkowe, wstrzykiwanie dryfu, niezależna walidacja. Status DEFER. | Wspólne modele zegara i referencja; pokrycie przedziałów byłoby dodatkową miarą, a nie tym samym estymandem. |
| [ADHD-P05: synchronizacja](https://github.com/MatPomGit/arc-neuro/blob/9d362e2d59e9538e31110e8750932bfcd9b80a9d/manuscripts/MSC-ADHD-P05/sections/03_synchronization_pipeline.tex), [rozszerzenie walidacji](https://github.com/MatPomGit/arc-neuro/blob/9d362e2d59e9538e31110e8750932bfcd9b80a9d/manuscripts/MSC-ADHD-P05/sections/05a_validation_extension.tex) | Afiniczna transformacja zegarów, niezależne znaczniki referencyjne o udokumentowanej niepewności, rozłączne pary kalibracyjne i walidacyjne, błędy czasowe, dryf, luki i utrata pakietów; kwalifikacja okien EEG. | Bezpośrednie miejsce dla ewentualnego rozszerzenia metrologicznego, bez tworzenia drugiego niezależnego benchmarku. |

### Rozstrzygnięcie: STOP

Różnica estymandów jest rzeczywista: niski błąd punktowy nie gwarantuje kalibracji przedziałów, a wysokie pokrycie może wynikać z nadmiernej szerokości. Nie jest to jednak wystarczający argument za odrębnym artykułem przy współdzielonej aparaturze, modelach i walidacji. Przyrost wartości naukowej pozostaje możliwy jako analiza jakości synchronizacji w ADHD-P05, jeżeli zostanie osobno zatwierdzona; wpływ błędu na recovery pozostaje domeną SYNC-P01. Nie zmieniano tych prac. Nie ustalono bezwzględnej nowości w literaturze; decyzja opiera się na odrębności wyników, wykonalności i oszczędności wspólnego protokołu, zgodnie z polityką wkładu z 2026-12-10.

Do ewentualnej przyszłej oceny przyjąć rozróżnienie między przedziałem predykcji czasu pojedynczego zdarzenia a przedziałem ufności parametrów zegara; mianownik pokrycia powinien dotyczyć niezależnie zweryfikowanych zdarzeń, a brak możliwości wyznaczenia przedziału raportować oddzielnie. Jest to uwaga metodologiczna T01, nie zatwierdzony protokół T02. Bez niezależnej referencji, danych o brakach i praw do akwizycji nie można potwierdzić nominalnego pokrycia fizycznego ani klinicznej przydatności.

Kryterium T01: macierz trzech prac, odrębność estymandów, decyzja STOP i proponowane miejsce wykorzystania wyniku spełnione. Stan źródłowy STOP_STANDALONE pozostaje bez zmian; brak nowych wyników empirycznych lub symulacyjnych i brak aktywacji badań.

## Uzupełnienie redakcyjne T01 (2026-12-15)

Wersja 1.1.0 `main.tex` rozszerza uzasadnienie decyzji, definicje map czasu i przedziałów predykcji, pokrycie na wspólnym zbiorze zdarzeń oraz osobne miary dostępności i szerokości. Są to propozycje metodyczne, nie aktywacja T02. Przejrzane źródła: Bland i Altman (1986), sekcje Measuring Agreement i Precision of Estimated Limits of Agreement; Pernet et al. (2020), Box 1 i opis parametrów akwizycji; Kothe et al. (2025), wprowadzenie i omówienie opóźnień toru; Gneiting i Raftery (2007), sekcja 6.2, równanie 43. DOI w bibliografii. Nie zmieniono study.md, study.yaml, paper.json, aparatury ani zakresu innych prac. Decyzja STOP_STANDALONE pozostaje aktualna; następny krok naukowy wyłącznie po odrębnej decyzji właściciela.


## Ścieżka publikacyjna do zgłoszenia

**Stan:** nie zgłaszać osobno; tylko zaakceptowany wynik przenieść do odpowiedniego istniejącego projektu po odrębnym uzgodnieniu. Ten plan nie jest upoważnieniem do wznowienia ani zgłoszenia.

1. Rozliczyć decyzję STOP/ARCHIVED i udokumentować istniejące dowody zgodnie z roadmapą.
2. Tylko po odrębnym GO dla odrębnego pytania albo przeniesienia materiału do zaakceptowanego manuskryptu wybrać odpowiednią formę i czasopismo.
3. Przeprowadzić odbiór naukowy oraz przygotować PDF/pakiet wg aktualnych instrukcji wydawcy; autor zatwierdza wersję i dokonuje ewentualnego zgłoszenia. Zapisać rzeczywisty identyfikator tylko po potwierdzeniu.

Stan etapów publikacyjnych: BLOCKED. Bez automatycznej reaktywacji.
