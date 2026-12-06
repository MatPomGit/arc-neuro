# MSC-NDD-P05: projekt badania

Wersja 0.1.0, 2026-12-06. Właściciel naukowy: Mateusz Pomianek. Status `IDEA_REVIEW`. Formalny plan: [study.yaml](study.yaml); zadania i dowody: [ROADMAP.md](ROADMAP.md).

## Cel i hipotezy

Ocena, czy parametry kinematyczne trajektorii kursora zwiększają trafność różnicowania ADHD, ASD i DCD względem klasycznych testów neuropsychologicznych. H1 dotyczy zmniejszenia wieloklasowej straty logarytmicznej po dodaniu cech kursora. H2 dotyczy przyrostu informacji z zadania poznawczego ponad model bazowy rozszerzony o zadanie motoryczne.

## Projekt i pomiar

Proponuje się badanie przekrojowe z niezależnym klinicznym kryterium odniesienia, zadaniem celowania i zadaniem wyboru poznawczego. Analiza główna obejmie jednoznaczne pojedyncze profile kliniczne; współwystępowanie rozpoznań wymaga osobnego planu i analizy wrażliwości. Grupę porównawczą bez badanych rozpoznań można rozważyć dodatkowo. Wiek, próba, bateria testów, kryteria kwalifikacji i ośrodki pozostają do ustalenia.

Rejestrowane będą współrzędne, monotoniczne znaczniki czasu, identyfikatory prób, zdarzenia zadaniowe i poprawność odpowiedzi. Należy udokumentować geometrię ekranu, ustawienia wskaźnika, urządzenie, rękę dominującą, doświadczenie, zmęczenie i istotną farmakoterapię. Cechy obejmują latencję, czas ruchu, efektywność drogi, odchylenie od toru, prędkość, zmienność przyspieszenia i korekty. Reguły jakości, skalowanie, wygładzanie i minimalne próbkowanie wymagają pilotażu i zamrożenia.

## Analiza

Jednostka analizy: uczestnik. Główny estymand: różnica straty logarytmicznej modelu bazowego (testy neuropsychologiczne i wspólne współzmienne) oraz rozszerzonego (dodatkowe cechy kursora). Dodatnia różnica oznacza poprawę. Pierwszy estymator: regularyzowana wieloklasowa regresja logistyczna. Walidacja z podziałem po uczestnikach, zagnieżdżone strojenie i przetwarzanie danych wyłącznie w zbiorze treningowym. Modele porównywane na tych samych uczestnikach i podziałach. Niepewność oszacować z uwzględnieniem struktury walidacji. Wielkość próby wyznaczyć po pilotażu i symulacjach.

## Odrębność i zasoby

Powiązane tematycznie MSC-NDD-P01 (fuzja multimodalna) i MSC-NDD-P02 (kontekst zachowania). P05 bada przyrostową trafność cech kursora; nie powiela architektury fuzji ani pomiarów środowiskowych. Odrębność i nowość wymagają audytu T01. Nie potwierdzono aplikacji, bibliotek, aparatury ani zbioru danych.

## Etyka i stan dowodów

Wymagane są odpowiednie zgody, niezależne kryterium kliniczne, plan ochrony danych i ocena wykonalności. Rejestracja tylko podczas zadania; zakaz publikowania surowych danych uczestników w repozytorium. Brak danych, zgody, prerejestracji i wyników. Proponowane wskaźniki nie są zwalidowanymi biomarkerami klinicznymi.
