# MSC-AAL-P06 — Autonomia użytkownika, zaufanie i obciążenie opiekuna przy eskalacji alarmów AAL

**Program:** `arc-neuro` · **obszar:** `autonomy-social-hci` · **rodzaj:** `IDEA` · **etap źródłowy:** `NEW_UNVERIFIED_IDEA`.

## Projekt badania

**Przedmiot:** Autonomia użytkownika, zaufanie i obciążenie opiekuna przy eskalacji alarmów AAL.

- **Proponowany wynik główny:** Różnica prawdopodobieństw trafnej eskalacji alarmów wymagających interwencji dla jawnego uzasadnienia wobec ogólnego komunikatu o tym samym priorytecie (H1). Jednostką analizy jest próba alarmowa. Formalny opis znajduje się w [study.yaml](study.yaml).
- **Proponowane wyniki drugorzędowe:** deklarowane obciążenie opiekuna po bloku alarmów, odsetek zbędnych eskalacji oraz ocena kontroli użytkownika (H2). Wybrano narzędzia projektowo; wymagają oceny treści i pilotażu, a szczegółowe reguły pozostają niezamrożone.
- **Zakres i odrębność:** T1: dokumentacyjne GO, z ograniczeniami opisanymi w roadmapie.
- **Metodologia:** hipotezy, dobór próby lub scenariuszy, kryteria jakości, plan statystyczny i analiza wrażliwości wymagają potwierdzenia we właściwym projekcie. Ten plik nie potwierdza uzyskania wyników.
- **Powiązane MSC:** `MSC-AAL-P02`, `MSC-AAL-P03`.

## Stanowisko badawcze

**`ST-06`**. Klasyfikacja `PROPOSED_BY_SCOPE`; kwalifikacja aparatury `NOT_VERIFIED`. Jest to propozycja organizacyjna, nie dowód gotowości stanowiska.

## Aplikacje

