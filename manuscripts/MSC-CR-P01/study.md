# MSC-CR-P01 — Jakość dowodów i retoryczna perswazja LLM: niezależny wpływ na trafność osądu

**Program:** `arc-neuro` · **obszar:** `cognition` · **rodzaj:** `MANUSCRIPT` · **etap źródłowy:** `ACTIVE`.

## Projekt badania

**Tytuł roboczy:** Forma retoryczna a osąd wystarczalności dowodu przy jawnym progu decyzyjnym. Bank 75%, zakresy 50–55/80–85%, prefiksy; nie mierzy ogólnej argumentacji ani reakcji aktywnego LLM. Bramka C: sześć prostych kontrastów i PU (qualification.md), nie średnie efekty; oddzielnie A/B. Pilotaż ≥18/20 ukończonych, ≥90% odpowiedzi, trafność 0,50–0,95 i ≥3 osoby z błędem w każdej komórce; przy niepowodzeniu rewizja lub odroczenie. Cztery wtórne kontrasty interakcji eksploracyjne (trafność, akceptacja, szansa, Brier).

**Przedmiot:** Jakość dowodów i retoryczna perswazja LLM: niezależny wpływ na trafność osądu.

- **Proponowany wynik główny:** Różnica różnic prawdopodobieństwa uznania przesłanek za wystarczające (forma perswazyjna minus neutralna; wysoka minus niska diagnostyczność).
- **Zakres i odrębność:** Główny kontrast wiarygodność dowodu vs forma retoryczna; nie specyficzne framing/brak kontekstu P04 lub ton pierwszego kontaktu P07.
- **Metodologia:** Badanie ma formę jednej sesji online z dorosłymi i wykorzystuje wyłącznie statyczny bank 48 rodzin × 4 warianty, przypięty wersją oraz SHA-256 po niezależnej kwalifikacji A/B/C. Nie wymaga aktywnego LLM, płatnego API, EEG ani budowy dedykowanej aplikacji; prosty formularz zapisuje 24 próby na osobę. Dobrowolna rekrutacja nie jest powiązana z ocenianiem studentów. Pilotaż 20 odrębnych osób służy wykonalności, nie szacowaniu efektu. Najmniejszą próbę główną (wielokrotność 20) wybiera się po uzasadnieniu SESOI oraz kwalifikacji mocy, precyzji i pokrycia. Prosty kontrast średnich ryzyk na poziomie uczestnika z równą rotacją i przedziałem klastrowanym po osobie jest kandydatem; GLMM pozostaje odniesieniem i analizą wrażliwości po kwalifikacji. Jeśli pokrycie, obciążenie i zgodność estymandu nie przejdą niezależnej symulacji, pozostaje GLMM, o ile sam spełni bramki; w przeciwnym razie projekt ogranicza się lub odracza.
- **Powiązane MSC:** `MSC-CR-P04`, `MSC-CR-P07`.

## Stanowisko badawcze

**`ST-07`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-study-web`** (`APP-ARC-06`): rola `OPTIONAL`, decyzja `SOURCE_VALIDATION`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.
- **`lib-study`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.

Decyzja T02: główny kontrast interakcji diagnostyczności dowodu i retoryki na odpowiedź o wystarczalności przesłanek, trafność i kalibracja wtórne; zob. main.tex i study.yaml. Plan prospektywny.

22.12.2026: opisano bank 48 rodzin, próby 24/osobę, kwalifikację rozdzielności, model i standaryzację, braki oraz siatkę symulacji liczebności. Wszystko kandydackie, bez danych. [main.tex](main.tex) zawiera dokładne definicje.
