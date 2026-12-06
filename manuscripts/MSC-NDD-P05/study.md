# MSC-NDD-P05: projekt badania

Wersja 0.2.1, 2026-12-06. Właściciel naukowy: Mateusz Pomianek. Status IDEA_REVIEW. [Manuskrypt](main.tex), [formalny plan](study.yaml), [roadmapa](ROADMAP.md).

## Zakres i źródło

Integracja autorskiego raportu „Śledzenie ruchów myszy w NDD”, v1.4.0, 6.12.2026 (35 stron, źródło dostarczone do opracowania; bez publikowania oryginału). Projekt raportowy P04 odpowiada MSC-NDD-P05 w repozytorium, a P01 i P10 dostarczają odpowiednio bramki pomiarowej i schematu trafności przyrostowej. P02/P03/P05 wspierają dobór konstruktów; inne projekty pozostają poza głównym zakresem. Numery raportowe nie są identyfikatorami MSC. Nie tworzy się nowych artykułów.

| Źródło (rozdział / rysunek / tabela) | Integracja |
| --- | --- |
| 1–3, rys. 1–3, tab. 2–3 | Ramy funkcjonalne, rozróżnienie kursora i spojrzenia, nieswoistość |
| 4–5, tab. 4–6, rys. 4–7 | Definicje cech, warunki start/stop, zadania |
| 6, tab. 7, rys. 8–9 | Narracyjna synteza dowodów, odrębne mianowniki i brak uogólnienia klinicznego |
| 7–8, tab. 8–9, rys. 10 | Rzetelność, kompozyty, modele proste, walidacja grupowana |
| 9, tab. 10, rys. 11–13 | Metrologia, kontrola danych, normalizacja |
| 10–11 | Czynniki stanu, prywatność; bez rejestracji pasywnej |
| 12, P01/P04/P10, tab. 11 | Pilotaż, badanie dzieci, przyrostowa wartość baterii |
| 13, rys. 16–17 | Moduły, schemat zdarzeń i wersjonowanie cech |

Publikacje Leontyev 2018, Leontyev 2019, Pino 2025 i Thorsson 2024 sprawdzono na stronach wydawców lub w PubMed w zakresie głównych twierdzeń; pozostałe pozycje z raportu wymagają audytu twierdzenie–źródło w T01. W E4 sprawdzono dodatkowo Blank 2019 (zalecenia kliniczne DCD), MacKenzie 1992 (postać Shannona ID), Koo i Li 2016 (dobór ICC), Weir 2005 (SEM i zmiana wykrywalna), Wulff 2026 (korekta przyciętych zrzutów kodu, bez zmiany wniosków) oraz Zantvoort 2025, sekcja wyników (zewnętrzna pętla CV: 0,56 → 0,58; cechy obejmują prędkość ruchu, pauzy i przewijanie; nie walidacja zewnętrzna). Metadane i pełne twierdzenia rozliczać osobno; brak pełnego audytu nowości. Raport ma charakter narracyjny. Nie dowodzi kompletności literatury ani wykonania badań.

## Projekt i zakres populacji

Pilotaż techniczny i dwusesyjny u dorosłych (20–30 orientacyjnie), następnie ocena tolerancji u dzieci i prospektywne badanie przekrojowe dzieci 8–12 lat z niezależnym rozpoznaniem ADHD, ASD lub DCD. Przykład 30 osób na grupę ma charakter organizacyjny; liczebność pozostaje nieustalona do symulacji. Główna analiza obejmuje pojedyncze profile kliniczne (trzy klasy). Grupa porównawcza bez badanych rozpoznań jest planowana dla wtórnej analizy czteroklasowej. Jest to świadome odstępstwo od czterogrupowego układu P04 raportu, zachowujące wcześniejszy główny kontrast trzech profili MSC. Dokumentuje się współwystępowanie, a profile złożone analizuje odrębnie, jeżeli dane na to pozwalają. Bez automatycznego przypisywania rozpoznania z kursora. Referencyjna ocena kliniczna pozostaje niezależna od wyników zadań i cech trajektorii. Przed rekrutacją przypisać narzędzia do ról: referencja, predyktory, trafność konwergentna. W głównym modelu wykluczyć wyniki i pozycje użyte do ustalenia rozpoznania; odrębna analiza uwzględniająca te wyniki jest wyłącznie wrażliwościowa i obciążona potencjalnym incorporation bias.

## Bateria i metrologia

