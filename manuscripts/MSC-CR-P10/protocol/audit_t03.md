# Końcowy audyt projektowy T03, 2026-12-13

Właściciel naukowy: Mateusz Pomianek. MSC-CR-P10, PR #143. Podstawa odczytu: 10d7a56560279921cc7f7668dc322bf1fe3fa1a1; main 37b6a623b505f2b84caeb06e572eeb55f3fae542. Zakres: projekt T03 i zgodność z T01/T02. Odczyt roadmapy, dokumentacji, metadanych, listy plików PR i zapisanych dowodów. Nie odtwarzano wcześniejszych obliczeń; ich PASS to historyczne deklaracje w zapisanych dowodach, nie świeże uruchomienia. Pełne CI, kompilacja, audit-live programu i walidacja empiryczna niezweryfikowane w tej iteracji. Brak wyniku wyszukiwania dedykowanych Issues MSC-CR-P10. Trzy otwarte PR i trzy gałęzie robocze plus main; bez tworzenia nowych.

## Decyzja

GO do wstępnej niezależnej oceny eksperckiej i przygotowania formalnego wniosku etycznego; nie oznacza gotowości do złożenia kompletnego wniosku bez uzupełnień ani do naboru. DEFER dla realizacji empirycznej i ukończenia T03. Projekt osiągnął punkt zatrzymania; dalsze obliczenia bez nowych przesłanek nie usuwają rzeczywistych przeszkód. T03 PARTIAL; T04 wymaga także rzeczywistych danych po spełnieniu bramek. Stan PROSPECTIVE / planned / draft; N=null, protocol_frozen=false.

| Obszar | Dowód projektowy | Pozostały warunek |
| --- | --- | --- |
| Estymand | T01/T02, dwustronna interakcja ITT, randomizacja ucznia w klasie | Zatwierdzona populacja i minimalny efekt praktyczny |
| Bank | 24 winiety, klucze i [QA](../results/qa_t03.txt) | Niejawne formy operacyjne, ocena treści i walidacja |
| Procedura | T0/T2 bez AI, T1 30 min, [QA T1](../results/qa_t1.txt) | Kwalifikacja środowiska, dostępności i bezpieczeństwa |
| Wykonalność | [Scenariusze](../results/feasibility_t03.txt), 48 szkół głównych i 34 pilotażowe referencyjnie | Zasoby, niezależność prób, parametry i N |
| Identyfikacja | [Lokalny rząd](../results/identification_t03.txt) 230/230 przy kotwicach i wspólnym T0 | Stabilność kotwic, docelowy model; brak dowodu globalnego |
| ULS | [Trzy zbieżne dopasowania](../results/estimate_t03.txt), syntetyczny DIF | Nie jest WLSMV ani docelowym wnioskowaniem |
| MAR | [IPW i linearyzacja](../results/mar_t03.txt) dla całego brakującego T2 | Niepełne T0, częściowe braki, kwalifikacja niepewności i model główny |
| Etyka | Projekty informacji, zgody opiekuna i akceptacji ucznia | Uzupełnienia instytucjonalne, IOD, decyzje komisji, uzgodnienia i zgody |
| Integracja | Audyt dokumentacji na przypiętym HEAD | CI i kompilacja niezweryfikowane; brak przesłanek do merge |

## Estymandy i metody

Główny: różnica między etapami edukacji w efekcie losowanego przydziału AI vs CTRL na sumę 12 winiet w T2 na wspólnej skali SD T0. Wagi uczniowskie w etapach, nie równe wagi szkół/klas. ANCOVA wielopoziomowa, korekta T0 i sekwencji, zależność szkolna, MAR imputacja wielopoziomowa i analizy wrażliwości T02. Efekt 0,25 SD wybrano projektowo, nie jest empirycznie potwierdzonym progiem praktycznym. Warunkowe cele 2600 głównych i 1240 pilotażowych wymagają potwierdzenia zasobów i ponownej mocy. Wynik latentny nie zastępuje głównego.

Pilotaż: dwa TOST różnic A–B, po jednym na etap, bez AI i T1, uwzględnić okres, sekwencję, zależność pomiarów i szkoły. Wspólna jednostka SD T0 w obrębie próby, nie osobno w etapach. Oba CI 90% w ±0,20 SD. Moc TOST nie jest mocą CFA.

