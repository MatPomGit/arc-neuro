# MSC-ATTACH-P02 — Identyfikowalność mechanizmów regulacji relacyjnej

**Program:** `arc-neuro` · **obszar:** `social` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `METHODS_DRAFT`.

## Projekt badania

**Przedmiot:** Identyfikowalność modeli dynamiki regulacji w syntetycznych trajektoriach.

- **Proponowany wynik główny:** Odsetek odzyskanych nominalnych rodzin na wszystkich rozpoczętych niezależnych trajektoriach według aktualnego simulation_protocol.yaml. Odrębny rozwojowy benchmark odzyskania może liczyć każdą triadę, niepowodzenie jako brak odzyskania; aktualna kalibracja fit/validation/test mierzy wyłącznie warunkowy kontrast końcowego RMSE znanego generatora minus najlepszego konkurenta wybranego na walidacji przy poprawnej parze. Wybór jednostki dla finalnego rozszerzenia wymaga prospektywnej rewizji i zamrożenia protokołu.
- **Zakres i odrębność:** Samodzielna praca symulacyjna o identyfikowalności; nie wnioskuje o mechanizmach psychologicznych ani nie wymaga uczestników.
- **Metodologia:** generator i ciągły podział 60/20/20 zgodnie z aktualnym simulation_protocol.yaml; odrębne role fit/validation/test z niezależnymi trajektoriami zastosowano w rozwojowym rozszerzeniu i kalibracji, nie w zamrożonym protokole końcowym. Rozliczenie MCSE, niepowodzeń, near-ties i rozkładów strat; zachowane negatywne wyniki kalibracji 10 200 triad. Zrewidowany budżet rozwojowy 4600/800×20/999 na komórkę (123600 triad), NOT_RUN. Pełny plan i dowody w ROADMAP.md; brak kwalifikacji metody CI i zamrożenia protokołu.
- **Powiązane MSC:** brak jawnego powiązania w rejestrze.

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

Nie wskazano konkretnej aplikacji w zatwierdzonej do audytu mapie APP–MSC. Implementacja wymaga odrębnej decyzji.

## Biblioteki

Nie ma udokumentowanej krawędzi APP→LIB dla tej pracy. Potrzebny przegląd potrzeb technicznych przed dodaniem zależności.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.