- **`app-study-web`** (`APP-ARC-06`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.
- **`app-carehome`** (`APP-ARC-09`): rola `OPTIONAL`, decyzja `RESEARCH_GO`; status repozytorium `PLANNED_NOT_CREATED`.

## Biblioteki

- **`lib-adapt`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-events`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`, `app-carehome`. Brak potwierdzonej integracji.
- **`lib-sim`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-carehome`. Brak potwierdzonej integracji.
- **`lib-study`**: status `PLANNED_NOT_CREATED`, proponowana zależność przez `app-study-web`. Brak potwierdzonej integracji.
- **`lib-vlm`**: status `SCAFFOLD_EXISTS`, proponowana zależność przez `app-study-web`, `app-carehome`. Brak potwierdzonej integracji.

## Proweniencja i warunki realizacji

Szczegółowa proweniencja materiałów źródłowych, odwołania do repozytoriów niepublicznych i numery rewizji są przechowywane poza publiczną kartą.

Przed wykonaniem badania należy sprawdzić prawa do danych, kompletność protokołu, zgodę etyczną (jeżeli dotyczy), bezpieczeństwo aparatury oraz niezależność wyniku wobec innych manuskryptów. Wpisy biblioteczne i aplikacyjne są **planem**, nie deklaracją działającego API. Brak wyników oznacza `NOT_VERIFIED`, a nie wynik zerowy.


## T2: projekt procedury (E1, 2026-12-03)

Projekt prospektywny do odbioru metodologicznego, bez zamrożenia protokołu. H1 i H2 pozostają odrębnymi kontrastami.

### Populacje i warunki

H1: pełnoletni opiekunowie nieformalni osób starszych mieszkających w domu, z doświadczeniem regularnej opieki; proponowane minimum trzy miesiące. H2: osoby w wieku co najmniej 65 lat mieszkające poza placówką całodobową, zdolne do świadomej zgody i wykonania zadania po dostępnościowym instruktażu. Nie wymagać wcześniejszego używania AAL. Rekrutacja, kryteria szczegółowe i liczebność pozostają do zatwierdzenia. Nie zastępować populacji studentami bez zmiany zakresu wnioskowania.

H1: losowanie wersji komunikatu wewnątrz uczestnika, z równoważeniem scenariuszy między uczestnikami; ten sam scenariusz prezentowany danej osobie tylko raz. Priorytet, koszt przerwania i referencyjna potrzeba interwencji są osobnymi cechami. Planować zrównoważone kombinacje, o ile panel potwierdzi ich realizm; nie wymuszać klinicznie niewiarygodnych kombinacji. Jawne uzasadnienie łączy obserwacje z powodem alarmu, komunikat ogólny zachowuje te same obserwacje, priorytet i brak dodatkowej rekomendacji. Dopasować długość, czytelność, układ i czas ekspozycji. Decyzja: przekazać alarm opiekunowi dyżurnemu do sprawdzenia sytuacji lub nie przekazywać na tym etapie. Żadna akcja nie wywołuje realnego powiadomienia.

H2: osobny blok niepilnych scenariuszy; losowy przydział uczestnika do automatycznego przekazania albo możliwości potwierdzenia/odmowy. Proponowany limit 60 s w symulacji; w grupie potwierdzenia brak odpowiedzi oznacza brak przekazania i zapis odrębnego zdarzenia, nie odmowę; w grupie automatycznej przekazanie następuje niezależnie od reakcji. W obu grupach ewentualne przekazanie następuje dokładnie po 60 s. Symulowana procedura awaryjna dla sygnału pilnego identyczna w obu warunkach, poza kontrastem H2; nie testować faktycznego opóźniania pomocy. W obu warunkach identyczne dane, odbiorca, wygląd i informacja o skutkach. Kontrola dotyczy przekazania informacji, nie ogólnej autonomii.

### Klucz i trafność treściowa

Przygotować bank fikcyjnych scenariuszy H1 z metadanymi: ID, obserwacje, priorytet, koszt przerwania, wersje komunikatu, referencyjna potrzeba interwencji; H2 dodatkowo odbiorca, zakres ujawnienia i zdarzenia potwierdzenia. Proponowany niezależny panel 5–7 osób z doświadczeniem geriatrycznym, opiekuńczym i AAL/HCI; bez dostępu do przypisania wersji eksperymentalnych. Panel ocenia pełne fakty scenariusza, nie sam komunikat. Każdy ekspert niezależnie klasyfikuje potrzebę przekazania (tak/nie/niejednoznaczne) i ocenia realizm, istotność oraz jasność w skali 1–4. Proponowane kryterium: co najmniej 80% zgodności co do klucza, bez rozstrzygania niejednoznaczności na podstawie zachowania uczestników; dla każdej cechy co najmniej 80% ocen 3–4. Nieprzyjęte scenariusze poprawić i ponownie ocenić lub odrzucić przed badaniem. Raportować liczniki, mianowniki, rozbieżności oraz wersję banku. Oddzielna ocena równoważności wersji i zrozumiałości przez osoby nieznające klucza. Kryteria są propozycją operacyjną, nie wynikiem walidacji.

Odbiór T2: bank scenariuszy, niezależny klucz, udokumentowana ocena treściowa i uzasadnienie doboru populacji. Nie przeprowadzono ocen eksperckich ani pilotażu. T3 pozostaje właścicielem doboru narzędzi, T4 estymandu i analizy liczebności, T5 zgód i akwizycji. Nie rekrutować panelu ani uczestników bez ustalenia wymaganych zgód.

## T2: korekta E4 (2026-12-03)

[Bank rozwojowy i reguły oceny](protocol/scenarios.md) są kanonicznym źródłem szczegółów. Obie wersje H1 powtarzają te same przesłanki; różnią się jawnością powiązania z podstawą alarmu. Koszt przerwania dotyczy identycznego zadania z różnym kosztem wznowienia. Efekt interpretować jako kontrast komunikatów, nie izolowany efekt rozumowania przyczynowego. Bank 16 H1 i 8 H2 jest wyłącznie rozwojowy; przygotowanie i niezależna ocena nowego kontrolowanego banku przed rekrutacją są obowiązkowe. Kryterium klucza: co najmniej 80% wszystkich kompletnych ocen w jednej kategorii tak/nie, minimum pięć ocen; niejednoznaczność w mianowniku. Brak danych panelu nie pozwala zamknąć T2. Pilotaż oceni efekt sufitowy, zrozumienie, koszt i równoważność; brak wyników nie stanowi dowodu jakości. Hipotezy bez zmian.

## T3: projekt pomiaru (E4, 2026-12-03)

[Specyfikacja pomiarowa](protocol/measurement.md) jest źródłem punktacji. H1: Raw NASA-TLX (0–100), nieważona średnia sześciu kompletnych ocen po całym mieszanym bloku; miara opisowa chwilowego obciążenia, nie kontrast wersji alarmu ani przewlekłe obciążenie opiekuna. Wybrano do oceny niezależny przekład 0.1.0 oparty na oryginale NASA (użycie i tłumaczenie dozwolone); prawa i właściwości przekładu opublikowanego w 2010 r. pozostają niezweryfikowane. Wybór nie potwierdza równoważności językowej. H2: proponowana autorska SPKP-3 (średnia trzech kompletnych ocen 1–5 po bloku), dotycząca postrzeganego wpływu, swobody wyboru i sprawczości w przekazaniu informacji. Z1: pojedyncza pozycja deklarowanego zaufania 1–5, wyłącznie eksploracyjna i odrębna dla obu populacji; TIAS/S-TIAS odroczone. Test znajomości reguły przekazania jest osobny i nie wchodzi do SPKP-3. Trafność decyzji H1 nie jest miarą zaufania ani adekwatnego polegania na rekomendacji AI. Wymagane potwierdzenie praw, ocena treści, wywiady poznawcze i pilotaż po odpowiednich zgodach; brak wyników. Hipotezy i estymand główny bez zmian.

## T4: decyzja projektowa 2026-12-13
H1: równoważony estymator komórkowy RD i klastrowy CI t po uczestniku w stratach list, GLMM jako wrażliwość. Mianowniki S=0/S=1 według przydziału i ocenialności, raport wszystkich prób, braki odrębnie. Efekt projektowy 10 p.p., warunkowo N=160; 5 p.p. nie osiąga mocy w badanej siatce, 15 p.p. jest optymistyczne. H2: utrzymano hierarchię, efekt projektowy 0,4 na SPKP-3, warunkowo N=320; moc marginalna nie jest mocą łączną. Dwa odrębne pilotaże po 20 uczestników, łącznie 520 planistycznie; specjalistyczny panel nie stanowi próby głównej. Zgody, finalny bank, walidacja SPKP-3/RTLX, ponowna kontrola mocy i wnioskowania przy MNAR przed zamrożeniem. Szczegóły: [analiza](protocol/analysis.md).

## Uzupełnienie interpretacji H1 (2026-12-23)

Zachowano jedyny pierwszorzędowy kontrast H1 i istniejące statusy. W ramach analizy wrażliwości proponuje się zestawienie różnicy ryzyka trafnych i zbędnych eskalacji z hipotetycznymi wagami konsekwencji, bez wnioskowania o skuteczności klinicznej ani tworzenia nowej reguły alarmowej. Model i granice braków opisano w main.tex oraz protocol/analysis.md. Wykonano 48 deterministycznych ilustracji w protocol/decision_loss.py; wyniki w decision_loss_results.csv. Nie są danymi uczestników ani próbką populacji.