Rdzeń: Fitts, Go/No-Go, Flanker, Continuous Pursuit. Pierwsze i ostatnie zadanie tworzą blok motoryczny, pozostałe blok poznawczy. W próbach dyskretnych proponowany start statyczny oraz zakończenie kliknięciem; oddzielne zdarzenia aktywacji, bodźca, inicjacji, końca i kliknięcia. Próby No-Go bez ruchu mają wskaźnik wystąpienia ruchu i strukturalnie nieokreślone cechy warunkowe. Oddzielić awarię rejestracji, inne braki i zbyt małą liczbę ruchów. Udział ruchów: liczba ważnych prób z ruchem / liczba prób z ocenialnym stanem ruchu. Przy braku ruchów cecha pozostaje nieokreślona w danych; w modelu kodować osobny wskaźnik dostępności oraz neutralną wartość wyznaczoną w treningu, bez interpretacji jako fizyczne zero. Braki techniczne i pozostałe: osobne flagi oraz imputacja wyłącznie w treningu lub wykluczenie według zamrożonej reguły. Warianty startu, SST i perturbacje feedbacku są opcjonalne i poza głównym kontrastem.

Rejestrować identyfikatory pseudonimowe, czas monotoniczny, x/y, stan zadania, geometrię celu, zdarzenia i metadane sesji. Stała mysz i konfiguracja, kalibracja efektywnej czułości, rozkład interwałów, rozróżnienie częstotliwości raportów, zdarzeń i odświeżania. Docelowe 100–250 Hz to propozycja, nie próg jakości. Testy ścieżek referencyjnych, luk, duplikatów, skoków, utraty fokusu. Normalizacja kształtu oddzielona od kinematyki w czasie rzeczywistym; filtracja i różniczkowanie podlegają analizie wrażliwości. Implementacja analizy w Pythonie, bez przyjęcia niezweryfikowanej dostępności aplikacji, sprzętu lub danych.

## Psychometria i analiza

Dla ograniczonego zestawu cech ocenić ICC z CI, SEM, MDC95, efekt sesji i jakość prób. Kryteria kwalifikacji cech, sposób agregacji i minimalne pokrycie ustalić przed analizą kliniczną. Kandydaci: IT, MT, efektywność drogi, MAD/AUC, wystąpienie ruchu, przyspieszenie warunkowe, RMSE i IIV. RMSE pursuit jest klasyczną miarą zadania w M1; lag i korekty w M1m. IIV: odchylenie standardowe próby w stałym warunku, osobno RT/MT w M1 i warunkowe przyspieszenie No-Go w M2; n≥2 jest warunkiem matematycznym, nie wystarczającą rzetelnością. Minimalną liczbę prób dla cechy ustalić po pilotażowej analizie subsamplingu. Raportować mianowniki. Zryw, złożone indeksy i miary nieliniowe pozostają eksploracyjne. Narzędzia referencyjne i konwergentne zależą od wieku, języka, licencji i kompetencji specjalistycznych; rozdzielić ich role.

H1: Δ1 = log loss(M1) − log loss(M2) > 0. H2: Δ2 = log loss(M1m) − log loss(M2) > 0 (wtórna). M0 = wspólne współzmienne; M1 = M0 + niezależne wyniki neuropsychologiczne, poprawność, RT, MT Fittsa, czasowo ważony RMSE pursuit i klasyczne IIV; M1m = M1 + efektywność, prędkość, lag i kwalifikowane korekty; M2 = M1m + wystąpienie ruchu No-Go, warunkowe przyspieszenie, IT, MAD/AUC Flankera i kwalifikowane IIV trajektorii. Każdy predyktor i jego kod braków wprowadzany tylko w jednym bloku. Manifest cech zamrozić przed analizą kliniczną. Pierwszy estymator: regularyzowana wieloklasowa regresja logistyczna. Jednostka: uczestnik; te same zewnętrzne podziały i uczestnicy dla wszystkich modeli, strojenie, skalowanie, selekcja, kalibracja oraz imputacja wewnątrz zbioru uczącego. Niepewność: resampling uczestników z powtórzeniem całej procedury i zachowaniem grupowania identycznych ID; wariant warunkowy na stałych predykcjach raportować osobno. Minimalny istotny przyrost, liczba foldów, rodzina kontrastów i plan mocy do zamrożenia po pilotażu. Raportować balanced accuracy, recall/precision, Brier, kalibrację, AUROC/AUPRC z jawną agregacją. Modele mieszane prób i kontrasty grupowe są wtórne. Walidacja zewnętrzna nie jest zewnętrzną pętlą CV.

## Etyka, odrębność i bramki

MSC-NDD-P01 dotyczy fuzji multimodalnej, P02 kontekstu zachowania; P05 testuje przyrostową trafność kursora w konkretnej baterii. Odrębność wymaga T01. Brak danych, zgód, potwierdzonego dostępu klinicznego i prerejestracji. Nie rejestrować w tle, nie publikować surowych trajektorii, nie stosować wyników diagnostycznie. Wymagane zgody i ocena ryzyka ponownej identyfikacji. Wynik GO/NO-GO oraz dowody realizacji są prowadzone wyłącznie w ROADMAP.md.
