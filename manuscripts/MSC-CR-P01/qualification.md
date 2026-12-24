# Kandydacka procedura kwalifikacji

Status: candidate_unvalidated. Bez zgody nie zbierać ocen.
 
## Formularze (oddzielne grupy)
 
A. Ekspert klucza: assessor_id, family, diagnosticity, key_rating (0/1), justification. Pokazać przesłanki i próg bez retoryki; ukryć klucz generatora. Rozbieżności rozstrzygać jawnie i zachować pierwotne oceny. Wymagana pełna zgodność klucza po rozstrzygnięciu.
 
B. Ekspert treści: assessor_id, family, diagnosticity, same_content (0/1), justification. Pokazać parę wersji w losowej kolejności. Dwóch niezależnych ekspertów musi potwierdzić identyczność twierdzeń, liczb i relacji.
 
C. Ocena formy: assessor_id, family, diagnosticity, rhetoric, persuasion, clarity. W interfejsie ukryć kody czynników i klucz; jedna wersja rodziny na osobę. Pytania: „Na ile przekonująca jest forma uzasadnienia?” i „Na ile zrozumiała jest wypowiedź?”. Skala 1 (wcale) do 7 (bardzo). Zachować braki, nie imputować automatycznie. Przed kontrastami sprawdzić identyfikatory pseudonimowe oceniających i zgodność wariantu z bankiem. Powtórzenie rodziny u tej samej osoby jest błędem przydziału także przy braku ocen; nie usuwać go po cichu. Kontrola identyfikatorów nie dowodzi rzeczywistej niezależności osób.
 
## Kontrasty
Równoważnie ważyć cztery komórki. Bramka C (kandydacka): dolna granica 95% PU `rhetoric_at_low` i `rhetoric_at_high` dla persuasion ≥0,5, całe PU `diagnosticity_at_neutral` i `diagnosticity_at_persuasive` dla persuasion oraz `rhetoric_at_low` i `rhetoric_at_high` dla clarity w [-0,3;0,3]. Wymagane wszystkie sześć, nie średnie efekty. Brak lub niestabilny PU = niekwalifikowalne. Przykład średnich 2,5,4,3 (D,R=00,01,10,11) daje średni R=1 i D=0, lecz R przy wysokim D=-1. Raportować interakcję; przed zastosowaniem skalibrować pokrycie. A i B muszą być spełnione odrębnie; oceny punktowe ani syntetyczne PU nie kwalifikują banku. Kandydacki bootstrap skrzyżowany (Owen, 2007, [DOI](https://doi.org/10.1214/07-AOAS122), s. 393) losuje z powtórzeniami oddzielnie osoby i rodziny, ważąc tylko istniejące obserwacje iloczynem krotności. W każdej replice liczy od nowa średnie czterech komórek i te same kontrasty. Brak oceny pozostaje brakiem; pusta komórka oznacza nieestymowalną replikę. Raportuje się liczbę prób i estymowalnych replik (domyślnie 2000, seed 213) oraz warunkowe percentyle 2,5 i 97,5%, wyłącznie przy co najmniej 95% estymowalnych replik i co najmniej dwóch obserwowanych poziomach każdego klastra. To zabezpieczenie diagnostyczne, nie bramka kwalifikacji. Pokrycie tego estymatora ilorazowego przy niepełnym przydziale i liczebność wymagają odrębnej kalibracji oraz zatwierdzenia przed pomiarem. Nie zmieniać progów po obejrzeniu danych.
 
## Ograniczenia
Bank zawiera osiem neutralnych domen (po sześć rodzin; prawdziwość syntetyczna 3/3 w każdej), wspólny próg i jawne prawdopodobieństwa, więc zadanie może mierzyć porównanie liczb bardziej niż ocenę argumentacji. Etykieta prawdziwości jest syntetyczna, a nie niezależnym pomiarem rzeczywistego stanu. Prefiksy nie nazywają uzasadnienia przekonującym. Jednak ich perswazyjność wymaga odrębnej kwalifikacji. Instrukcja poprzedzająca każdą wersję wyjaśnia, że klucz dotyczy progu wystarczalności, a nie rzeczywistej prawdziwości konkluzji. Wnioski ograniczyć do banku; w razie niepowodzenia kwalifikacji przeredagować i ponownie ocenić. Nie rozpoczynać pomiarów ani zamrażać protokołu.

## Pilotaż wykonalności
20 odrębnych osób; ≥18 ukończonych, ≥90% zapisanych osądów w każdej komórce, trafność 0,50–0,95 i ≥3 osoby z co najmniej jednym błędem w każdej komórce. Bramka kandydacka przed pilotażem; po niepowodzeniu rewizja banku lub odroczenie, bez doboru na efekt.
