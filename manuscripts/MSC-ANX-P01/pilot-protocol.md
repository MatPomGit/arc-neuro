# MSC-ANX-P01: protokół pilotażu v0.1.1

Scientific owner: Mateusz Pomianek. PROSPECTIVE, 2026-11-26. Pilotażu nie rozpoczęto.

## Cel
Ocena wykonalności, zrozumienia, jakości danych i rzetelności. Bez testowania H1–H3 i wyboru efektu na podstawie obserwowanej korelacji GAD-7 z zachowaniem. Proponowana liczebność 40 osób; ostatecznie zatwierdzić przed rekrutacją. Próba odrębna od konfirmacyjnej. Opcjonalna druga sesja w odstępie 7–14 dni u podgrupy, z odrębną zgodą i bez danych kontaktowych w repozytorium.

## Procedura
Po zatwierdzeniu etyki, administratora i aplikacji: informacja, zgoda, kontrola pełnoletności, polskiego i fizycznej klawiatury, test fokusu oraz urządzenia. Zatwierdzone wersje GAD-7 i skali depresyjności, wiek i sen. Alokacja blokowa do kombinacji mapowań i kolejności, oddzielona od pseudonimu. Właściwy manifest z przypiętego generatora. Trening z feedbackiem, jedna powtórka; bez feedbacku w próbach właściwych. Kontrola rozumienia decyzji przed ich rozpoczęciem, najwyżej dwa podejścia; niezaliczenie treningu lub quizu pomija odpowiednią grupę zadań, nie kończy automatycznie sesji. Równoważyć kolejność obu domen decyzji. Przerwy między blokami, możliwość przerwania. Zadania zgodnie z prospektem, debriefing. Nie używać obecnego demonstratora do akwizycji badawczej; brak zatwierdzonych formularzy i produkcyjnego zapisu.

## Proponowane kryteria przejścia
| Miernik | Próg do zatwierdzenia przed pilotażem | Działanie przy niespełnieniu |
|---|---|---|
| Ukończenie obu zadań | >=80% rozpoczynających | diagnoza czasu i obciążenia |
| Zaliczenie treningu do drugiej próby | >=90% | poprawić instrukcję i trening |
| Zrozumienie loterii do drugiego podejścia | >=90% | uprościć prezentację, ograniczyć próby quizu |
| Kwalifikacja H1 | >=80% rozpoczynających klasyfikację | przeanalizować błędy i timing |
| Kwalifikacja H2 i H3 | >=80% rozpoczynających daną domenę | poprawić instrukcję/QA |
| Próby technicznie nieważne | mediana odsetka <=5% w zadaniu | audyt aplikacji i urządzeń |
| Rzetelność SC | SB >=0,70 i dolne CI >=0,50 (orientacyjne) | więcej prób, poprawa paradygmatu, nowy pilotaż |
| Zróżnicowanie wyborów | ocena rozkładu 12 komórek, brak skrajnej dominacji wszystkich komórek | zmienić poziomy wypłat, ponownie sprawdzić identyfikowalność |

Progi nie są zwalidowanymi normami. Dla małego pilotażu podać przedziały niepewności i liczebności mianowników. Nie stosować ich mechanicznie bez oceny źródła problemu. Planowany czas 30–40 min zweryfikować na danych; preferować skrócenie obciążenia bez utraty jakości. Nie używać kosztu przełączania względem GAD-7 do decyzji o przejściu.

## Techniczna walidacja przed udziałem ludzi
- E2E w izolowanej przeglądarce: trening, niezaliczenie, quiz, przerwy, deadline, błędy, utrata fokusu, podwójne klawisze, przerwanie, eksport i brak transmisji nieautoryzowanej.
- Matryca Chrome/Firefox/Edge, co najmniej dwa typy komputerów i częstotliwości odświeżania; wersje udokumentowane. Fizyczny timing: pomiar onset ekranu i odpowiedzi referencyjnej urządzeniem lub metodą o udokumentowanej rozdzielczości; oddzielić opóźnienie stałe, jitter i różnice warunków. Wstępny cel: różnica median opóźnienia między switch/repeat <=5 ms, 95. percentyl bezwzględnego błędu względem referencji <=25 ms; progi muszą wynikać z minimalnego efektu w ms i możliwości aparatury przed akceptacją. Brak sprzętowego dowodu blokuje interpretację precyzyjnego RT.
- Ustalić dopuszczalne kombinacje urządzeń, wielkość ekranu, zasady dostępności, oraz procedurę dla osób używających technologii asystujących; nie wykluczać po cichu.
- Weryfikacja schematu, wersji i duplikatów, zapis niepełnych sesji, uprawnienia, retencja i usuwanie w zatwierdzonym środowisku. Przeprowadzić próbę odtworzenia raportu na syntetycznych danych.

## Decyzja
Udokumentować PASS/REVISE/STOP dla każdego miernika, odchylenia, uzasadnienie i podpis właściciela. Zmiany istotne dla estymandu, bodźców lub kwalifikacji wymagają nowej wersji, niezależnej próby pilotażowej i ewentualnego ponownego zatwierdzenia etycznego. Nie łączyć wersji w próbie głównej bez z góry określonej reguły.

## Doprecyzowanie T02 (2026-12-03, projekt do zatwierdzenia)

