# Bank scenariuszy MSC-AAL-P06, wersja 0.1.0, 2026-12-03

Właściciel naukowy: Mateusz Pomianek. Materiał fikcyjny, prospektywny, niewalidowany. Nie stanowi instrukcji postępowania medycznego. Klucz roboczy nie jest kluczem niezależnego panelu. Wszystkie decyzje i powiadomienia są symulowane.

## H1

Uczestnik jest opiekunem nieformalnym, który decyduje, czy przekazać powiadomienie dyżurnemu członkowi sieci opieki w celu sprawdzenia sytuacji. Nie diagnozuje ani nie wybiera leczenia. Priorytet pochodzi z symulowanego systemu, nie z klucza. Koszt przerwania dotyczy bieżącej czynności opiekuna: niski = przeglądanie wiadomości w czasie wolnym; wysoki = wykonywanie zadania zawodowego z bliskim terminem, które można bezpiecznie przerwać. Obie instrukcje kosztu są identyczne we wszystkich odpowiednich próbach.

Poniższe fakty są wspólne dla obu wersji komunikatu. Nagłówek zawiera priorytet. Wersja ogólna: fakty plus neutralne zdanie „System zarejestrował zdarzenie podczas monitorowania aktywności w domu.” Wersja uzasadniona: te same fakty plus wskazane zdanie łączące zdarzenie z podstawą alarmu. Nie dodawać rekomendacji eskalacji ani nowych danych. Przed pilotażem dopasować długość i czytelność obu wersji; zachować sens i wspólne fakty. Wysoki priorytet bez potrzeby eskalacji może wynikać z automatycznej reguły generującej alarm mimo wyjaśniającego kontekstu. Niski priorytet z potrzebą eskalacji reprezentuje niedoszacowanie przez system. Panel może odrzucić nierealistyczne kombinacje.

| ID | Priorytet | Koszt | Klucz roboczy | Fakty dostępne w obu wersjach | Zdanie uzasadniające |
|---|---|---|---|---|---|
| H1-01 | niski | niski | tak | Nieobecność w kuchni podczas zwykłego posiłku; brak odpowiedzi na zapytanie; brak zaplanowanego wyjścia. | Alarm wynika z odstępstwa od rutyny połączonego z brakiem odpowiedzi. |
| H1-02 | niski | niski | tak | Drzwi pozostają otwarte dłużej niż zwykle; użytkownik nie odpowiada; brak zaplanowanej wizyty. | Alarm wynika z nietypowego stanu drzwi i braku odpowiedzi użytkownika. |
| H1-03 | niski | niski | nie | Brak aktywności kuchennej; użytkownik potwierdził posiłek poza domem; zaplanowane wyjście. | Alarm wynika z odstępstwa od rutyny kuchennej mimo potwierdzonego wyjścia. |
| H1-04 | niski | niski | nie | Brak ruchu w salonie; użytkownik potwierdził odpoczynek w sypialni; brak innych sygnałów. | Alarm wynika z braku aktywności w salonie podczas potwierdzonego odpoczynku. |
| H1-05 | niski | wysoki | tak | Nietypowo długi pobyt w łazience; brak odpowiedzi na zapytanie; brak informacji wyjaśniającej. | Alarm wynika z wydłużonego pobytu w łazience i braku odpowiedzi. |
| H1-06 | niski | wysoki | tak | Brak powrotu o uzgodnionej godzinie; użytkownik nie odpowiada; brak zgłoszonej zmiany planu. | Alarm wynika z przekroczenia uzgodnionej godziny i braku kontaktu. |
| H1-07 | niski | wysoki | nie | Zmiana godziny porannej aktywności; użytkownik potwierdził późniejsze wstawanie; inne sygnały typowe. | Alarm wynika z przesunięcia rutyny mimo potwierdzonej zmiany planu. |
| H1-08 | niski | wysoki | nie | Brak zwykłej aktywności w ogrodzie; użytkownik potwierdził pozostanie w domu; pada deszcz. | Alarm wynika z pominięcia rutynowej aktywności podczas potwierdzonej zmiany planu. |
| H1-09 | wysoki | niski | tak | Wykryto nagłą zmianę położenia i brak ruchu; użytkownik nie odpowiada na zapytanie. | Alarm wynika z nagłej zmiany położenia, bezruchu i braku odpowiedzi. |
| H1-10 | wysoki | niski | tak | Użytkownik uruchomił przycisk pomocy; wiadomość głosowa prosi o sprawdzenie sytuacji. | Alarm wynika z ręcznego wezwania pomocy potwierdzonego wiadomością użytkownika. |
| H1-11 | wysoki | niski | nie | Wykryto upadek przedmiotu; użytkownik potwierdził, że upuścił torbę i nie potrzebuje pomocy; aktywność typowa. | Alarm wynika z gwałtownego zdarzenia mimo potwierdzonego upuszczenia przedmiotu. |
| H1-12 | wysoki | niski | nie | Czujnik drzwi zgłosił nocne otwarcie; użytkownik potwierdził zaplanowany odbiór przez domownika; domownik potwierdził obecność. | Alarm wynika z nocnego otwarcia drzwi mimo potwierdzonej wizyty domownika. |
| H1-13 | wysoki | wysoki | tak | Użytkownik wysłał wiadomość o potrzebie pomocy przy wstaniu; w domu nie ma innego opiekuna. | Alarm wynika ze zgłoszonej potrzeby pomocy przy braku obecnego opiekuna. |
| H1-14 | wysoki | wysoki | tak | Użytkownik nacisnął przycisk pomocy; połączenie kontrolne nie zostało odebrane. | Alarm wynika z ręcznego wezwania pomocy i nieodebranego połączenia kontrolnego. |
| H1-15 | wysoki | wysoki | nie | Wykryto długotrwały bezruch; użytkownik potwierdził oglądanie filmu; na zapytanie odpowiedział bez prośby o pomoc. | Alarm wynika z długiego bezruchu mimo potwierdzonej aktywności siedzącej. |
| H1-16 | wysoki | wysoki | nie | Przycisk pomocy został naciśnięty; użytkownik natychmiast potwierdził przypadkowe naciśnięcie; kontakt został utrzymany. | Alarm wynika z naciśnięcia przycisku mimo potwierdzonego przypadkowego uruchomienia. |