Diagnostyka: ordinalny model kotwiczący, porównania progów/ładunków i DIF. WLSMV jest kandydatem warunkowym; ULS z tetrachoricznymi korelacjami pierwszego progu jest prototypem, bez skalibrowanych indeksów dopasowania i testów różnicowych. Wybrano projektowo WLSMV warunkowo po kwalifikacji implementacji Python dla planowanych braków i klastrów; nie zastępować niezakwalifikowanym ULS. Adekwatne miary dopasowania i niepewność przed pilotażem. Nie obliczać testów WLSMV z kosztu ULS. Pełny rząd lokalny nie dowodzi globalnej identyfikacji ani niezmienniczości. Nie zakładać równości T2; kotwic nie wybierać według efektu interakcji.

Kontrast latentny T2 między etapami, uśredniony po sekwencjach w mar_t03.py, służy wyłącznie QA. Nie jest różnicą efektów AI. Trzy replikacje, 3/3 CI z prawdą i jeden pełny refit nie kalibrują pokrycia. Nie interpretować średnich błędów z trzech replikacji jako obciążenia populacyjnego. IPW dla całego T2 wymaga poprawnej specyfikacji i dodatniości; nie zastępuje imputacji głównego Y ani ogólnego MAR. Nie tworzyć dalszego estymatora tylko dla zamknięcia roadmapy.

## Warunki ukończenia T03, w kolejności

1. Właściciel: potwierdzić wykonalność i dostępne zasoby dla przyjętego projektowo efektu 0,25 SD oraz warunkowych liczebności 2600 i 1240; autoryzować ewentualny kontakt organizacyjny. Brak wykonalnej próby oznacza DEFER, nie zawyżanie zakładanego efektu.
2. Co najmniej dwóch niezależnych ekspertów: ocena treści, obciążenia czytelniczego, trudności, kotwic, bezpieczeństwa, równoważności proceduralnej i trafności konstruktu. Zatwierdzić kontrolowane warianty form, nie publiczny bank z kluczami. Zmiany tylko uzasadnione uwagami. Wybrać prosty identyfikowalny ordinalny estymator i adekwatną procedurę niepewności, kwalifikować w docelowych warunkach (braki, klastry, grupy). Uzasadnić plan DIF warunku przed badaniem głównym. Nie rozwijać własnego estymatora, jeśli dostępne rozwiązanie spełni wymagania.
3. Formalny pakiet: zatwierdzone materiały pilotażu i osobno badania głównego; ustalone jednostka, administrator, IOD, kontakt, retencja, zasady wycofania, bezpieczeństwo oraz zakres decyzji właściwej komisji. Osobne formularze dla pilotażu bez T1 oraz dla badania z interwencją. Żadnego kontaktu z uczniami przed wymaganymi uprawnieniami i zatwierdzeniami.
4. Dopiero po odrębnej autoryzacji i wymaganych zgodach: pilotaż psychometryczny na niezależnej próbie. Potwierdzony plan liczebności, etyczny i analityczny. Kryteria T02/T03: TOST obu etapów, omega, podłoga/sufit, kappa, obroniona niezmienniczość i DIF. Jeśli zmieniono formy lub marginesy, ponowna ocena i walidacja przed zamrożeniem.
5. Przed badaniem głównym: potwierdzone zasoby i moc dla uzgodnionego efektu, QA docelowego środowiska i procedury (8 wejść T1, bezpieczeństwo, awaria, izolacja ramion), wersje i prerejestracja/zamrożenie analizy przed danymi głównymi, wymagane zgody komisji/instytucji i odrębna autoryzacja właściciela. Zgody uczestników na właściwy zakres uzyskać przed ich udziałem, nie wymagać ich fikcyjnego posiadania na etapie projektowania. Dopiero po rzeczywistym spełnieniu kryterium odbioru T03 zapisać PASS, następnie T04 po dostępności zweryfikowanych danych.

KISS/YAGNI: nie zlecać automatycznie kolejnych symulacji, rozszerzeń ULS, dodatkowych bibliotek, nowych PR ani zmian innych artykułów. Minimalny następny krok: decyzja właściciela i rzeczywista ocena ekspercka/instytucjonalna, z późniejszą kwalifikacją metod tylko w zakresie koniecznym. Zachować PR #143 do wznowienia po nowych dowodach; nie scalać przed spełnieniem obowiązujących warunków naukowych i integracyjnych. Nie wykonano kontaktów ani badań, nie uzyskano zgód. Kontrola spójności opisów i statusów jest jedynym nowym dowodem audytu.
