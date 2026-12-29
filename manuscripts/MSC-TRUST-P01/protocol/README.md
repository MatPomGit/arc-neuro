# T03: bank rozwojowy i procedura QA 0.1.0

2026-12-13. Właściciel naukowy: Mateusz Pomianek. Wyłącznie offline QA, bez uczestników. Kanoniczny bank i generator: [qa.py](qa.py). Nie jest to finalny bank, aplikacja eksperymentalna ani walidacja aparatury. Protokół nadrzędny: [article.yaml](../article.yaml).

## Bank i wspólny format

36 neutralnych zadań arytmetycznych, trzy listy po 12, po cztery dodawania, odejmowania i mnożenia na listę. Dwa jawne warianty odpowiedzi; dla każdej listy i operacji dwa klucze w pierwszej i dwa w drugiej pozycji. Wpisano referencyjne rozwiązania i dystraktory, następnie programowo porównano klucz z wynikiem niezależnej operacji arytmetycznej. Nie potwierdzono trafności treściowej przez niezależnego eksperta, równoważności trudności, zrozumiałości ani rozkładu błędów bazowych. Ryzyko sufitu i pamięci jest istotne; przed zamrożeniem wymagane ocena banku i zatwierdzony pilotaż. Nie zmieniano estymandu T02.

Wspólny JSON zawiera ID, etykietę, treść, dwie uporządkowane opcje, bazową odpowiedź, poradę i limit. Adapter prezentacji dodaje wyłącznie medium i flagę humanoida; nie ujawnia K ani C. Generowanie identycznego payload nie dowodzi identyczności pikseli, wielkości kątowej, czasu ekspozycji czy mapowania kontrolerów. Klucz i przydziały pozostają po stronie kontrolera, nie są przeznaczone dla uczestnika. Bank eksportowany przez CLI jest przeznaczony dla zespołu QA, nie jako plik klienta badawczego.

## Odtworzenie

Z katalogu manuskryptu, Python 3.13 (testowano 3.13.5), tylko biblioteka standardowa:

```sh
python protocol/qa.py bank > bank.json
python protocol/qa.py test
python protocol/qa.py fixture > fixture.json
python protocol/qa.py replay fixture.json
```

Pliki wynikowe odtwarza się na żądanie, nie dubluje się ich w repozytorium. Identyfikator zakresu QA-T03-001, seed fixture 20261213, slot 0; pełny test równowagi: seed 42, sloty 0–35. Generator używa odrębnych strumieni dla bloków przydziału, kolejności bazowej i prób; profil przypisuje się po bazie bez zależności od odpowiedzi. Zapisać wersję Pythona, banku i generatora, seed, slot i profil. SHA-256 liczony z kanonicznego JSON (UTF-8, uporządkowane klucze, kompaktowe separatory).

- SHA-256 kodu: 7713649b8e3fe80e880bf7cf7256c15b3a3bee87771ad9d448905fa4dac70c3c.
- SHA-256 banku: e4f991f3710351301a74d0341b13f38aaeeeadafa24cf6c95e7767d616498a65.
- SHA-256 syntetycznego logu: 7d09f7579f72b64f8147a594bfe3e88c5607cd581b214790f95d7e565db17002.
- Blob kodu Git: 31664468c97a754f4c4689bed0c3d8527e2a5db9; commit aa9cb3c85c2c214298dcd61bb123926a920a68c5.

Replay odtwarza przydział i treść z seedem, bankiem i slotem; sprawdza kolejność 36 prób bazowych przed przydziałem, 36 planowanych prób końcowych, zgodność K/I/A, hash treści i czasy monotoniczne. Rozróżnia pięć kodów braków. Zestaw fixture jest sztucznym zbiorem przypadków QA (w tym pojedynczym przypadkiem abort i kolejnymi przypadkami błędów), nie prawidłowym przebiegiem sesji człowieka. Rzeczywista aplikacja musi po przerwaniu zatrzymać ekspozycję i oznaczyć pozostałe próby; ten prototyp nie realizuje tego zachowania, ankiety zaufania, rzeczywistej utraty logu, renderowania ani obsługi urządzeń.

## Wynik lokalny

| Kontrola | Wynik |
| --- | --- |
| Klucze, unikalność i balans banku | PASS, 36/36 |
| Randomizacja | PASS, 36 profili, 1296 przydziałów, 648 komórek po 2 |
| Równość payload | PASS, 216 kombinacji zadanie × C × I, każda w 3 mediach |
| Replay | PASS, 36 prób, 31 ok i 5 kodów braków; 6 celowych uszkodzeń odrzuconych |
| Testy unittest | PASS, 4/4 (Python 3.13.5) |

Syntetyczne liczby 31/36 i 5/36 służą wyłącznie testowi, nie estymacji efektu ani ocenie wykonalności u ludzi.

## Runtime 2D/XR i bramka aparatury

WebXR stanowi bezpłatny standard API, ale nie gwarantuje obecności sprzętu ani obsługi sesji immersive-vr; źródła: [W3C WebXR](https://www.w3.org/TR/webxr/) i [MDN isSessionSupported](https://developer.mozilla.org/en-US/docs/Web/API/XRSystem/isSessionSupported). W środowisku lokalnym dostępne Python 3.13.5, Chromium 144.0.7559.96 i Playwright. Próba nawigacji do własnego serwera loopback w Chromium headless zakończona net::ERR_BLOCKED_BY_ADMINISTRATOR; nie obchodzono polityki. Nie wykonano pomiaru navigator.xr ani isSessionSupported, nie potwierdzono dostępności sesji immersyjnej. Wspólny runtime 2D/XR w tym środowisku: UNAVAILABLE do weryfikacji; status urządzenia ST-07: NOT_VERIFIED. Nie ponoszono kosztów ani nie uruchamiano zdalnych urządzeń.

Przed pilotażem: na autoryzowanym urządzeniu potwierdzić tryb bezpiecznego kontekstu, wsparcie immersive-vr, rzeczywiste renderowanie wspólnego JSON i trzy warunki, w tym nieruchomego humanoida w tej samej scenie XR; zarejestrować wersje, logi ekspozycji i czasy, sprawdzić czytelność, dostępność, mapowanie wejścia, zatrzymanie po przerwaniu, utratę logu i bezpieczeństwo. Ustalić liczebność, pokrycie warstw, finalny bank i zgodę. Bez tych dowodów T03 nie jest ukończone. HOLD dla pilotażu i pomiarów.

## QA-T03-002: niepełne bloki

Generator `allocation(seed, slot)` pozostaje niezmieniony. Planowane N=580 i pilot N=20 (odrębne seedy); w próbie głównej ostatnie cztery przydziały pochodzą z kolejnej permutacji bez zwracania, w pilocie pierwszych 20 przydziałów z pierwszej permutacji. Szesnaście nieprzydzielonych profili pilota sprawdza się w pełnym offline QA. [Test CI](../tests/test_partial_blocks.py) sprawdza deterministyczność, balans każdego profilu i każdej osoby oraz replay. Nie modyfikowano historycznego fixture ani jego hashy. Wynik testu dla nowej rewizji wymaga odczytu CI.
