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