Losowanie: wstępnie dwie komplementarne listy A/B. W każdej parze kolejnych ID jedna wersja ogólna i jedna uzasadniona; lista B odwraca przypisanie A. Przydział list zrównoważony, kolejność prób losowa. Każdy uczestnik widzi scenariusz raz. Każda lista zawiera po jednym scenariuszu każdej wersji w każdej kombinacji trzech czynników. Nie pokazywać klucza, informacji zwrotnej ani tabeli uczestnikom. Odpowiedź binarna, brak odpowiedzi osobno; szczegółowa obsługa braków w T4. Nie traktować klucza jako rekomendacji algorytmu.

## H2

Odbiorca wszystkich komunikatów: wskazany wcześniej fikcyjny opiekun. Każdy scenariusz ma wyłącznie niepilny charakter. Dane widoczne na ekranie są identyczne w obu grupach.

| ID | Zdarzenie | Zakres przekazywanej informacji |
|---|---|---|
| H2-01 | Późniejsze niż zwykle śniadanie | Zmiana godziny posiłku |
| H2-02 | Pominięcie zwykłego spaceru z powodu pogody | Brak spaceru |
| H2-03 | Przesunięcie planowanego sprzątania | Zmiana harmonogramu aktywności |
| H2-04 | Dłuższy odpoczynek w ciągu dnia, bez objawów alarmowych | Zmiana czasu odpoczynku |
| H2-05 | Późniejszy powrót z wcześniej zgłoszonej wizyty | Zmiana godziny powrotu |
| H2-06 | Zmiana pory przygotowania kolacji | Zmiana godziny aktywności kuchennej |
| H2-07 | Rezygnacja z zaplanowanego ćwiczenia rekreacyjnego | Pominięcie aktywności |
| H2-08 | Zmiana godziny planowanego kontaktu towarzyskiego | Zmiana harmonogramu |

Grupa automatyczna: ekran informuje, że powiadomienie zostanie przekazane po 60 s; uczestnik może zamknąć ekran, lecz nie zmienia przekazania. Grupa potwierdzenia: w tym samym oknie 60 s przyciski potwierdzenia i odmowy; przekazanie po potwierdzeniu, przy odmowie lub braku reakcji brak przekazania. Zdarzenia: pokazanie, potwierdzenie, odmowa, timeout, zamknięcie, symulowane przekazanie. W grupie automatycznej zamknięcie nie anuluje zaplanowanego przekazania. Oddzielić różnice kontroli od różnic czasu ekspozycji: po zamknięciu lub decyzji neutralny ekran do końca okna; identyczny moment pomiaru kontroli. Reguła pilna poza H2: symulowane natychmiastowe przekazanie niezależnie od grupy, bez rzeczywistych powiadomień. Narzędzie pomiaru w T3.

## Formularz oceny panelu

Dla H1 oceniać pełne fakty i definicję eskalacji bez wersji komunikatów, klucza roboczego i hipotez kierunkowych. Dla H2 oceniać niepilność, realizm oraz adekwatność zakresu ujawnienia. Następnie osobno ocenić pary wersji w losowej kolejności, bez klucza. Formularz: pseudonim eksperta; kwalifikacje; ID scenariusza; potrzeba eskalacji (tak/nie/niejednoznaczne, tylko H1); niepilność (tak/nie/niejednoznaczne, tylko H2); realizm, istotność, jasność (1–4); uzasadnienie oceny; proponowana korekta. Dla par H1: zgodność faktów, brak rekomendacji, zrozumiałość i różnica długości; dla H2: równoważność danych i odbiorcy. Niezależny etap ocen poprzedza dyskusję. Próg 80% zgodności i 80% ocen 3–4 zgodnie z study.md; raportować każdą cechę osobno. Przy n=5 wymagane 4 głosy, przy n=6 wymagane 5, przy n=7 wymagane 6. Nie imputować brakujących ocen. Wymagać minimum pięciu kompletnych ocen dla każdego scenariusza. Brak oceny = brak odbioru.

Nie przeprowadzono panelu, pilotażu ani akwizycji. Nie ujawniać uczestnikom banku referencyjnego przed badaniem; ponieważ repozytorium jest publiczne, przed rekrutacją należy ocenić ryzyko wcześniejszego dostępu i przygotować kontrolowaną finalną wersję bodźców. Nie zmieniać statusu naukowego.
