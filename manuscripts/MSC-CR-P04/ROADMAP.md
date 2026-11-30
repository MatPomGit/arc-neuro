# ROADMAP — MSC-CR-P04 — Ramowanie porad LLM i brakujący kontekst a rozpoznanie nieuprawnionych założeń

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Przed realizacją odczytaj aktualny protokół, istniejące Issues i dowody; nie duplikuj prac. Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-CR-P04 | Macierz dowodów i GO/NO-GO | brak | NOT_VERIFIED |
| T02 | Zdefiniować nieuprawnione założenia i manipulację ramowaniem oraz brakującym kontekstem. | Jawne definicje, estymand i protokół | T01 GO | BLOCKED |
| T03 | Przygotować sparowane porady, niezależny klucz założeń i ocenę zgodności koderów. | Reprodukowalna procedura lub kod Python i testy | T02 | BLOCKED |
| T04 | Pilotaż zrozumiałości i randomizowane porównanie po zgodach. | Raport wykonalności, wymagane zgody i manifest dowodów | T03 | BLOCKED |
| T05 | Ocenić trafność rozpoznawania założeń, fałszywe alarmy i wpływ ramowania. | Wyniki z niepewnością i ograniczeniami | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.
