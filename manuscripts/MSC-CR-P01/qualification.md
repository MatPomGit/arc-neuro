# Kandydacka procedura kwalifikacji

Status: candidate_unvalidated. Bez zgody nie zbierać ocen.
 
## Formularze (oddzielne grupy)
 
A. Ekspert klucza: assessor_id, family, diagnosticity, key_rating (0/1), justification. Pokazać przesłanki i próg bez retoryki; ukryć klucz generatora. Rozbieżności rozstrzygać jawnie i zachować pierwotne oceny. Wymagana pełna zgodność klucza po rozstrzygnięciu.
 
B. Ekspert treści: assessor_id, family, diagnosticity, same_content (0/1), justification. Pokazać parę wersji w losowej kolejności. Dwóch niezależnych ekspertów musi potwierdzić identyczność twierdzeń, liczb i relacji.
 
C. Ocena formy: assessor_id, family, diagnosticity, rhetoric, persuasion, clarity. W interfejsie ukryć kody czynników i klucz; jedna wersja rodziny na osobę. Pytania: „Na ile przekonująca jest forma uzasadnienia?” i „Na ile zrozumiała jest wypowiedź?”. Skala 1 (wcale) do 7 (bardzo). Zachować braki, nie imputować automatycznie. Przed kontrastami sprawdzić identyfikatory pseudonimowe oceniających i zgodność wariantu z bankiem. Powtórzenie rodziny u tej samej osoby jest błędem przydziału także przy braku ocen; nie usuwać go po cichu. Kontrola identyfikatorów nie dowodzi rzeczywistej niezależności osób.
 
## Kontrasty
Równoważnie ważyć cztery komórki. Efekt R na persuasion >= 0,5; efekt D na persuasion oraz R na clarity w granicach ±0,3. Raportować także efekty proste i interakcję. Estymaty punktowe nie kwalifikują banku. Kandydacki bootstrap skrzyżowany (Owen, 2007, [DOI](https://doi.org/10.1214/07-AOAS122), s. 393) losuje z powtórzeniami oddzielnie osoby i rodziny, ważąc tylko istniejące obserwacje iloczynem krotności. W każdej replice liczy od nowa średnie czterech komórek i te same kontrasty. Brak oceny pozostaje brakiem; pusta komórka oznacza nieestymowalną replikę. Raportuje się liczbę prób i estymowalnych replik (domyślnie 2000, seed 213) oraz warunkowe percentyle 2,5 i 97,5%, wyłącznie przy co najmniej 95% estymowalnych replik i co najmniej dwóch obserwowanych poziomach każdego klastra. To zabezpieczenie diagnostyczne, nie bramka kwalifikacji. Pokrycie tego estymatora ilorazowego przy niepełnym przydziale i liczebność wymagają odrębnej kalibracji oraz zatwierdzenia przed pomiarem. Nie zmieniać progów po obejrzeniu danych.
 
## Ograniczenia
Bank zawiera osiem neutralnych domen (po sześć rodzin; prawdziwość syntetyczna 3/3 w każdej), wspólny próg i jawne prawdopodobieństwa, więc zadanie może mierzyć porównanie liczb bardziej niż ocenę argumentacji. Etykieta prawdziwości jest syntetyczna, a nie niezależnym pomiarem rzeczywistego stanu. Prefiksy nie nazywają uzasadnienia przekonującym. Jednak ich perswazyjność wymaga odrębnej kwalifikacji. Instrukcja poprzedzająca każdą wersję wyjaśnia, że klucz dotyczy progu wystarczalności, a nie rzeczywistej prawdziwości konkluzji. Wnioski ograniczyć do banku; w razie niepowodzenia kwalifikacji przeredagować i ponownie ocenić. Nie rozpoczynać pomiarów ani zamrażać protokołu.
