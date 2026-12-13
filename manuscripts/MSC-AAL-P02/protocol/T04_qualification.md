# T04. Kwalifikacja stanowiska i dopuszczenie pilotażu

Projekt procedury, 2026-12-09. Bez uczestników. Podstawa: 998566917d4c2eb3fd0dd66d4a9210ed4d3373f1. ST-06: NOT_VERIFIED. Nie zmieniać H1/H2, estymandu ani przydziału. [Analiza precyzji](T04_calibration.md) pozostaje aktualnym wynikiem projektowym.

## 1. Kwalifikacja techniczna

Na docelowym stanowisku zapisać SHA, wersje Python/Tk/SQLite/OS, rozdzielczość, skalowanie, częstotliwość odświeżania, model ekranu i myszy, konfigurację zasilania oraz lokalny typ dysku. Wyłączyć powiadomienia i automatyczne usypianie. Użyć tej samej konfiguracji S/A. Uruchomić:

```sh
python -m unittest discover -s manuscripts/MSC-AAL-P02/tests -v
```

Wymagać wszystkich testów PASS, bez pominiętych testów GUI na stanowisku. Sprawdzić cztery scenariusze w obu wariantach, instrukcje, brak obcięcia tekstu, widoczność wyróżnienia, obsługę myszy, reset, brak oceny, limit, awarię i zamknięcie. Użyć wyłącznie lokalnych technicznych baz. Testy automatyczne nie potwierdzają fizycznej prezentacji bodźca.

## 2. Latencja

Rozdzielić: wejście fizyczne → callback, callback → zatwierdzenie SQLite, zatwierdzenie → render, render → zmiana luminancji. Zegar monotoniczny mierzy czas programowy, a update_idletasks nie potwierdza emisji światła. Nominalny deadline nie jest fizycznym końcem ekspozycji.

Na stanowisku wykonać po 30 technicznych prób na każdą parę scenariusz–wariant, w naprzemiennej kolejności S/A i A/S, po 5 rozgrzewkowych na parę poza analizą. Dla każdej próby rejestrować callback i koniec renderowania wraz z zatwierdzeniem zapisu, w ns z jednego zegara; do pomiaru fizycznego użyć dostępnego, zweryfikowanego układu pomiarowego lub kamery o znanej częstotliwości, obejmującej jednocześnie sygnał wejściowy i ekran. Bez aparatury oznaczyć fizyczną latencję UNAVAILABLE. Kamera wyłącznie na urządzenia, bez osób. Nie utożsamiać czasu wywołania przycisku przez skrypt z fizycznym wejściem.

Raportować n, medianę, p95 (nearest rank), maksimum, rozdzielczość pomiaru, liczbę błędów oraz różnice A−S osobno dla scenariusza. Zachować surowe pomiary techniczne i konfigurację. Przyjęte progi inżynierskie (decyzja 13.12.2026): p95 callback→render ≤50 ms, bezwzględna różnica median A−S ≤10 ms, zero utraconych rekordów. Przyjęty roboczy fizyczny budżet błędu pomiaru czasu ≤100 ms (10% roboczej praktycznej różnicy czasu 1 s); przed pomiarem potwierdzić rozdzielczość i niepewność aparatury. Raportować fizyczną latencję i różnice A−S. Brak wiarygodnego pomiaru oznacza UNAVAILABLE, bez przypisywania PASS. Progi programowe nie są normą psychometryczną. Przekroczenie wymaga naprawy i powtórzenia kwalifikacji, bez selektywnego usuwania prób.

## 3. Kalibracja scenariuszy

Technicznie: jedna wymagana akcja dla simple_light/simple_vent, trzy dla complex_light/complex_vent; identyczny zakaz alarmu, stan początkowy, dostępność funkcji i reguły błędów S/A. Porównać minimalne ścieżki, położenie kontrolek, liczbę słów instrukcji, kolejność i odległości między kontrolkami. Różnice motoryczne i semantyczne odnotować, nie interpretować jako równoważności psychometrycznej. Nie dodawać scenariuszy bez potrzeby.

