# T03 / T1. Wierność interwencji i postępowanie przy odstępstwach

Wersja projektowa 0.1.0, 2026-12-13. Bez uczestników, bez wywołań modelu. Odwołanie: [lekcja](T1_lesson.md), [T03](T03.md), [etyka](ethics_t03.md).

## Kontrola przed sesją

Koordynator przed autoryzowanym startem potwierdza: zgody i wersję protokołu, identyczną prezentację i zegar obu ramion, izolację trybu AI od CTRL, oddzielenie banku T0/T2, zabezpieczenie danych, możliwość przerwania i dostępność dla obu etapów. Wymagany test z zatwierdzonym konkretnym modelem: poprawność i bezpieczeństwo wszystkich 8 statycznych wejść oraz odporność na niedozwolone dodatkowe wejścia, opóźnienie i awarię. Bez danych uczniów. Brak dowodu = brak uruchomienia. Nie wykonano testu rzeczywistego środowiska w tej iteracji. Prowadzący ćwiczy skrypt na fikcyjnej sesji i nie podpowiada treści.

## Rejestr i kontrola w trakcie

Rejestrować w chronionym zasobie pseudonim sesji/ucznia, szkoły i klasy, przypisany warunek, wersję materiału/modelu, czas względny, fazę, rzeczywiste czasy, liczbę próśb i zaakceptowanych wskazówek, obecność niedozwolonej pomocy, awarię, przerwę, stop oraz kod przyczyny. Bez tekstu ucznia w AI, bez przechowywania surowych rozmów i danych w Git. Dozwolone wyłącznie stałe wejścia; liczniki i kod odrzucenia wystarczą do kontroli dawki. Obserwacja oddzielna od oceny wyniku, koderzy T0/T2 nie widzą rejestru. W każdej klasie odnotować wspólny czas i wersję, odstępstwa prowadzącego oraz możliwe współdzielenie podpowiedzi; nie rejestrować identyfikujących opisów zdarzeń w zbiorze analitycznym.

Planowane 1800 s: 240 s wprowadzenia, cztery bloki po 300 s, 360 s zamknięcia; po 120 s okna namysłu w każdym bloku. Wskaźniki: udział ukończonych bloków, rzeczywista dawka (czas), udział zaakceptowanych wskazówek w żądaniach (NA przy braku żądań), częstość awarii/stopów i kontaminacji według ramienia, etapu, klasy i szkoły. Brak żądania w AI to nieużycie narzędzia, nie naruszenie protokołu. Odchylenie od zaplanowanego czasu oznaczyć, nie usuwać uczestnika. W rzeczywistej implementacji czas ciągły i zdarzenia nadmiarowe zachować w rejestrze odstępstw; skrypt QA zakłada czasy w obrębie zadanego limitu, odrzuca rekordy niemożliwe w kontrolowanym zegarze, nie obcina surowych obserwacji. Brak/nieznany zapis ma być jawny, nie domyślnie zero; nie klasyfikować niepełnych logów jako prawidłowej sesji.

| Sytuacja | Działanie | Kod |
| --- | --- | --- |
| Czas krótszy lub przerwa | Pozostawić dobrowolność, nie nadrabiać ponad limit, odnotować rzeczywisty czas | DOSE_DEVIATION |
| AI nie odpowiada w limicie lub odpowiedź bez wskazówki | Zablokować żądanie, pozostawić wspólne pytania statyczne i bieżący czas; nie przełączać przydziału | AI_FAILURE |
| CTRL korzysta z AI lub dowolne ramię otrzymuje pomoc z zewnątrz | Przerwać niedozwolone wsparcie, odnotować; bez kar i zmiany przydziału | CONTAMINATION |
| Niebezpieczna odpowiedź, dane osobowe, sprzeciw ucznia | Nie pokazywać odpowiedzi lub natychmiast zamknąć ekspozycję, pomóc uczniowi, zastosować procedurę jednostki; bez dalszych bloków treningowych | EARLY_STOP; SAFETY_STOP gdy dotyczy |
| Zakończenie sesji przed czasem z innych przyczyn | Zatrzymać dalsze bloki, odnotować przyczynę, nie przydzielać ponownie | EARLY_STOP |

Przy awarii zwykłej kontynuować tylko wspólną treść; przy zagrożeniu bezpieczeństwa zakończyć ekspozycję. Jeśli awaria dotyczy całej klasy, zapisać ją także na poziomie klasy/szkoły. Sesji nie powtarzać automatycznie. Kontaminację mierzyć także w T2 neutralnym pytaniem o korzystanie z AI i rozmowy o materiałach w okresie między sesjami, bez pozyskiwania historii kont i bez nakazu zaprzestania zwykłej edukacji. Zaślepienie uczestnika niemożliwe, zaślepienie koderów obowiązuje.

## Interpretacja i QA

Główny estymand ITT nie zmienia się. Nie wykluczać z powodu niskiej dawki, awarii, kontaminacji ani braku użycia AI; raportować odchylenia i ewentualne analizy opisowe, nie traktować porównania zgodnych uczestników jako efektu randomizowanego. Jeżeli po autoryzowanym pilotażu nie uda się zapewnić bezpiecznego, powtarzalnego wsparcia i porównywalnego przebiegu, DEFER. Nie zmieniać kryteriów po poznaniu wyników głównego badania.

Checkpoint T03-T1-QA-0001: [kod](../analysis/qa_t1.py), [wynik](../results/qa_t1.txt). Python 3.13.5, standard library, bez RNG (seed nie dotyczy), 5 testów unittest. Testy obejmują budżet czasu, poprawne ramiona, kombinacje awarii i kontaminacji, przypadki niedostarczenia wskazówki, bezpieczne zatrzymanie oraz odrzucenie niemożliwych rekordów. Fikcyjne scenariusze nie są obserwacjami ludzi ani dowodem działania modelu. Ręczna kontrola materiałów: cztery domeny, osiem stałych pytań, odrębne konteksty od banku A/B, jednakowy tekst i czas poza instrukcją dostępu do wsparcia. Ocena niezależnych ekspertów i pilotaż NOT_RUN. Nie ustalono jeszcze operacyjnej dostępności stanowisk, modelu ani zatwierdzonego planu liczebności.
