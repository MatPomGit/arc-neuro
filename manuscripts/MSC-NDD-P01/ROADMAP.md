# ROADMAP — MSC-NDD-P01 — Architektura kontekstowej fuzji multimodalnej dla NDD

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Powiązane zadania: Nie wskazano zweryfikowanego dedykowanego Issue w tej iteracji. Przed realizacją odczytaj aktualny protokół, Issues i dowody; nie duplikuj istniejących prac. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-NDD-P01 | Macierz dowodów i GO/NO-GO | brak | NOT_VERIFIED |
| T02 | Określić kontekst, modalności, referencyjny wynik i granice nieklinicznej interpretacji. | Jawne definicje i kryteria, zapisane w protokole | T01 GO | BLOCKED |
| T03 | Zbudować minimalny model fuzji z maskami jakości i porównaniami unimodalnymi. | Reprodukowalna procedura, źródła lub kod Python i testy | T02 | BLOCKED |
| T04 | Testować syntetyczne awarie, zmiany domeny i brak danych; weryfikacja rzeczywistych danych tylko po zgodach. | Raport i dowody, wymagane zgody jeśli dotyczy | T03 | BLOCKED |
| T05 | Ocenić wartość inkrementalną kontekstu i kalibrację bez przecieku między uczestnikami. | Wyniki, niepewność i ograniczenia | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

Decyzja projektowa 2026-12-13: Przyrost predykcji niezależnie kodowanego powrotu do zadania. [Manuskrypt](main.tex), [formalny plan](study.yaml). Odrębność i wykonalność T01 nadal do odbioru; nie zmienia statusu naukowego ani zgód.

2026-12-22: opracowano formalny kontrast i warunkową architekturę. Precedens brakujących modalności Neverova i in. (2016), DOI 10.1109/TPAMI.2015.2461544, nie potwierdza trafności w NDD. T01 nadal do pełnego odbioru źródeł i proweniencji; bez zmiany statusu.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** metody predykcyjne. Bramka wejściowa: T06; rozdział predykcji od diagnozy, dostępność informacji i grupowane testy bez przecieku. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T06, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |

## T01: wcześniejsza praca i zakres migracji (2026-12-27)

Publiczny preprint Mateusza Pomianka i Anny Łężniak-Serugi, [arXiv:2610.04705v1](https://arxiv.org/abs/2610.04705v1), 03.10.2026, opisuje architekturę koncepcyjną oddzielającą jakość i dostępność modalności, kontekst oraz niepewność. Nie raportuje badania uczestników ani wytrenowanego systemu. Porównać jego zakres z bieżącym, niezależnie kodowanym powrotem do zadania w oknie 30 s; nie przypisywać dawnych wyników temu estymandowi. Przed wykorzystaniem wcześniejszych materiałów sprawdzić odrębność, autorstwo i prawa, zachować historyczne wersje oraz zidentyfikować niezależnie dostępne dowody. T01 pozostaje NOT_VERIFIED; T02–PUB3 bez zmian.