Po zgodach: pilotaż N=20 (2–3 osoby na slot; 80 zaplanowanych prób; dwa pełne bloki i z góry losowany blok 4: jedna osoba na sekwencję, dwie na rotację), odrębny od próby głównej. Przed pomiarem stosować zweryfikowaną polską instrukcję i kotwice Mental Demand (0–100 co 5 pkt). Kryteria operacyjne: co najmniej 18/20 osób poprawnie parafrazuje instrukcję i kierunek skali; ≥90% rozpoczętych prób kończy się sukcesem; ≥90% ma ocenę; zero utraconych rekordów. Raportować również wyniki dla każdej komórki i scenariusza oraz przyczyny przerwań; <80% sukcesu lub dostępnych ocen w którejkolwiek komórce oznacza korektę i ponowną ocenę przed badaniem głównym. Porównać warianty scenariuszy wewnątrz poziomu na podstawie różnic marginalnych z równą wagą S/A: robocze marginesy 10 pkt Mental Demand i 20 pp ukończenia; przekroczenie uruchamia przegląd scenariusza, nie wybór według efektu A−S. Raportować niepewność i efekty podłogi/sufitu; N=20 i brak istotności nie dowodzą równoważności. Limity pilotażowe 60 s (proste), 180 s (złożone), identyczne S/A. Przed badaniem głównym na podstawie połączonych S/A czasów i niepowodzeń można wydłużyć wspólny limit, zaokrąglając w górę do 15 s, bez skracania poniżej wartości pilotażowych, z dokumentacją przyczyn przed zamrożeniem. Nie kalibrować według kierunku H1. Parametry precyzji i końcową liczebność ustalić zgodnie z T04_calibration.md.

## 4. Minimalny plan danych (decyzje projektowe; zatwierdzenie instytucjonalne wymagane)

Dane techniczne: synthetic_technical, bez identyfikatorów osób, osobne lokalne bazy. Dane przyszłego badania: losowy kod uczestnika, slot, okres, scenariusz, wariant, zdarzenia i czasy, zakończenie, Mental Demand lub brak, doświadczenie według definicji w study.md. Obecny demonstrator nie obsługuje uczestników; przed pilotażem wymagany zatwierdzony schemat i odrębna implementacja identyfikacji sesji. Zgody i klucz kodów przechowywać oddzielnie od pomiarów, szyfrowane, z dostępem ograniczonym do upoważnionych osób. Bez danych osobowych w GitHub, logach CI i publicznych artefaktach. Kopia zapasowa szyfrowana; sprawdzić odtworzenie i sumy SHA-256. Eksport analityczny tylko z kopii, zachować oryginał i manifest wersji. Braki i awarie zachować jako jawne kody. Administrator, podstawa prawna, okres retencji, procedura wycofania zgody i usunięcia danych wymagają decyzji instytucjonalnej; nie przyjmować arbitralnego terminu. Publikować wyłącznie zatwierdzone dane zagregowane lub odpowiednio zanonimizowane.

## 5. Bramka

GO dla pilotażu wymaga łącznie: kwalifikacji ST-06 z manifestem, pozytywnych testów GUI i zapisu, zatwierdzonych budżetów latencji i kryteriów kalibracji, zweryfikowanej wersji skali, zatwierdzonego planu danych i implementacji sesji, zgód etycznych/organizacyjnych oraz autoryzacji właściciela. GO dla badania głównego dodatkowo wymaga raportu pilotażu, ustalonych limitów, liczebności, reguły modelu i zamrożonego protokołu. Aktualnie NO-GO dla obu. Brak fizycznych pomiarów i uczestników. Nie powtarzano analizy precyzji.

Manifest odbioru: SHA, data, konfiguracja, ścieżki dowodów i SHA-256, liczba prób/testów, pominięcia, wyniki latencji, odstępstwa, decyzja PASS/FAIL/UNAVAILABLE dla każdej bramki, osoba zatwierdzająca. Przechowywać poza publicznym repozytorium, jeśli zawiera dane chronione.

## 6. Reprodukcja programowa

Istniejący [qualification.py](qualification.py) sprawdza wszystkie 32 pary krawędzi osiągalnych stanów i mierzy czas Button.invoke → update_idletasks, łącznie z zapisem SQLite. Schemat 2 rejestruje znaczniki perf_counter_ns: invoke, początek callback, powrót z akwizycji po zatwierdzeniu SQLite, koniec konfiguracji widżetów oraz koniec idle flush. Pierwszy odcinek jest wyłącznie programowym wywołaniem, drugi obejmuje także replay i walidację, ostatni nie mierzy luminancji. Próg 50 ms dotyczy callback→idle. Walidacja wymaga dokładnego zbioru kluczy scenariusz/wariant/blok/krok i monotoniczności znaczników. Raport automatyczny stanowi część manifestu; parametry fizyczne oraz decyzja osoby zatwierdzającej pozostają do uzupełnienia. Uruchomienie na docelowym stanowisku:

```sh
python manuscripts/MSC-AAL-P02/protocol/qualification.py --benchmark --repeats 30 --warmup 5 --workdir /tmp --output /tmp/aal-qualification.json
```

Na stanowisku zastąpić /tmp prywatnym katalogiem na docelowym dysku. Raport zawiera surowe czasy, metadane środowiska i sumy źródeł. CI bazowego HEAD [#48247749315](https://github.com/MatPomGit/arc-neuro/actions/runs/48247749315) SUCCESS; szczegółowy wynik nowych testów i pomiarów stanowiska pozostaje do potwierdzenia. Progi przyjęto projektowo 13.12.2026; nie potwierdzają wykonania pomiaru ani kwalifikacji ST-06.
