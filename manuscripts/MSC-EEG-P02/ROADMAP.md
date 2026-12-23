# ROADMAP — MSC-EEG-P02

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: PROPOSED; bez zmiany statusu ani zgód. Przed realizacją uzgodnić aktualne Issues, protokół i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Zdefiniować pełną sesję techniczną, mianownik rozpoczętych prób, konfigurację i backend; odróżnić kwalifikację urządzenia od poprawności oprogramowania P01. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Ustalić niezależne odniesienie dla jednostek, metadanych i czasu; przygotować testy utraty pakietów, reconnect i jakości sesji. | Jawny protokół, mierzalne kryteria, reprodukowalny kod Python i testy | T01 GO | BLOCKED |
| T03 | Po technicznej autoryzacji wykonać powtarzalne próby dla każdej konfiguracji; raportować odsetki pełnych sesji i przedziały niepewności bez wniosków klinicznych. | Raport dowodów, niepewności i ograniczeń; wymagane zgody | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: 3 próby demonstracyjne; opcjonalna faza niezawodności 40 prób na konfigurację i ścieżkę. Szczegóły main.tex i study.yaml. Bez nowej walidacji, zamrożenia i zgód.

22.12.2026: zawężono pierwszy zakres publikacyjny do studium technicznego jednej konfiguracji p21, 6 prób; brak grupy badawczej, pojedynczy operator wyłącznie gdy wymagany. Nie wymaga się 40 prób, innych presetów ani wzorców metrologicznych do samej demonstracji. Bez fizycznego PASS. Odrębny artykuł tylko przy istotnym wkładzie technicznym, w przeciwnym razie wspólna publikacja P01. Następny rzeczywisty krok: dostęp do Muse S Athena i wykonanie M03 z uzgodnioną konfiguracją. T01/T02/T03 nie odebrane; nie uruchamiano urządzenia.

22.12.2026: rzeczywisty replay offline przypiętego kodu fb9191f (Python 3.12.16), 7/7 testów źródłowych PASS; bez fizycznego urządzenia. Eksport przypiętej wersji przyjmuje wyłącznie semantykę czasu syntetyczną, fizyczny BIDS pozostaje odrębnie zablokowany.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** walidacja techniczna aparatury. Bramka wejściowa: T04; rzeczywiste próby sprzętu, pełne mianowniki i semantyka czasu; odrębna publikacja tylko przy samodzielnym wkładzie wobec EEG-P01. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

23.12.2026 (opracowanie lokalne 1.2.0): wprowadzono ostry zbiór identyfikacji liniowego dryfu przy niezależnych parach i założonym ograniczeniu zmiennego opóźnienia. `python timing_identifiability.py timing_identifiability.csv`: 45 przypadków, 135 sprawdzeń offsetu, 9 kontroli regresyjnych PASS, dwa raporty identyczne bajtowo. Nie kwalifikuje to sprzętu ani założonego D; T01/T02/T03 bez awansu; wymagane GO i fizyczne M03. Źródła: Pernet 2019, pełny tekst pp. 1–3; Kothe 2025, sekcja 2.2.5 i opis modelu czasu (fragmenty PDF/indeksu, dostęp HTML ograniczony); dokumentacja LSL 1.13, Time Synchronization, część Recording i Manual Synchronization (pełny tekst). Nie zakłada się użycia LSL w Neurolyze.

