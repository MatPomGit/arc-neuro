# Historia zmian MSC-EEG-P01

## 2026-11-29: punkt odniesienia dokumentacji

Założono rejestr zmian zgodny ze standardem ARC 1.0.0. Dotychczasowy stan źródeł: [migawka Git](https://github.com/MatPomGit/arc-neuro/tree/fe43fd9050995c0ca441392b437d5b5d4c82aef6/manuscripts/MSC-EEG-P01). Wcześniejsza historia pozostaje dostępna w Git. Nie zmieniono wersji manuskryptu, hipotez, planu analizy, wyników ani statusu publikacji.

## 1.1.0 — 2026-12-22

Rozwinięto podstawy EEG, formalny estymator, warunki kodu przypiętej wersji oraz kontrakty odtwarzalności. Zaktualizowano odnośniki do faktycznej nazwy źródła. Nie zmieniono benchmarku, wyników, kodu ani bramek.

## 1.2.0 — 2026-12-22

Odtworzono dokładnie 18 historycznych przypadków, dodano dowód z niezależnej bezpośredniej DFT i bilansu Parsevala (36 przypadków, wszystkie zaliczone). Odtworzono 12 testów źródłowych i dopracowano wyniki oraz minimalny zakres publikacji oprogramowania. Nie zmieniono historycznego CSV ani nie przeprowadzono badania ludzi.

Odtworzono też syntetyczny eksport EEG-BIDS z niezależnym odczytem i oficjalnym walidatorem (0 błędów, 50 ostrzeżeń); zapisano reprodukowalny test end-to-end.

## 1.3.0 — 2026-12-22

Wykonano porównanie na dwóch publicznych EDF oraz kontrolowane trzy mutacje semantyczne syntetycznego eksportu. Zapisano kod, wyniki zagregowane i źródła; bez nowych danych ludzi oraz bez walidacji sprzętu.

## 1.4.0 — 2026-12-22

Prepared a coherent English methods article for Journal of Neuroscience Methods: numerical and semantic verification, editable tables, availability statement, short abstract, keywords and four required highlights. Preserved all executed evidence and its boundaries; synchronized the canonical title. No submission.

## 1.5.0 — 2026-12-22

Uzupełniono jawne parametry PSD, ENBW, statystyki odchyleń i testy metadanych. Powtórzono EDF i 10 wariantów syntetycznego BIDS: 7/7 usterek wykrytych, 3/3 kontroli zaakceptowanych. Sześć usterek nie powodowało błędów walidatora struktury. Zapisano przypięte środowisko. Bez poszerzania twierdzeń o walidację fizjologiczną.
