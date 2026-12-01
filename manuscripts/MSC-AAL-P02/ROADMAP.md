# ROADMAP — MSC-AAL-P02 — Redukcja obciążenia poznawczego dzięki kontekstowej adaptacji interfejsu Smart Home

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Przed realizacją odczytaj aktualny protokół, istniejące Issues i dowody; nie duplikuj prac. Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-AAL-P02 | Macierz dowodów i GO/NO-GO | brak | NOT_VERIFIED |
| T02 | Zdefiniować obciążenie poznawcze oraz kontekstową adaptację Smart Home; ustalić komparator statyczny. | Jawne definicje, estymand i protokół | T01 GO | BLOCKED |
| T03 | Zbudować minimalny scenariusz zadaniowy z deterministycznym replay i kontrolą treści interfejsu. | Reprodukowalna procedura lub kod Python i testy | T02 | BLOCKED |
| T04 | Pilotaż wykonalności i równoważności zadań, następnie badanie po zgodach. | Raport wykonalności, wymagane zgody i manifest dowodów | T03 | BLOCKED |
| T05 | Porównać obciążenie, błędy i czas; kontrolować kompromis szybkość–dokładność. | Wyniki z niepewnością i ograniczeniami | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## Ustalenia wstępne T01/T1 (2026-11-30/12-01)

W przeglądzie wstępnym rozpoznano pytanie badawcze, hipotezy H1–H3, wstępny estymand i zmienne zależne. Odrębność literaturowa, liczebność próby, zamrożenie protokołu, wykonalność symulacji 2D i infrastruktura pozostają niepotwierdzone. Decyzja robocza: GO wyłącznie dla przygotowania dokumentacji i dalszej oceny wykonalności; NO-GO dla badań empirycznych. T01 pozostaje NOT_VERIFIED, T02–T06 zablokowane.

Zachowano wyłącznie dostępne streszczenie wcześniejszego przeglądu dokumentacyjnego. Pełna macierz dowodów i pierwotne materiały nie są dostępne; aktualny audyt źródeł i testy nie zostały wykonane. Notatka nie zmienia kryteriów odbioru, statusu naukowego ani zgód.
