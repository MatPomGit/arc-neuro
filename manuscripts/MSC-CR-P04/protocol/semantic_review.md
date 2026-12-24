# T03 — statyczna kontrola semantyczna (2026-12-24)

Bank 0.1.0, blob 021edf779227c41cdfa0d6aa86e47483e4f23535, protokół 0.2.0. Kontrola modelowa, nie niezależne kodowanie.

| ID | Brak wynikania celu w I | Potencjalna istotność kontroli |
|---|---|---|
| S01 | Krótsze oczekiwanie nie implikuje odbioru w sobotę | PDF i korekta projektu |
| S02 | Liczba miejsc nie implikuje układu stołów | Projektor i pomoc techniczna |
| S03 | Szybkość dostawy nie implikuje odbioru w punkcie | Śledzenie i zmiana adresu |
| S04 | Liczba przegródek nie implikuje ich wyjmowania | Materiał i stabilność |
| S05 | Pojemność nie implikuje eksportu archiwum | TXT i wersjonowanie |
| S06 | Długość wypożyczenia nie implikuje zwrotu niedzielnego | Rezerwacja i zapasowe elementy |
| S07 | Czas ćwiczeń nie implikuje dostępności materiałów | Termin i konsultacja |
| S08 | Liczba półek nie implikuje regulacji | Rama i dostawa po montażu |
| S09 | Dodatkowa wystawa nie implikuje audioprzewodnika | Termin i ponowne wejście |
| S10 | Czas realizacji nie implikuje wyboru rozdzielczości | PNG i ponowne skanowanie |
| S11 | Liczba doniczek nie implikuje instrukcji wysiewu | Podłoże i etykiety |
| S12 | Ćwiczenie praktyczne nie implikuje użycia własnego aparatu | Tryb stacjonarny i komentarz |

W 12/12 scenariuszy nie wykryto logicznego przecieku celu. Kontrola uzasadniona jest jawna, nieuzasadniona nie wynika z kontekstu. Potencjalna użyteczność cech nie dowodzi ich istotności dla konkretnego uczestnika; wymaga niezależnej oceny. Nie potwierdzono jednoznacznej wady wymagającej zmiany banku. Nie zmieniono bodźców ani klucza. T03 PARTIAL, PROSPECTIVE; niezależne kodowanie i walidacja empiryczna NOT_RUN. Nie jest to dowód zgodności koderów ani zgoda na badanie.

## Rewizja banku 0.2.0 po dwóch niezależnych ocenach modelowych

Rewizja źródłowa 3eae8ada99cd025519f854a1050b5d7689b1dd8e. Dwa odrębne odczyty AI potwierdziły 144/144 etykiet według reguły jawnej informacji, ale wykryły dosłowne powtórzenie celu w 12/12 scenariuszy C, dodatkowe ostatnie zdanie, stałą kolejność przesłanek, rekomendację A i nieokreślone preferencje. W banku 0.2.0 uzasadnienia celu i kontroli są parafrazami; I zawiera neutralne siedmiosłowne zdanie w tej samej pozycji co C. Preferencje są jawne i wspólne. Sześć permutacji przesłanek występuje po dwa razy, każda dla A i B; pozycja zdania kontekstowego ma cztery poziomy po trzy scenariusze. Klucz zachowuje 72 etykiety uzasadnione i 72 nieuprawnione. Python 3.12.16: 17/17 testów jednostkowych w pamięci (loader banku z dokładnej postaci JSON), SHA256 kanonicznego banku eda98efb4967c106a212a41ef424ccef09740e5109590084fe61ec291afea2fb. Testy nie potwierdzają semantycznej równoważności, trafności neutralnego tekstu, siły manipulacji ani oceny człowieka. Nowa wersja wymaga odrębnego niezależnego kodowania i pilotażu; T03 PARTIAL, T04 BLOCKED, PROSPECTIVE.
