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

Po zgodach: pilotaż N=20 (2–3 osoby na slot; 80 zaplanowanych prób; dwa pełne bloki i z góry losowany blok 4: jedna osoba na sekwencję, dwie na rotację), odrębny od próby głównej. Przed pomiarem stosować zweryfikowaną polską instrukcję i kotwice Mental Demand (0–100 co 5 pkt). Kryteria operacyjne: co najmniej 18/20 osób poprawnie parafrazuje instrukcję i kierunek skali; ≥90% rozpoczętych prób kończy się sukcesem; ≥90% ma ocenę; zero utraconych rekordów. Raportować również wyniki dla każdej komórki i scenariusza oraz przyczyny przerwań; <80% sukcesu lub dostępnych ocen w którejkolwiek komórce oznacza korektę i ponowną ocenę przed badaniem głównym. Porównać warianty scenariuszy wewnątrz poziomu na podstawie różnic marginalnych z równą wagą S/A: robocze marginesy 10 pkt Mental Demand i 20 pp ukończenia; przekroczenie uruchamia przegląd scenariusza, nie wybór według efektu A−S. Raportować niepewność i efekty podłogi/sufitu; N=20 i brak istotności nie dowodzą równoważności. Limity pilotażowe 60 s (proste), 180 s (złożone), identyczne S/A. Przed badaniem głównym na podstawie połączonych S/A czasów i niepowodzeń można wydłużyć wspólny limit, zaokrąglając w górę do 15 s, bez skracania poniżej wartości pilotażowych, z dokumentacją przyczyn przed zamrożeniem. Nie kalibrować według kierunku H1. Parametry precyzji opisać zgodnie z T04_calibration.md przy stałym N=60 badania głównego, bez dalszej optymalizacji liczebności.

### Robocza instrukcja Mental Demand (aktualizacja 2026-12-21, do zatwierdzenia przed pilotażem)

