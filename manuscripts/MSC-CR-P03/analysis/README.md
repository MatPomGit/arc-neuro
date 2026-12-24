# Procedura reprodukcji MSC-CR-P03

Status: PROSPECTIVE, T02 PARTIAL. Konfiguracja scenarios.json jest kandydacka, nie stanowi autoryzacji wykonania.

## Kwalifikacja techniczna

Z katalogu głównego repozytorium, w istniejącym środowisku Python 3 z SciPy:

```sh
python -c "import sys, scipy; print(sys.version); print(scipy.__version__)"
python -m unittest discover -s manuscripts/MSC-CR-P03/tests -p "test_*.py" -v
```

Na Windows można użyć py zamiast python. Zachować dokładny SHA, wersje środowiska, kod wyjścia i pełny raport testów. Oczekiwane 37 metod testowych; wynik PASS wyłącznie po rzeczywistym wykonaniu. Nie instalować zależności ani nie uruchamiać właściwych obliczeń bez odpowiednich uprawnień.

## Kontrasty i scenariusze

Jednostka replikacji: niezależna sieć. Kontrast podstawowy: końcowa adopcja przy bs > 0 minus adopcja przy bs = 0, przy wspólnych G, X, Y0, A, U. Warunek bs = 0 stanowi kontrolę techniczną; ba = 0 eliminuje bezpośredni wpływ AI. Wspólna ekspozycja jest losowana na poziomie grupy i iteracji. Homofilia wymaga SBM oraz jawnych group_initial i bx; wartości pozostają nieustalone. Nie interpretować kontrastów jako empirycznych efektów przyczynowych.

## Procedura po odbiorze i autoryzacji

1. Uzgodnić parametry homofilii, ziarno główne, siatkę. Enumerator scenarios.enumerate_scenarios() zwraca 81 konfiguracji kandydackich z 108, pomijając 27 warunków ba = 0 i shared = true; nie uruchamia symulacji. Redukcja dotyczy dynamiki modelu, nie empirycznej równoważności.
2. Zapisać niezmienny manifest konfiguracji i wersji kodu oraz środowiska.
3. Dla każdej konfiguracji użyć runner.analyze z jawnym ziarnem i parametrami. Strumienie planning i main są rozdzielone; faza planistyczna liczy 200 replikacji, właściwa 200–10000 według precision.planned_replicates.
4. Zachować rzeczywiste wyniki, liczbę replikacji, SD planistyczne, przedziały t i osiągniętą połowę szerokości CI. Przekroczenie celu 0,01 raportować jawnie; nie dobierać ponownie liczebności na podstawie wyników fazy właściwej.
5. Trajektorie i różnice grupowe traktować jako wtórne; przedziały trajektorii są punktowe, bez korekty wielokrotności.

Brak automatycznego uruchamiania przy imporcie modułów. Moduł export.py udostępnia export_result(path, revision=..., result=...), zapisujący przekazany wynik wraz z manifestem środowiska i sumami SHA-256. Wymaga pełnego SHA zweryfikowanego przez operatora; nie sprawdza samodzielnie stanu Git. Plik docelowy nie może istnieć. Eksporter nie uruchamia symulacji. Testy eksportera zapisano w tests/test_export.py; ich wykonanie pozostaje niepotwierdzone. T03, T04 i publikacja pozostają zablokowane.