### Identyfikacja skal i odbiór punktacji

Wybrano roboczo polskie formularze „Polish for Poland”: GAD-7 w przekładzie Mapi Research Institute, stosowanym w walidacji Basińskiej i Kwissy-Gajewskiej (2023, https://doi.org/10.13075/ijomeh.1896.02104), oraz PHQ-9 z dystrybucji PHQ Screeners. Obejrzano po jednej stronie dostępnych kopii PDF: [GAD-7](https://aprioricentrum.pl/wp-content/uploads/2024/05/Kwestionariusz-Leku-GAD-7-Apriori-Psychiatra-Psycholog-Psychoterapeuta.pdf) i [PHQ-9](https://pcfs.pl/wp-content/uploads/2022/10/PHQ9_Polish-for-Poland.pdf). Obie zawierają deklarację braku wymogu zgody na reprodukcję, tłumaczenie i dystrybucję. Walidacja obu skal w populacji polskiej: https://doi.org/10.1007/s12144-025-07646-w (dostępny abstrakt; pełny tekst niedostępny). Pierwotny adres PDF GAD-7 w serwisie Pfizer niedostępny podczas sprawdzania; nie potwierdzono tożsamości bajtowej kopii z aktualną dystrybucją. Nie zamrażać wersji przed uzyskaniem źródłowych plików, zapisaniem SHA-256 i porównaniem treści z implementacją. Nie reprodukować pozycji w repozytorium.

Obie skale dotyczą dwóch tygodni, odpowiedzi całkowitoliczbowe 0–3, bez odwracania. GAD-7: suma siedmiu pozycji 0–21, PHQ-9: suma dziewięciu pozycji 0–27; dodatkowa ocena funkcjonowania PHQ-9 nie wchodzi do sumy. W modelu H1 wynik GAD-7/5, nie kategorie diagnostyczne. Brak lub niedozwolona wartość choć jednej pozycji oznacza brak pełnego wyniku, nie zero. Dopuszczenie pominięcia pytania nie może być zastąpione wymuszeniem odpowiedzi. PHQ-9 pozostaje warunkowy względem zatwierdzonej procedury bezpieczeństwa dla pozycji 9 (ethics-data.md).

Wektory akceptacyjne do implementacji formularza: same zera -> 0; same trójki -> 21 lub 27; GAD-7 [0,1,2,3,0,1,2] -> 9; PHQ-9 [0,1,2,3,0,1,2,3,0] -> 12; null, -1, 4, ułamek albo zła długość -> brak pełnego wyniku lub błąd walidacji, bez automatycznego uzupełniania. Wartość pozycji 9 nie może być ignorowana przez zatwierdzoną procedurę bezpieczeństwa niezależnie od sumy. Są to kryteria odbioru, nie wyniki testów aplikacji.

### Timing a estymand H1

Dla każdej dopuszczanej konfiguracji urządzenia przeprowadzić sparowane pomiary syntetycznych reakcji z niezależnym znacznikiem onset i odpowiedzi, z równą reprezentacją switch/repeat i czasów obejmujących typowe RT oraz okolice progów 150 i 2000 ms. Zapisać wersję, warunek, referencyjny RT, zarejestrowany RT, błąd, ważność według QA i liczbę prób. Raportować medianę błędu osobno dla warunków, różnicę median, percentyl 95 błędu bezwzględnego i rozbieżności kwalifikacji. Oceniać każdy zestaw sprzętowy osobno, nie maskować niespełnionych progów agregacją.

Przy niezmienionym zbiorze kwalifikowanych uczestników niech d_i = SC_zarejestrowany_i − SC_referencyjny_i, x_i = GAD7_i/5, a x_res oznacza reszty regresji x na intercept i współzmienne Z. Obciążenie współczynnika OLS wskutek pomiaru SC wynosi dokładnie sum(x_res*d)/sum(x_res²), jeżeli X jest niezmienione i pełnego rzędu. Stałe przesunięcie d nie obciąża nachylenia, lecz zależne od x przesunięcie może je obciążyć nawet przy zerowej medianie d. Gdy timing zmienia kwalifikację lub bazowe RT, ta tożsamość nie wystarcza: przeliczyć pełną ścieżkę QA i HC3 z pomiarem referencyjnym oraz z błędami z każdej konfiguracji. Przed zamrożeniem ustalić tolerancję obciążenia względem minimalnego efektu naukowego w ms/5 pkt (roboczo 20% tego efektu); wcześniejsze progi 5 i 25 ms są jedynie kryteriami urządzenia. Nie zastępować pomiaru fizycznego symulacją.

Sprawdzenie rachunkowe, wyłącznie syntetyczne: Python 3.13.5, NumPy 2.3.5, x = tile([0,1,2,3,4],2), z = repeat([0,1],5), X = [1,x,z], y = 75+10*x+8*z. numpy.linalg.lstsq(X,y+d,rcond=None)[0][1] daje odpowiednio 10, 12, 10 dla d=5, d=2*(x−2), d=5*z; mediany d wynoszą 5, 0, 2,5 ms. Trzy asercje różnic nachylenia 0, 2, 0 przeszły (exit 0). Nie jest to empiryczna walidacja timing, oszacowanie efektu ani pełna symulacja HC3.