Podstawa: [NASA-TLX, wersja 1.0, dodatek A, s. 13](https://www.nasa.gov/wp-content/uploads/2026/03/nasa-tlx-v1-0-searchable-text-and-forms.pdf) oraz [Zużewicz i in. (2014), CIOP-PIB, s. 38 (PDF s. 39)](https://www.ciop.pl/CIOPPortalWAR/file/93221/zuzewicz2.pdf#page=39). Polski poradnik potwierdza nazwę wymiaru, odniesienie do poznania i percepcji oraz 21-stopniową skalę. Poniższe brzmienie jest własną adaptacją instrukcji do krótkiej próby, nie cytatem ani zwalidowanym formularzem.

**Wymagania umysłowe**

> Oceń ostatnią próbę. Jeśli została przerwana, uwzględnij wyłącznie jej wykonaną część.
>
> Jak dużej aktywności umysłowej i percepcyjnej wymagało wykonanie tej próby (np. myślenia, podejmowania decyzji, obliczania, zapamiętywania, obserwowania i wyszukiwania informacji)? Czy zadanie było łatwe czy wymagające, proste czy złożone, dopuszczające niedokładności czy wymagające dużej precyzji?

Kotwice: 0 „niskie wymagania umysłowe”, 100 „wysokie wymagania umysłowe”. Dokładnie 21 wartości 0–100 co 5 pkt, jeden zapis na ocenioną próbę. Nie wyświetlać wartości domyślnej ani komunikatu sugerującego lepszą odpowiedź. Identyczny ekran, brzmienie i kolejność w S/A, przed informacją zwrotną. Brak oceny zapisać jako null. Nie obliczać wag ani globalnego TLX / Raw TLX.

Kapica (2025), *Skale obciążenia pracą*, bibliografia i opis badania 1, wskazuje opracowania Bicka-Capały (2007) oraz Zielińskiego i Biernackiego (2010). Przed odbiorem wersji językowej pozyskać ich formularz i sprawdzić zgodność treści oraz warunki użycia; do tego czasu nie deklarować standaryzowanej adaptacji. Poradnik CIOP z 2014 r. nie jest źródłem walidacji psychometrycznej tego pojedynczego pytania.

Przed dopuszczeniem uczestników dwujęzyczna osoba z kompetencjami HCI/psychometrii powinna porównać roboczą wersję z angielską definicją, a druga osoba niezależnie ocenić zgodność znaczenia i kotwic. Uzgodnić i zapisać wersję przed pilotażem. W zatwierdzonym pilotażu stosować istniejące kryterium parafrazy instrukcji i kierunku skali (18/20); odnotować niejednoznaczności bez dodatkowych prób ani doboru N. Bez twierdzenia o walidacji językowej. Nie zmieniono GUI, skali, liczebności ani reguł analizy.

## 4. Minimalny plan danych (decyzje projektowe; zatwierdzenie instytucjonalne wymagane)

Dane techniczne: synthetic_technical, bez identyfikatorów osób, osobne lokalne bazy. Dane przyszłego badania: losowy kod uczestnika, slot, okres, scenariusz, wariant, zdarzenia i czasy, zakończenie, Mental Demand lub brak, doświadczenie według definicji w article.yaml (study.description). Obecny demonstrator nie obsługuje uczestników; przed pilotażem wymagany zatwierdzony schemat i odrębna implementacja identyfikacji sesji. Zgody i klucz kodów przechowywać oddzielnie od pomiarów, szyfrowane, z dostępem ograniczonym do upoważnionych osób. Bez danych osobowych w GitHub, logach CI i publicznych artefaktach. Kopia zapasowa szyfrowana; sprawdzić odtworzenie i sumy SHA-256. Eksport analityczny tylko z kopii, zachować oryginał i manifest wersji. Braki i awarie zachować jako jawne kody. Administrator, podstawa prawna, okres retencji, procedura wycofania zgody i usunięcia danych wymagają decyzji instytucjonalnej; nie przyjmować arbitralnego terminu. Publikować wyłącznie zatwierdzone dane zagregowane lub odpowiednio zanonimizowane.

## 5. Bramka

GO dla pilotażu wymaga łącznie: kwalifikacji ST-06 z manifestem, pozytywnych testów GUI i zapisu, zatwierdzonych budżetów latencji i kryteriów kalibracji, zweryfikowanej wersji skali, zatwierdzonego planu danych i implementacji sesji, zgód etycznych/organizacyjnych oraz autoryzacji właściciela. GO dla badania głównego dodatkowo wymaga raportu pilotażu, ustalonych limitów, liczebności, reguły modelu i zamrożonego protokołu. Aktualnie NO-GO dla obu. Brak fizycznych pomiarów i uczestników. Nie powtarzano analizy precyzji.

Manifest odbioru: SHA, data, konfiguracja, ścieżki dowodów i SHA-256, liczba prób/testów, pominięcia, wyniki latencji, odstępstwa, decyzja PASS/FAIL/UNAVAILABLE dla każdej bramki, osoba zatwierdzająca. Przechowywać poza publicznym repozytorium, jeśli zawiera dane chronione.

## 6. Reprodukcja programowa

Istniejący [qualification.py](qualification.py) sprawdza wszystkie 32 pary krawędzi osiągalnych stanów i mierzy czas Button.invoke → update_idletasks, łącznie z zapisem SQLite. Schemat 2 rejestruje znaczniki perf_counter_ns: invoke, początek callback, powrót z akwizycji po zatwierdzeniu SQLite, koniec konfiguracji widżetów oraz koniec idle flush. Pierwszy odcinek jest wyłącznie programowym wywołaniem, drugi obejmuje także replay i walidację, ostatni nie mierzy luminancji. Próg 50 ms dotyczy callback→idle. Walidacja wymaga dokładnego zbioru kluczy scenariusz/wariant/blok/krok i monotoniczności znaczników. Raport automatyczny stanowi część manifestu; parametry fizyczne oraz decyzja osoby zatwierdzającej pozostają do uzupełnienia. Uruchomienie na docelowym stanowisku:

```sh
python manuscripts/MSC-AAL-P02/protocol/qualification.py --benchmark --repeats 30 --warmup 5 --workdir /tmp --output /tmp/aal-qualification.json
```

Na stanowisku zastąpić /tmp prywatnym katalogiem na docelowym dysku. Raport zawiera surowe czasy, metadane środowiska i sumy źródeł. CI bazowego HEAD [#48247749315](https://github.com/MatPomGit/arc-neuro/actions/runs/48247749315) SUCCESS; szczegółowy wynik nowych testów i pomiarów stanowiska pozostaje do potwierdzenia. Progi przyjęto projektowo 13.12.2026; nie potwierdzają wykonania pomiaru ani kwalifikacji ST-06.

## 7. Techniczny mechanizm sesji (2026-12-14)

[session.py](session.py) łączy allocation_schedule, allocation, Trial i Acquisition z istniejącym Journal SQLite. Jedna baza na sesję techniczną; tabela session utrwala cały syntetyczny harmonogram, ziarno, indeks, slot, cztery okresy, limity 60/180 s i stan sesji. Raport zawsze zawiera cztery planowane próby, także not_started z record=null. Oceny 0–100 co 5 pkt lub null; przerwa co najmniej 30 s od zatwierdzenia oceny do kolejnego startu. Po zakończeniu rezygnacją lub awarią sesja nie jest wznawiana; odzyskanie wyłącznie po ustaniu procesu, z zachowaniem historii, braków i nieznanych czasów zgodnie z Journal.recover. Nie usuwać nieukończonych prób.

```sh
python -B -m unittest discover -s manuscripts/MSC-AAL-P02/tests -p test_session.py -v
python manuscripts/MSC-AAL-P02/protocol/session.py --technical --db /tmp/aal-session-demo.sqlite
python manuscripts/MSC-AAL-P02/protocol/session.py --technical --recover --db /tmp/aal-session-demo.sqlite
```

Odbiór lokalny: Python 3.13.5, SQLite 3.46.1, 8/8 testów PASS (wszystkie 8 slotów, 32 próby kompletne z brakami ocen, granica 29 999/30 000 ms, timeout, reset stanu, przerwanie przed próbą/w trakcie/przerwie, jawna awaria, błąd transakcji, dwa rzeczywiste przerwania procesu i idempotentne odzyskanie). Demonstracja CLI: cztery rekordy done, oceny 50/null/50/50, identyczny raport po odzyskaniu (cmp PASS). Lokalnie odtworzone moduły na podstawie HEAD 88c6eddc09692a7d8b81516c5755db2be92206bb, pełna zgodność Git blob: simulator f5405d4e3bbddb7747b51c3724588d45d2148758; interface 09c669e6619b153efc2e43fc9d1ea28c08dcfd51; acquisition eaeba0010613e4e0b72d69ba7e0b60fb83f9512f. Nowe bloby: session ec1c484bb54beee8dce7027127d61304b668be93; test_session 22ff48c40ea36e6d76c69116a73b93cb390573e3. Pełny checkout UNAVAILABLE (DNS), pełne CI osobno.

Mechanizm bez GUI, testy z wirtualnym zegarem i wyłącznie syntetycznymi akcjami/ocenami. Przerwa egzekwowana programowo, faktyczna długość przerwy nie jest zapisywana; brak pomiaru fizycznego czasu i testu utraty zasilania. To techniczny prototyp, nie system pomiaru uczestników: potrzebne połączenie z GUI, procedura treningu, ukrycie przydziału, zatwierdzenie schematu danych i identyfikacji sesji, języka skali oraz kwalifikacja ST-06 i zgody. Status NO-GO dla pilotażu i badania głównego bez zmian.

## 8. Integracja sesji z GUI (2026-12-14)

[Panel](interface.py) obsługuje opcjonalny [Session](session.py) bez powielania widżetów ani logiki Trial/Acquisition. W sesji cztery próby zgodnie z zapisanym przydziałem, przycisk następnej próby odblokowuje się po co najmniej 30 s od zatwierdzenia oceny. Oceny wyłącznie 0–100 co 5 pkt lub brak; nieprawidłowa ocena pozostaje do poprawienia. Przed startem akwizycji aktualizowane są instrukcja, stan widżetów i idle flush. Zamknięcie okna w trakcie próby, oceny lub przerwy kończy sesję, zachowując istniejące rekordy i status not_started dla pozostałych. Po błędzie zapisu panel blokuje dalsze działania; po zakończeniu procesu odzyskać bazę zamiast ponawiać ocenę.

```sh
python manuscripts/MSC-AAL-P02/protocol/session.py --technical --gui --db /tmp/aal-session-gui.sqlite
xvfb-run -a python -B -m unittest discover -s manuscripts/MSC-AAL-P02/tests -p test_session_gui.py -v
```

Odbiór lokalny: Python 3.13.5, SQLite 3.46.1, Tk 8.6, Xvfb; 6/6 nowych testów integracyjnych PASS, 0 pominiętych, 1,001 s. Testy: cztery próby i stała geometria S/A, wyróżnienie, granica 29 999/30 000 ms, oceny 49 odrzucone oraz 0/null zachowane, zamknięcie w trzech fazach, timeout i jawna awaria, wymuszony błąd transakcji i idempotentne odzyskanie. Moduły wejściowe z poprzedniego HEAD potwierdzone Git blob SHA. Lokalne bloby nowych wersji: interface b2f136aafb3d897f11bdf12182759977bffb8eb5, session b819aaef27509b736c15236f0e363c07990c6706, test_session_gui 3186e31362b0e7d61a7f7c9586bfcc6d00c7df4f. Poprzednie testy headless i LMM-01 nie były powtarzane. Pełny CI nowego HEAD i rewizji integracyjnej wymagany.

Wyłącznie syntetyczne zdarzenia i zegar testowy; czas rzeczywistej przerwy, latencja, fizyczna prezentacja i utrata zasilania niezweryfikowane. Wymagane nadal trening, ukrycie przydziału, kwalifikacja ST-06, zweryfikowany język skali, zatwierdzenie planu danych i zgody. NO-GO dla pomiarów uczestników pozostaje w mocy.
