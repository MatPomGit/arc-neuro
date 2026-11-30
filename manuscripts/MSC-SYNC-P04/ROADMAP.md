# ROADMAP — MSC-SYNC-P04

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: STOP_STANDALONE; bez zmiany statusu ani zgód. Przed realizacją uzgodnić aktualne Issues, protokół i dowody. Brak zweryfikowanego dedykowanego Issue w tej iteracji.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Utrzymać STOP_STANDALONE; ocenić nowość metrologicznej kalibracji przedziałów wobec SYNC-P01 i ADHD-P05 oraz zdecydować, czy wynik powinien pozostać częścią innego artykułu. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Wyłącznie po odrębnej decyzji o wznowieniu zdefiniować niezależną referencję zegarową i testy dryfu, utraty pakietów oraz offsetu. | Jawny protokół, mierzalne kryteria, reprodukowalny kod Python i testy | T01 GO | BLOCKED |
| T03 | Jeżeli wznowienie zostanie zatwierdzone, raportować pokrycie nominalnych 95% przedziałów i ich szerokość, z analizą scenariuszy; inaczej zachować STOP i nie uruchamiać odrębnej pracy. | Raport dowodów, niepewności i ograniczeń; wymagane zgody | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: utrzymać STOP; T01 tylko jako audyt zasadności ewentualnego wznowienia, bez aktywacji badań. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.
