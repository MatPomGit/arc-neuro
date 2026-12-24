# Protokół kandydacki ROI — T01

Status: projekt techniczny, bez kwalifikacji sprzętu, zgody badawczej i wyników empirycznych.

## Odrębność
P01 (study.md): błąd punktowy i powtarzalność. P02 (study.md): różnica ryzyka selekcji przy pokryciu 70%. P03: makro-F1 decyzji o regionie, abstencje i błędne przełączenia. Współdzielenie estymatora nie oznacza tożsamości estymandów.

## Geometria syntetyczna
D=[0,1]², R1=[0.1,0.4)×[0.1,0.4), R2=[0.6,0.9)×[0.1,0.4), R3=[0.1,0.4)×[0.6,0.9), R4=[0.6,0.9)×[0.6,0.9), R0=D minus suma R1–R4. K=5. Współrzędne poza D lub niefinitywne: brak referencji albo abstencja predykcji, zależnie od toru. Tło jest klasą, nie abstencją. Geometria dotyczy benchmarku, nie zatwierdzonej gry.

## Referencja
Niezależny skalibrowany tor pomiaru spojrzenia, wspólna przestrzeń ekranu i synchronizacja. Cel bodźca i dotyk nie są prawdziwą etykietą spojrzenia. Kandydacki warunek stabilności etykiety: m(r)>u_s+v_max*u_t, gdzie m to odległość od granicy, u_s i u_t to granice niepewności przestrzennej i czasowej, v_max to ograniczenie prędkości w odpowiednim oknie. Warunek wystarczający przy spełnieniu założeń; parametry wymagają kwalifikacji. Raportować niejednoznaczność oddzielnie i analizować wrażliwość na etykiety graniczne, bez selekcji na podstawie predykcji.

## Literatura
Krafka et al. (2016), Zhang et al. (2015) i Guo et al. (2017): źródła już wskazane w main.tex, odpowiednio estymacja mobilna, zmienność warunków i kalibracja pewności. Nie dowodzą trafności ROI w P03. Macierz źródeł poniżej rozlicza zasadność naukową.

## Decyzja
Warunkowe GO dla przygotowania technicznego i syntetycznych testów, nie dla pomiarów. T01 pozostaje NOT_VERIFIED do rozliczenia wykonalności referencji. T02 wymaga formalnego T01 GO zgodnie z ROADMAP.md.

## Macierz źródeł (2026-12-24)

| Źródło | Dowód i ograniczenie | Implikacja |
|---|---|---|
| [Krafka et al. 2016](https://www.cv-foundation.org/openaccess/content_cvpr_2016/html/Krafka_Eye_Tracking_for_CVPR_2016_paper.html) | Abstrakt CVPR: mobilna estymacja punktowa, nie wynik ROI | Podstawa techniczna |
| [Zhang et al. 2015](https://arxiv.org/abs/1504.02863) | Abstrakt: zmienność wyglądu i oświetlenia, dane laptopowe | Motywacja H1, nie dowód efektu w grze |
| [Guo et al. 2017](https://proceedings.mlr.press/v70/guo17a) | Abstrakt ICML: kalibracja pewności | Pewność odrębna od trafności |
| [Toward Everyday Gaze Input, 2017](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/01/everyday_eyetracking.pdf#page=6) | Fragment pełnego tekstu: rozmiar celu zależny od dokładności i precyzji | Geometria ROI i analiza granic; bez przenoszenia progów |
| [The fundamentals of eye tracking part 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC12913287/) | Fragment pełnego tekstu: małe AOI i błędne przypisania | Kontrola geometrii i niepewności |

GO w zakresie wartości naukowej: walidacja kontekstowa, nie deklaracja bezwzględnej nowości. Przegląd celowy, nie systematyczny. Fizyczna wykonalność referencji nadal niepotwierdzona.
