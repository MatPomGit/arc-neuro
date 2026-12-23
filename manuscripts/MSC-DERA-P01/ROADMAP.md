# ROADMAP — MSC-DERA-P01

Plan prospektywny oparty na [study.md](study.md) i [main.tex](main.tex). Stan źródłowy: CANDIDATE_VALIDATION_DATA_REQUIRED; bez zmiany statusu ani zgód. Brak zweryfikowanego dedykowanego Issue w tej iteracji. Przed realizacją uzgodnić aktualne Issues, protokół i dowody.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Odczytać protocol.md, zweryfikować prawa i proweniencję roboczej v3.0-PL oraz odrębność od HRI-P08. | Macierz źródeł, odrębność, decyzja GO/DEFER/STOP | brak | NOT_VERIFIED |
| T02 | Zaplanować niezależne EFA i CFA, symulację liczebności na podstawie pilotażu, kryteria dopasowania, rzetelność i trafność. | Jawny protokół, mierzalne kryteria, reprodukowalna procedura lub kod Python | T01 GO | BLOCKED |
| T03 | Po GO i zgodach zebrać niezależne próby; replikować model czynnikowy, ocenić niepewność rzetelności i trafności oraz warunki porównań scenariuszy. | Raport dowodów, niepewności i ograniczeń; wymagane zgody | T02 | BLOCKED |
| T04 | Audyt redakcyjny i reprodukowalność | Zgodność twierdzeń z dowodami, kompilacja, decyzja właściciela | T03 | BLOCKED |

Następne zadanie: zweryfikować T01 na aktualnych dowodach. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie wcześniejszych prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.


## Decyzja audytu 2026-12-13

Wybrano polichoryczną EFA z analizą równoległą i rotacją ukośną oraz ordinalną CFA z DWLS i korektą średniej/wariancji (WLSMV) jako preferowany estymator po kwalifikacji implementacji Python. Sama opcja DWLS w bibliotece nie dowodzi poprawności korekt, progów ani SE. Porównać z odporną ML jako wrażliwością dla siedmiu kategorii; nie zastępować WLSMV niezakwalifikowanym ULS. Uzasadnienie: Li (2016), DOI 10.3758/s13428-015-0619-7; dla dużego modelu konieczna kalibracja dopasowania, nie mechaniczne uniwersalne progi. Zachować niezależne EFA i CFA, 20 wywiadów, panel ekspercki zgodnie z protokołem. Scenariusz do kwalifikacji: 800 EFA i 800 CFA, nie zatwierdzone N. Dokładne obliczenie dwumianowe w Pythonie/SciPy: przy N=800 i p=0,02 prawdopodobieństwo mniej niż 5 odpowiedzi w jednej kategorii wynosi 0,000365; konserwatywna suma po 45 razy 7 kategoriach to 0,115. Przy p=0,01 ryzyko pojedynczej kategorii 0,09849; nie ratować rzadkich kategorii przez bezwarunkowe zwiększanie próby. Przed EFA niezależna ocena użycia kategorii; ewentualne merytorycznie uzasadnione łączenie sąsiednich kategorii tylko prospektywnie przed zamrożeniem CFA, z nową wersją skali i kalibracją. Symulacja właściwego estymatora, braków i precyzji dla 400/600/800/1000; wybrać najmniejsze wystarczające N w wielokrotnościach 20. Nie zmieniać kanonicznego instrumentu, praw ani statusu; jeśli kwalifikacja lub zasoby nie wystarczą, odroczyć pełną walidację.

E4.0 R05: zdefiniowano mierzalne tolerancje kwalifikacji i odrębne bramki Monte Carlo dla EFA/CFA oraz wybór najmniejszego przetestowanego N. [Protokół](protocol.md). Nie wykonano właściwej kwalifikacji ani symulacji mocy.


## Ścieżka publikacyjna do zgłoszenia

**Zakres:** artykuł w granicach dopuszczonego zakresu. Bramka wejściowa: T04; niezależna EFA/CFA, niepewność rzetelności i trafności oraz porównywalność scenariuszy. Zachować wszystkie wcześniejsze kryteria i statusy; ukończenie szkicu nie stanowi gotowości do zgłoszenia.

| Etap | Czynność i kryterium odbioru | Zależność / stan |
| --- | --- | --- |
| PUB1 | Zweryfikować docelowe czasopismo i alternatywę odpowiednie dla zatwierdzonego rodzaju pracy: zgodność tematu i typu pracy, aktualne oficjalne instrukcje, język, format, limity, koszty, wymagane pliki. Zapisać źródło i datę w tej roadmapie. | T04, BLOCKED |
| PUB2 | Zamknąć odbiór naukowy i redakcję zgłoszeniową: twierdzenia odpowiadają rzeczywistym dowodom, PDF skompilowany i sprawdzony wizualnie, cytowania rozliczone, kod/wyniki odtwarzalne jeśli dotyczy, pliki zgodne z wymaganym formatem wydawcy. | PUB1, BLOCKED |
| PUB3 | Autor zatwierdza dokładną wersję i pakiet, dokonuje zgłoszenia; odnotować rzeczywiste potwierdzenie redakcji, datę, ID i wersję, nie oznaczać jako submitted na podstawie samego przygotowania. | PUB2, BLOCKED |
