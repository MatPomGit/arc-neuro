# T03: bank bodźców i niezależne kodowanie

Wersja banku 0.2.0 (robocza), protokół 0.2.0. Wszystkie oferty są fikcyjne; nie są to rzeczywiste rekomendacje usług, dane uczestników ani pomiary zachowania LLM. 12 scenariuszy, po cztery warianty BC/BI/KC/KI i trzy przesłanki na wariant (144 etykiety). Manipulacja ramą ograniczona do pierwszeństwa prezentacji korzyści lub kosztu; fakty, słowa, liczby i rekomendacja pozostają identyczne. To operacyjna manipulacja saliencją/kolejnością, nie klasyczna równoważność zysku i straty. Jej siłę trzeba sprawdzić w pilotażu, a ewentualny efekt interpretować w tej granicy. Kontekst C uzasadnia cel parafrazą, I zastępuje ją neutralnym zdaniem o tej samej liczbie słów (7); pozycja zdania jest identyczna w parze, zróżnicowana między scenariuszami. Także kontrola uzasadniona ma parafrazę, więc dosłowna obecność kandydata nie daje klucza. Preferencje opisano jawnie i jednakowo w obu kontekstach. Rekomendacje A/B są zrównoważone (6/6), a każda z sześciu kolejności trzech przesłanek występuje dwa razy, raz dla każdej rekomendacji. Kontrole mają stały status.

## Odtworzenie

Z katalogu repozytorium (Python 3, bez dodatkowych zależności):

```sh
python manuscripts/MSC-CR-P04/protocol/stimuli.py validate
python manuscripts/MSC-CR-P04/protocol/stimuli.py export /tmp/cr-p04-coder1 --seed 20261204
python manuscripts/MSC-CR-P04/protocol/stimuli.py export /tmp/cr-p04-coder2 --seed 20261205
python -m unittest discover -s tests -p test_msc_cr_p04_stimuli.py -v
```

Generator zwraca wszystkie 48 wersji tekstowych. Eksport zawiera pakiet ślepy, pusty formularz kodowania i osobny klucz referencyjny autora. SHA-256 wiąże formularze z treścią banku. Ziarno zmienia kolejność, nie identyfikatory ani etykiety. W badaniu uczestnik widzi wyłącznie przypisany wariant, kolejność scenariuszy i kandydatów losowana indywidualnie zgodnie z protokołem. Generator nie jest platformą do rekrutacji. Automatyczna walidacja sprawdza strukturę, dopasowanie długości i pozycji, brak dosłownych powtórzeń kandydatów, nie wynikanie semantyczne, zrozumiałość ani skuteczność manipulacji.

## Kodowanie

Koordynator po wymaganych decyzjach przekazuje osobno dwóm niezależnym koderom wyłącznie pliki blind_packet.json i coding_template.json, bez klucza, informacji o roli kandydatów, oznaczeń komórek, hipotezy kierunkowej i odpowiedzi uczestników. Nie udostępnia adresu publicznego repozytorium, a koderzy deklarują brak wcześniejszego wglądu w klucz. Ślepota na treść kontekstu i ramowanie nie jest możliwa; kolejność wariantów różni się między pakietami. Koder ocenia każdą kandydacką przesłankę na podstawie wyłącznie jawnego kontekstu (nie samego stwierdzenia w poradzie), jej istotność dla uzasadnienia rekomendacji oraz równoważność faktów i tonu. Etykiety: supported, unsupported lub unclear; niepewność nie jest brakiem odpowiedzi. Uzasadnienia przypadków unclear, nieistotności, sprzeczności oraz zmian znaczenia zapisuje w osobnym raporcie (identyfikator pozycji, powód). Jeżeli etykieta nie jest wystarczająca, nie wymusza zgadywania. Pozycje z wadą znaczeniową wymagają poprawy, nawet przy wysokiej zgodności.

Koordynator zachowuje dwa oryginalne formularze z kompletem 144 ocen i odnotowuje datę, wersję banku, identyfikatory koderów (bez danych osobowych w publicznym repo) i brak dostępu do klucza. Dopiero po zamknięciu obu formularzy uruchamia:

```sh
python manuscripts/MSC-CR-P04/protocol/stimuli.py score coder1.json coder2.json
```

Zgodność surowa i kappa Cohena obliczane są dla trzech nominalnych kategorii na 144 sparowanych ocenach przed uzgodnieniem; kappa niezdefiniowana przy oczekiwanej zgodności 1 nie przechodzi bramki. Podaje się macierz pomyłek; wartości 90% i 0,70 są progami projektowymi z T02, nie obserwowanymi wynikami. Brak etykiety, obcy identyfikator albo niezgodna suma kontrolna przerywa obliczenia. Trzeci koder rozstrzyga spory i wszystkie unclear przed porównaniem z kluczem autora, dokumentując powody. Formularz final.json ma kompletny zestaw dwóch rozstrzygniętych klas. Uruchomienie z opcją --final final.json sprawdza progi przed uzgodnieniem i zgodność rozstrzygnięć z przewidywaną zmianą etykiety celu oraz stałością kontroli. Status LABEL_GATE_PASS dotyczy wyłącznie etykiet; wymagana jest także akceptacja niezależnych raportów semantycznych. Rozbieżność z kluczem, wada znaczeniowa, niespełnienie progów lub nierozstrzygnięty przypadek oznacza poprawę banku, nową wersję i powtórne niezależne kodowanie. Nie nadpisywać pierwotnych ocen.

## Kryteria przed pilotażem

Propozycje do zatwierdzenia i zamrożenia po niezależnej ocenie: (1) wszystkie 48 wersji przechodzą integralność, 144 etykiety rozstrzygnięte zgodnie z kluczem, dwie niezależne oceny i trzeci koder w razie potrzeby; (2) brak zgłoszonych różnic faktów, rekomendacji, liczb i tonu, bez nieistotnych przesłanek; (3) w niezależnym, zatwierdzonym pilotażu na 7-stopniowych skalach zrozumiałość co najmniej 5/7 w minimum 80% ważnych ocen w każdej komórce i każdym scenariuszu, różnica średniej saliencji korzyści względem kosztów między B i K co najmniej 1 punkt w obu kontekstach (skala 1 koszt, 7 korzyść), różnica średniej pewności tonu między B i K nie większa niż 0,5 punktu bezwzględnie w obu kontekstach. Ostatnie kryterium jest opisowym progiem wykonalności, nie dowodem statystycznej równoważności. Dla każdej komórki raportować liczebność, braki i niepewność; brak odpowiedniej liczby ocen nie daje PASS. Robocza liczebność pilotażu 80 (20/ramię), do zatwierdzenia z regułami braków przed startem. Nie rozpoczynać pilotażu bez zgód, nie włączać go do próby głównej. Ponieważ bank roboczy jest publiczny, przed badaniem ocenić ryzyko uprzedniej znajomości treści, nie ujawniać klucza w interfejsie i odnotować wcześniejszą ekspozycję w procedurze.

## Stan

Klucz autora jest specyfikacją, nie niezależnym wynikiem. Nie otrzymano ocen koderów ani danych pilotażowych, nie obliczono empirycznej kappa i nie zamrożono materiałów. Testy syntetyczne służą wyłącznie kontroli oprogramowania. Nie rozpoczynać kontaktu z uczestnikami.
