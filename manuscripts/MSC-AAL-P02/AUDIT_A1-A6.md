# Audyt A1–A6, MSC-AAL-P02

Data: 2026-12-15. Rewizja bazowa: `7c28f3116d5d7d94414ab5b50169b69f4dc0a1ec`. Wersja proponowana: 0.1.14. Recenzja: istotna rewizja.

## Rejestr rzeczywistych zmian

Poniższy rejestr porównuje wiersze źródłowe. Zmiany w obrębie jednego akapitu są grupowane. Priorytet wysoki dla tytułu, abstraktu i terminologii wpływającej na interpretację; pozostałe średni. Nie jest to niezależna walidacja źródeł.

### main.tex

#### main.tex-1: wiersz bazowy 25

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
\title{Redukcja obciążenia poznawczego dzięki kontekstowej adaptacji interfejsu Smart Home}
```

Korekta:
```text
\title{Wpływ adaptacji kontekstowej interfejsu inteligentnego domu na subiektywne wymagania umysłowe użytkownika}
```

#### main.tex-2: wiersz bazowy 29

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
\date{Szkic naukowy, wersja 0.1.13, 2026-12-13}
```

Korekta:
```text
\date{Szkic naukowy, wersja 0.1.14, 2026-12-15}
```

#### main.tex-3: wiersz bazowy 37

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Projekt dotyczy warunków, w których kontekstowa adaptacja interfejsu inteligentnego domu może zmieniać subiektywne wymagania umysłowe użytkownika. Rozpatrzono dwa konkurencyjne mechanizmy: ograniczenie wyszukiwania informacji oraz zwiększenie kosztów ponownej orientacji po zmianach układu. Na podstawie wybranych badań nad adaptacyjnymi menu, ergonomią interfejsów Smart Home i obciążeniem zadaniem przedstawiono prospektywny projekt eksperymentu w symulacji 2D. Proponowane porównanie interfejsu statycznego i adaptacyjnego uwzględnia złożoność zadania, poprawność kontekstu i stabilność kontrolek. Przedstawiono hipotezy, możliwe wskaźniki, plan analiz oraz ograniczenia trafności wnioskowania. Przedstawiono również wyniki technicznej weryfikacji demonstratora 2D i wstępnej analizy precyzji. Nie przeprowadzono badania z uczestnikami; proponowany protokół i punkt końcowy Mental Demand NASA-TLX wymagają zatwierdzenia.
```

Korekta:
```text
Celem projektowanego badania jest oszacowanie wpływu adaptacji kontekstowej interfejsu inteligentnego domu na subiektywne wymagania umysłowe użytkownika. Model teoretyczny uwzględnia dwa konkurencyjne mechanizmy poznawcze: ograniczenie kosztu wyszukiwania informacji oraz zwiększenie kosztu ponownej orientacji po zmianie organizacji interfejsu. Zaproponowano eksperyment wewnątrzosobniczy w schemacie $2\times 2$, obejmujący wariant interfejsu i złożoność zadania. Proponowanym wskaźnikiem pierwszorzędowym jest ocena wymagań umysłowych (Mental Demand) narzędzia NASA-TLX. Wskaźniki drugorzędowe obejmują czas wykonania, liczbę błędów krytycznych oraz ukończenie zadania. Przeprowadzono techniczną weryfikację demonstratora oraz wstępną symulacyjną analizę precyzji estymacji. Wszystkie 29 testów automatycznych zakończyło się powodzeniem. Nie przeprowadzono badania z udziałem uczestników; protokół i miara pierwszorzędowa wymagają zatwierdzenia.
```

#### main.tex-4: wiersz bazowy 41

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text

```

Korekta:
```text
\noindent\textbf{Słowa kluczowe:} inteligentny dom, interfejs adaptacyjny, obciążenie poznawcze, wymagania umysłowe, NASA-TLX, interakcja człowiek--komputer.

```

#### main.tex-5: wiersz bazowy 43

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Interfejsy inteligentnego domu umożliwiają użytkownikowi nadzorowanie urządzeń, odczytywanie stanów otoczenia i wykonywanie czynności związanych z codziennym funkcjonowaniem. Wraz ze wzrostem liczby dostępnych funkcji rosnąć może jednak wysiłek potrzebny do rozpoznania aktualnego stanu systemu, znalezienia odpowiedniego polecenia i oceny skutków działania. Z perspektywy projektowania interakcji problem nie sprowadza się zatem do liczby wyświetlanych elementów. Znaczenie mają również organizacja informacji, przewidywalność zachowania interfejsu oraz zgodność prezentowanych opcji z bieżącym zadaniem użytkownika. Badania ergonomii interfejsów inteligentnego domu uwzględniały już wpływ nawigacji i właściwości kontrolek na wykonanie czynności przez osoby starsze \parencite{ref12}.
```

Korekta:
```text
Interfejsy inteligentnego domu umożliwiają użytkownikowi nadzorowanie urządzeń, odczytywanie stanów otoczenia i wykonywanie czynności związanych z codziennym funkcjonowaniem. Wraz ze wzrostem liczby dostępnych funkcji może jednak wzrastać wysiłek potrzebny do rozpoznania aktualnego stanu systemu, znalezienia odpowiedniego polecenia i oceny skutków działania. Z perspektywy projektowania interakcji problem nie sprowadza się zatem do liczby wyświetlanych elementów. Znaczenie mają również organizacja informacji, przewidywalność zachowania interfejsu oraz zgodność prezentowanych opcji z bieżącym zadaniem użytkownika. Badania ergonomii interfejsów inteligentnego domu uwzględniały już wpływ nawigacji i właściwości kontrolek na wykonanie czynności przez osoby starsze \parencite{ref12}.
```

#### main.tex-6: wiersz bazowy 49

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Korzyści adaptacji mogą współwystępować z kosztami poznawczymi. Przenoszenie elementów sterujących, zmiana kolejności poleceń lub nietrafne rozpoznanie kontekstu mogą utrudniać wykorzystywanie wyuczonych schematów działania. Użytkownik musi wówczas ponownie ustalić, gdzie znajduje się potrzebna funkcja i czy interfejs nadal zachowuje się zgodnie z oczekiwaniami. W rezultacie rozwiązanie, które zmniejsza liczbę widocznych opcji, może jednocześnie zwiększać niepewność i wysiłek ponownej orientacji. Przewidywany efekt adaptacji powinien być zatem traktowany jako zależny od złożoności zadania, poprawności rozpoznania kontekstu i stabilności organizacji interfejsu, a nie jako uniwersalna własność systemów adaptacyjnych. Przesłanek do takiego podejścia dostarczają porównania menu statycznych i adaptacyjnych \parencite{ref02} oraz obserwacje wzrostu odczuwanego obciążenia w niektórych zadaniach starszych użytkowników inteligentnego domu wraz ze wzrostem poziomu inteligencji interfejsu \parencite{ref11}.
```

Korekta:
```text
Korzyści adaptacji mogą współwystępować z kosztami poznawczymi. Przenoszenie elementów sterujących, zmiana kolejności poleceń lub nietrafne rozpoznanie kontekstu mogą utrudniać wykorzystywanie wyuczonych schematów działania. Użytkownik musi wówczas ponownie ustalić, gdzie znajduje się potrzebna funkcja i czy interfejs nadal zachowuje się zgodnie z oczekiwaniami. W rezultacie rozwiązanie, które zmniejsza liczbę widocznych opcji, może jednocześnie zwiększać niepewność i wysiłek ponownej orientacji. Przewidywany efekt adaptacji powinien być zatem traktowany jako zależny od złożoności zadania, poprawności rozpoznania kontekstu i stabilności organizacji interfejsu, a nie jako uniwersalna własność systemów adaptacyjnych. Przesłanek do takiego podejścia dostarczają porównania menu statycznych i adaptacyjnych \parencite{ref02} oraz obserwacje wzrostu odczuwanego obciążenia podczas niektórych zadań wykonywanych przez starszych użytkowników inteligentnego domu wraz ze wzrostem poziomu inteligencji interfejsu \parencite{ref11}.
```

#### main.tex-7: wiersz bazowy 55

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Projekt pozostaje na etapie koncepcyjnym. Nie przeprowadzono w jego ramach udokumentowanego eksperymentu ani nie uzyskano wyników pozwalających ocenić kierunek lub wielkość efektu. Uogólnienie przyszłych ustaleń na osoby starsze, użytkowników o szczególnych potrzebach lub rzeczywiste środowiska wspomaganego zamieszkiwania będzie wymagało odpowiednio dobranych prób i dodatkowej walidacji. Przywołane mechanizmy stanowią uzasadnienie teoretyczne planowanego eksperymentu, a ich znaczenie dla badanej konfiguracji pozostaje pytaniem empirycznym.
```

Korekta:
```text
Projekt pozostaje na etapie koncepcyjnym. Nie przeprowadzono w jego ramach udokumentowanego eksperymentu ani nie uzyskano wyników pozwalających ocenić kierunek lub wielkość efektu. Uogólnienie przyszłych ustaleń na osoby starsze, użytkowników o szczególnych potrzebach lub rzeczywiste środowiska wspomaganego zamieszkiwania będzie wymagało odpowiednio dobranych prób i dodatkowej walidacji. Przywołane mechanizmy stanowią uzasadnienie teoretyczne planowanego eksperymentu, a ich znaczenie dla badanej konfiguracji wymaga weryfikacji empirycznej.
```

#### main.tex-8: wiersz bazowy 71

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
\textcite{ref07} opisują odciążenie poznawcze jako wykorzystanie działań i zasobów zewnętrznych do zmiany wymagań poznawczych czynności. Kontekstowe eksponowanie istotnych funkcji może umożliwiać użytkownikowi korzystanie z informacji dostępnej w środowisku zamiast samodzielnego pamiętania sekwencji operacji. Automatyczne dostosowanie interfejsu nie jest jednak samo w sobie dowodem zachowania polegającego na odciążeniu poznawczym. Weryfikacja tego mechanizmu wymagałaby obserwacji strategii użytkownika oraz porównania wymagań poznawczych przy równoważnych celach zadania.
```

Korekta:
```text
\textcite{ref07} opisują odciążenie poznawcze jako wykorzystanie działań i zasobów zewnętrznych do zmiany wymagań poznawczych czynności. Kontekstowe eksponowanie istotnych funkcji może umożliwiać użytkownikowi korzystanie z informacji dostępnej w środowisku zamiast samodzielnego utrzymywania sekwencji w pamięci operacji. Automatyczne dostosowanie interfejsu nie jest jednak samo w sobie dowodem zachowania polegającego na odciążeniu poznawczym. Weryfikacja tego mechanizmu wymagałaby obserwacji strategii użytkownika oraz porównania wymagań poznawczych przy równoważnych celach zadania.
```

#### main.tex-9: wiersz bazowy 105

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
W projekcie MSC-AAL-P02 istotne jest rozróżnienie kontroli nad sposobem personalizacji od samej obecności personalizacji. Dynamiczne przesuwanie funkcji może ułatwiać dostęp do często używanych poleceń, lecz może też zmieniać poznaną wcześniej strukturę nawigacji. Takie konkurencyjne skutki wymagają eksperymentalnego oddzielenia, zamiast przyjęcia z góry korzystnego kierunku efektu.
```

Korekta:
```text
W projekcie MSC-AAL-P02 istotne jest rozróżnienie kontroli nad sposobem personalizacji od samej obecności personalizacji. Dynamiczne przesuwanie funkcji może ułatwiać dostęp do często używanych poleceń, lecz może też zmieniać poznaną wcześniej strukturę nawigacji. Takie konkurencyjne skutki wymagają eksperymentalnego oddzielenia, zamiast zakładania z góry korzystnego kierunku efektu.
```

#### main.tex-10: wiersz bazowy 115

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
\textcite{ref11} analizowali projekt interfejsu inteligentnego domu z uwzględnieniem wieku użytkownika, rodzaju zadania i poziomu inteligencji interfejsu. W ich badaniu wyższy poziom inteligencji interfejsu wiązał się ze wzrostem odczuwanego obciążenia podczas niektórych zadań wykonywanych przez starszych użytkowników. Wynik ten wskazuje, że stopień automatyzacji należy interpretować łącznie z charakterem czynności i właściwościami użytkowników. Sama etykieta interfejsu jako inteligentnego nie pozwala przewidzieć wielkości ani kierunku obciążenia.
```

Korekta:
```text
\textcite{ref11} analizowali projekt interfejsu inteligentnego domu z uwzględnieniem wieku użytkownika, rodzaju zadania i poziomu inteligencji interfejsu. W ich badaniu wyższy poziom inteligencji interfejsu wiązał się ze wzrostem odczuwanego obciążenia podczas niektórych zadań wykonywanych przez starszych użytkowników. Wynik ten wskazuje, że stopień automatyzacji należy interpretować łącznie z charakterem czynności i właściwościami użytkowników. Sama określenie interfejsu jako inteligentnego nie pozwala przewidzieć wielkości ani kierunku zmian obciążenia.
```

#### main.tex-11: wiersz bazowy 121

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
\textcite{ref12} przeprowadzili badania interfejsów Smart Home adresowanych do starszych użytkowników. Porównywali między innymi kierunek przewijania, styl przycisków i ich wielkość, uwzględniając wskaźniki zachowania, okulografię oraz oceny subiektywne. W badanych konfiguracjach korzystniejsze były między innymi pionowe przewijanie oraz określone proste style przycisków. Uzyskane wyniki dotyczą jednak właściwości układu i elementów sterowania, nie zaś dynamicznego przekształcania struktury interfejsu w odpowiedzi na zmienny kontekst zadania.
```

Korekta:
```text
\textcite{ref12} przeprowadzili badania interfejsów Smart Home przeznaczonych dla starszych użytkowników. Porównywali między innymi kierunek przewijania, styl przycisków i ich wielkość, uwzględniając wskaźniki zachowania, okulografię oraz oceny subiektywne. W badanych konfiguracjach korzystniejsze były między innymi pionowe przewijanie oraz określone proste style przycisków. Uzyskane wyniki dotyczą jednak właściwości układu i elementów sterowania, nie zaś dynamicznego przekształcania struktury interfejsu w odpowiedzi na zmienny kontekst zadania.
```

#### main.tex-12: wiersz bazowy 144

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
\item[PB1.] Czy poprawna kontekstowo adaptacja przy zachowaniu stabilności kluczowych kontrolek zmniejsza deklarowane wymagania umysłowe względem interfejsu statycznego?
```

Korekta:
```text
\item[PB1.] Czy adaptacja zgodna z kontekstem zadania przy zachowaniu stabilności kluczowych kontrolek zmniejsza deklarowane wymagania umysłowe względem interfejsu statycznego?
```

#### main.tex-13: wiersz bazowy 159

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
\item[H2.] $\Delta_{\mathrm{zloz}}-\Delta_{\mathrm{proste}}<0$. Korzyść adaptacji jest większa w scenariuszach złożonych niż prostych. Hipoteza dotyczy interakcji, nie odrębnego testowania istotności w każdym poziomie złożoności.
```

Korekta:
```text
\item[H2.] $\Delta_{\mathrm{zloz}}-\Delta_{\mathrm{proste}}<0$. Korzyść adaptacji jest większa w scenariuszach złożonych niż prostych. Hipoteza dotyczy interakcji, nie odrębnego testowania istotności na każdym poziomie złożoności.
```

#### main.tex-14: wiersz bazowy 164

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Kontrasty H3a i H3b, łącznie odpowiadające hipotezie H3, wymagają porównywalnych scenariuszy i zachowania pozostałych właściwości prezentacji. Bez odpowiedniej manipulacji dany kontrast nie będzie testowalny potwierdzająco. H1 jest jedyną hipotezą pierwszorzędową; H2 jest drugorzędowa, z nominalnym 95-procentowym przedziałem ufności bez odrębnej deklaracji potwierdzenia. H3a i H3b pozostają poza eksperymentem podstawowym.
```

Korekta:
```text
Kontrasty H3a i H3b, łącznie odpowiadające hipotezie H3, wymagają porównywalnych scenariuszy i zachowania pozostałych właściwości prezentacji. Bez odpowiedniej manipulacji dany kontrast nie będzie możliwe jego testowanie w analizie konfirmacyjnej. H1 jest jedyną hipotezą pierwszorzędową; H2 jest drugorzędowa, z nominalnym 95-procentowym przedziałem ufności bez odrębnej deklaracji potwierdzenia. H3a i H3b pozostają poza eksperymentem podstawowym.
```

#### main.tex-15: wiersz bazowy 166

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Przewidywania H1 i H2 wynikają z postulowanej oszczędności wyszukiwania oraz ograniczeń zasobów poznawczych \parencite{ref01,ref10}. Przewidywania H3a i H3b nawiązują do badań nad trafnością i przewidywalnością adaptacji oraz zachowaniem położenia elementów menu \parencite{ref05,ref03}. Kierunek efektu w inteligentnym domu pozostaje jednak hipotezą. Konkurencyjne wyjaśnienie H1 zakłada, że koszt orientacji przewyższy oszczędność wyszukiwania. W przypadku H2 większa złożoność może nasilać niekorzystny wpływ adaptacji. W przypadku H3 użytkownik może kompensować utrudnienia kosztem czasu bez zwiększenia deklarowanych wymagań umysłowych. Dla PB4 nie zakłada się obligatoryjnej zgodności wszystkich miar ani dodatkowej hipotezy potwierdzającej.
```

Korekta:
```text
Przewidywania H1 i H2 wynikają z postulowanej oszczędności wyszukiwania oraz ograniczeń zasobów poznawczych \parencite{ref01,ref10}. Przewidywania H3a i H3b nawiązują do badań nad trafnością i przewidywalnością adaptacji oraz zachowaniem położenia elementów menu \parencite{ref05,ref03}. Kierunek efektu w inteligentnym domu pozostaje jednak hipotezą. Konkurencyjne wyjaśnienie H1 zakłada, że koszt orientacji przewyższy oszczędność wyszukiwania. W przypadku H2 większa złożoność może nasilać niekorzystny wpływ adaptacji. W przypadku H3 użytkownik może kompensować utrudnienia kosztem czasu bez zwiększenia deklarowanych wymagań umysłowych. Dla PB4 nie zakłada się koniecznej zgodności wszystkich miar ani dodatkowej hipotezy potwierdzającej.
```

#### main.tex-16: wiersz bazowy 184

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Przyjęto projektowo punkt końcowy, estymand, zasady obsługi braków, minimalną różnicę praktyczną 5 punktów i planistyczną liczebność. Ostateczne N oraz zamrożenie protokołu wymagają kalibracji i wymaganych zgód. Wyniki symulacji nie będą samodzielnym dowodem skuteczności w rzeczywistym mieszkaniu ani w populacji klinicznej.
```

Korekta:
```text
Przyjęto projektowo punkt końcowy, estymand, zasady obsługi braków, minimalną różnicę praktyczną 5 punktów i wstępną liczebność próby. Ostateczne N oraz zamrożenie protokołu wymagają kalibracji oraz uzyskania odpowiednich zgód. Wyniki symulacji nie będą samodzielnym dowodem skuteczności w rzeczywistym mieszkaniu ani w populacji klinicznej.
```

#### main.tex-17: wiersz bazowy 190

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Planowane badanie wewnątrzosobnicze $2\times2$ w symulacji 2D obejmuje jedną sesję i cztery oceniane próby na osobę. Wariant A wyróżnia właściwą kontrolkę bez zmiany układu, treści ani ścieżki, S pozostaje neutralny. Osiem slotów powstaje przez skrzyżowanie czterech sekwencji Williamsa i dwóch rotacji scenariuszy. Przed pomiarem losuje się permutacje pełnych bloków ośmiu slotów; w ostatnim bloku czterech osób losuje się z góry jeden slot na każdą sekwencję Williamsa i po dwa na każdą rotację; scenariusz nie powtarza się u tej samej osoby. Trening obu interfejsów odbywa się na odrębnych zadaniach, z resetem między próbami i stałą przerwą 30 s.
```

Korekta:
```text
Planowane badanie wewnątrzosobnicze $2\times2$ w symulacji 2D obejmuje jedną sesję i cztery oceniane próby na osobę. Wariant A wyróżnia właściwą kontrolkę bez zmiany układu, treści ani ścieżki, S pozostaje neutralny. Osiem slotów powstaje przez skrzyżowanie czterech sekwencji Williamsa i dwóch rotacji scenariuszy. Przed pomiarem losuje się permutacje pełnych bloków ośmiu slotów; w ostatnim bloku czterech osób losuje się z góry jeden slot na każdą sekwencję Williamsa i po dwa na każdą rotację; scenariusz nie powtarza się u tej samej osoby. Trening obu interfejsów odbywa się na odrębnych zadaniach, z przywracaniem stanu początkowego między próbami i stałą przerwą 30~s.
```

#### main.tex-18: wiersz bazowy 200

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Pilotaż obejmie 20 osób niezależnych od próby głównej (dwie lub trzy na slot, 80 planowanych prób). Punktem odniesienia jest 48 kompletnych uczestników badania głównego i planistyczna rekrutacja 60 osób (siedem pełnych bloków i cztery zrównoważone sloty). Finalne N ustala się przed zamrożeniem na podstawie pilotażu i symulacji modelu docelowego. Nie są to dane empiryczne ani zatwierdzona finalna liczebność.
```

Korekta:
```text
Pilotaż obejmie 20 osób niezależnych od próby głównej (dwie lub trzy na slot, 80 planowanych prób). Punktem odniesienia są kompletne dane 48 uczestników badania głównego i planowana rekrutacja 60 osób (siedem pełnych bloków i cztery zrównoważone sloty). Ostateczną liczebność próby ustala się przed zamrożeniem na podstawie pilotażu i symulacji modelu docelowego. Nie są to dane empiryczne ani zatwierdzona ostateczna liczebność próby.
```

#### main.tex-19: wiersz bazowy 206

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Główną zmienną niezależną jest wariant interfejsu. W S wszystkie funkcje mają neutralną prezentację. W A funkcja zgodna z jawną regułą stanu i celu zostaje wyróżniona bez przemieszczania kontrolek, ukrywania funkcji ani skracania ścieżki nawigacji. Treść, geometria, dostępność działań i stany początkowe są identyczne dla porównywanych wariantów scenariusza.
```

Korekta:
```text
Główną zmienną niezależną jest wariant interfejsu. W S wszystkie funkcje są prezentowane w sposób neutralny. W A funkcja zgodna z jawną regułą stanu i celu zostaje wyróżniona bez przemieszczania kontrolek, ukrywania funkcji ani skracania ścieżki nawigacji. Treść, geometria, dostępność działań i stany początkowe są identyczne dla porównywanych wariantów scenariusza.
```

#### main.tex-20: wiersz bazowy 216

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Przewidywany eksperyment nie wymaga z definicji EEG, okulografii, kamer ani czujników biometrycznych. Ewentualne użycie takich urządzeń stanowiłoby osobną decyzję metodologiczną, wymagającą wskazania uzasadnienia, walidacji technicznej i dodatkowej oceny prywatności. Nie deklaruje się dostępności ani zweryfikowanego działania żadnego urządzenia pomiarowego.
```

Korekta:
```text
Przewidywany eksperyment nie wymaga z definicji EEG, okulografii, kamer ani czujników biometrycznych. Ewentualne użycie takich urządzeń stanowiłoby osobną decyzję metodologiczną, wymagającą przedstawienia uzasadnienia, walidacji technicznej i dodatkowej oceny prywatności. Nie deklaruje się dostępności ani zweryfikowanego działania żadnego urządzenia pomiarowego.
```

#### main.tex-21: wiersz bazowy 222

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Proponowany punkt końcowy to ocena \textit{mental demand} NASA-TLX \parencite{ref06} w skali 0--100 co 5 punktów, bezpośrednio po każdej rozpoczętej próbie, również nieukończonej, o ile uczestnik chce i może odpowiedzieć. Pomiar poprzedza informację zwrotną. Polskie brzmienie i kotwice skali należy zweryfikować na podstawie źródła, a przy braku odpowiedniej wersji udokumentować tłumaczenie i weryfikację dwujęzyczną. Nie deklaruje się walidacji językowej bez dowodu ani nie oblicza globalnego NASA-TLX. Oceny nie utożsamia się z całym obciążeniem poznawczym.
```

Korekta:
```text
Proponowany punkt końcowy to ocena \textit{mental demand} NASA-TLX \parencite{ref06} w skali 0--100 co 5 punktów, bezpośrednio po każdej rozpoczętej próbie, również nieukończonej, o ile uczestnik chce i może odpowiedzieć. Pomiar poprzedza informację zwrotną. Polskie brzmienie i kotwice skali należy zweryfikować na podstawie źródła, a przy braku odpowiedniej wersji udokumentować tłumaczenie i weryfikację dwujęzyczną. Nie deklaruje się walidacji językowej bez dowodu ani nie oblicza ogólnego wyniku NASA-TLX. Oceny nie utożsamia się z całym obciążeniem poznawczym.
```

#### main.tex-22: wiersz bazowy 226

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Sukces oznacza osiągnięcie uprzednio określonego stanu docelowego. Błąd krytyczny to działanie naruszające jawny zakaz bezpieczeństwa scenariusza; ponowne naruszenie liczy się osobno. Czas ekspozycji mierzy się zegarem monotonicznym od udostępnienia interfejsu do zakończenia próby. Czas do celu jest obserwowany przy sukcesie; limit administracyjny oznacza cenzurowanie prawostronne, a awaria i rezygnacja są odrębnymi zdarzeniami. Limity pilotażowe wynoszą 60 s dla zadań prostych i 180 s dla złożonych, identycznie dla S/A. Przed badaniem głównym można je wydłużyć na podstawie połączonych S/A czasów i niepowodzeń, zaokrąglając w górę do 15 s, bez skracania poniżej wartości pilotażowych. Awaria, limit czasu, dobrowolne przerwanie i brak odpowiedzi mają odrębne kody. Rejestr zdarzeń zawiera identyfikatory warunku i scenariusza bez danych identyfikacyjnych uczestnika. Pilotaż wymaga odpowiednich zgód.
```

Korekta:
```text
Sukces oznacza osiągnięcie uprzednio określonego stanu docelowego. Błąd krytyczny to działanie naruszające jawny zakaz bezpieczeństwa scenariusza; ponowne naruszenie liczy się osobno. Czas ekspozycji mierzy się zegarem monotonicznym od udostępnienia interfejsu do zakończenia próby. Czas do celu jest obserwowany przy sukcesie; limit administracyjny oznacza cenzurowanie prawostronne, a awaria i rezygnacja są odrębnymi zdarzeniami. Limity pilotażowe wynoszą 60~s dla zadań prostych i 180~s dla złożonych, identycznie dla S/A. Przed badaniem głównym można je wydłużyć na podstawie połączonych S/A czasów i niepowodzeń, zaokrąglając w górę do 15~s, bez skracania poniżej wartości pilotażowych. Awaria, limit czasu, dobrowolne przerwanie i brak odpowiedzi mają odrębne kody. Rejestr zdarzeń zawiera identyfikatory warunku i scenariusza bez danych identyfikacyjnych uczestnika. Pilotaż wymaga odpowiednich zgód.
```

#### main.tex-23: wiersz bazowy 232

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Po uzyskaniu odpowiednich rozstrzygnięć etycznych i organizacyjnych uczestnik otrzyma informację o badaniu, warunkach udziału i zasadach przetwarzania danych. Po udokumentowaniu świadomej zgody zostaną zebrane wyłącznie niezbędne informacje dotyczące doświadczenia z interfejsami oraz potrzeb dostępnościowych. Następnie przewiduje się jednakowe przeszkolenie w korzystaniu z obu wariantów i krótki zestaw zadań treningowych, które nie wejdą do analizy głównej.
```

Korekta:
```text
Po uzyskaniu odpowiednich rozstrzygnięć etycznych i organizacyjnych uczestnik otrzyma informację o badaniu, warunkach udziału i zasadach przetwarzania danych. Po udokumentowaniu świadomej zgody zostaną zebrane wyłącznie niezbędne informacje dotyczące doświadczenia z interfejsami oraz potrzeb związanych z dostępnością. Następnie przewiduje się jednakowe przeszkolenie w korzystaniu z obu wariantów i krótki zestaw zadań treningowych, które nie wejdą do analizy głównej.
```

#### main.tex-24: wiersz bazowy 234

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Uczestnik wykona cztery próby w jednej sesji, w kolejności przypisanej według schematu kontrbalansowania. Po każdej rozpoczętej próbie ocena poprzedza informację zwrotną, również po przerwaniu, jeśli uczestnik chce i może odpowiedzieć. Między próbami przewidziano 30 s przerwy. W pilotażu wymaga się poprawnej parafrazy instrukcji i kierunku skali przez co najmniej 18 z 20 osób, co najmniej 90\% sukcesów i dostępnych ocen w rozpoczętych próbach oraz braku utraty rekordów. Wynik poniżej 80\% sukcesu lub dostępnych ocen w komórce wymaga korekty i ponownej oceny. Różnice scenariuszy wewnątrz poziomu przy równych wagach S/A porównuje się opisowo z roboczymi marginesami 10 pkt Mental Demand i 20 punktów procentowych ukończenia; przekroczenie inicjuje przegląd, nie selekcję według H1. Raportuje się niepewność i efekty podłogi/sufitu; pilotaż nie dowodzi równoważności.
```

Korekta:
```text
Uczestnik wykona cztery próby w jednej sesji, w kolejności przypisanej według schematu kontrbalansowania. Po każdej rozpoczętej próbie ocena poprzedza informację zwrotną, również po przerwaniu, jeśli uczestnik chce i może odpowiedzieć. Między próbami przewidziano 30~s przerwy. W pilotażu wymaga się poprawnej parafrazy instrukcji i kierunku skali przez co najmniej 18 z 20 osób, co najmniej 90\% sukcesów i dostępnych ocen w rozpoczętych próbach oraz braku utraty rekordów. Wynik poniżej 80\% sukcesu lub dostępnych ocen w komórce wymaga korekty i ponownej oceny. Różnice scenariuszy wewnątrz poziomu przy równych wagach S/A porównuje się opisowo z roboczymi marginesami 10 pkt Mental Demand i 20 punktów procentowych ukończenia; przekroczenie inicjuje przegląd, nie selekcję według H1. Raportuje się niepewność i efekt podłogowy i efekt sufitowy; pilotaż nie dowodzi równoważności.
```

#### main.tex-25: wiersz bazowy 240

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Przed rekrutacją należy ustalić, czy projekt wymaga opinii właściwej komisji etycznej oraz jakie zgody i obowiązki prawne są niezbędne w danej jednostce. Brak potwierdzonego rozstrzygnięcia nie może być przedstawiany jako uzyskana zgoda. Uczestnictwo powinno być dobrowolne, z możliwością przerwania zadania bez negatywnych konsekwencji. Instrukcje muszą ograniczać presję osiągnięć i uwzględniać ryzyko zmęczenia, frustracji oraz niedostępności interfejsu.
```

Korekta:
```text
Przed rekrutacją należy ustalić, czy projekt wymaga opinii właściwej komisji etycznej oraz jakie zgody i obowiązki prawne są niezbędne w danej jednostce. Brak potwierdzonego rozstrzygnięcia nie może być przedstawiany jako uzyskana zgoda. Uczestnictwo powinno być dobrowolne, z możliwością przerwania zadania bez negatywnych konsekwencji. Instrukcje muszą ograniczać presję na osiągnięcie dobrego wyniku i uwzględniać ryzyko zmęczenia, frustracji oraz niedostępności interfejsu.
```

#### main.tex-26: wiersz bazowy 252

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Jednostką obserwacji będzie wykonanie określonego scenariusza przez uczestnika w przypisanym wariancie interfejsu. Dane uzyskane od tej samej osoby oraz z tego samego scenariusza nie mogą być traktowane jako niezależne powtórzenia. Przed analizą należy połączyć dzienniki interakcji z ocenami subiektywnymi za pomocą pseudonimowych identyfikatorów uczestnika, scenariusza, warunku i kolejności wykonania. Kontrola jakości powinna obejmować kompletność znaczników czasu, jednoznaczność przypisania warunku, poprawność zapisu ocen i zgodność logów ze specyfikacją symulatora.
```

Korekta:
```text
Jednostką obserwacji będzie wykonanie określonego scenariusza przez uczestnika w przypisanym wariancie interfejsu. Dane uzyskane od tej samej osoby oraz z tego samego scenariusza nie mogą być traktowane jako niezależne powtórzenia. Przed analizą należy połączyć dzienniki interakcji z ocenami subiektywnymi za pomocą pseudonimizowanych identyfikatorów uczestnika, scenariusza, warunku i kolejności wykonania. Kontrola jakości powinna obejmować kompletność znaczników czasu, jednoznaczność przypisania warunku, poprawność zapisu ocen i zgodność logów ze specyfikacją symulatora.
```

#### main.tex-27: wiersz bazowy 254

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Plan czyszczenia danych należy opracować przed poznaniem efektów porównania. Powinien rozróżniać nieukończenie zadania, brak odpowiedzi kwestionariuszowej, awarię techniczną i przerwanie udziału. Przekroczenia czasu i błędy wykonania nie mogą być automatycznie usuwane tylko dlatego, że stanowią niekorzystne wyniki. Liczebności obserwacji i przyczyny wyłączeń będą raportowane oddzielnie dla uczestników, zadań i warunków.
```

Korekta:
```text
Plan czyszczenia danych należy opracować przed poznaniem efektów porównania. Powinien rozróżniać nieukończenie zadania, brak odpowiedzi na pytanie kwestionariusza, awarię techniczną i przerwanie udziału. Przekroczenia czasu i błędy wykonania nie mogą być automatycznie usuwane tylko dlatego, że stanowią niekorzystne wyniki. Liczebności obserwacji i przyczyny wyłączeń będą raportowane oddzielnie dla uczestników, zadań i warunków.
```

#### main.tex-28: wiersz bazowy 260

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Proponowanym wynikiem pierwszorzędowym jest ocena wymagań umysłowych NASA-TLX (\textit{mental demand}, 0--100). Estymand stanowi średnia różnica A minus S dla przypisanych prób przy prawidłowej adaptacji i stabilnym układzie. Ujemny kontrast oznacza niższe deklarowane wymagania umysłowe, nie automatycznie niższe całe obciążenie poznawcze. Wersja językowa narzędzia pozostaje do zatwierdzenia.
```

Korekta:
```text
Proponowanym wynikiem pierwszorzędowym jest ocena wymagań umysłowych NASA-TLX (\textit{mental demand}, 0--100). Estymand stanowi średnia różnica A minus S dla przypisanych prób przy prawidłowej adaptacji i stabilnym układzie. Ujemny kontrast oznacza niższe deklarowane wymagania umysłowe, nie automatycznie mniejsze ogólne obciążenie poznawcze. Wersja językowa narzędzia pozostaje do zatwierdzenia.
```

#### main.tex-29: wiersz bazowy 283

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Zmienna $a$ przyjmuje wartość 1 w A i 0 w S, a $c$ wartość 1 dla scenariusza złożonego i 0 dla prostego. Wektor $\boldsymbol{x}$ zawiera okres, sekwencję, doświadczenie oraz kontrasty scenariuszy wewnątrz poziomu. Składniki $u_i$ i $b_i$ są niezależnymi losowymi efektami uczestnika (wyraz wolny i nachylenie A), a $\varepsilon_{ijk}$ błędem warunkowym. H1 wynosi $\beta_A+\beta_{AC}/2$, H2 wynosi $\beta_{AC}$. W modelu porządkowym kontrasty wyznacza się na skali przewidywanych wyników po standaryzacji.
```

Korekta:
```text
Zmienna $a$ przyjmuje wartość 1 w A i 0 w S, a $c$ wartość 1 dla scenariusza złożonego i 0 dla prostego. Wektor $\boldsymbol{x}$ zawiera okres, sekwencję, doświadczenie oraz kontrasty scenariuszy wewnątrz poziomu. Składniki $u_i$ i $b_i$ są niezależnymi losowymi efektami uczestnika (wyraz wolny i nachylenie A), a $\varepsilon_{ijk}$ błędem warunkowym. Kontrast odpowiadający H1 wynosi $\beta_A+\beta_{AC}/2$, kontrast odpowiadający H2 wynosi $\beta_{AC}$. W modelu porządkowym kontrasty wyznacza się na skali przewidywanych wyników po standaryzacji.
```

#### main.tex-30: wiersz bazowy 285

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Stosuje się REML i przedziały z korektą stopni swobody Satterthwaite'a lub jawnie opisaną alternatywą z bootstrapem uczestników z zachowaniem bloków przydziału. Przy osobliwości lub braku zbieżności upraszcza się model do losowego wyrazu wolnego uczestnika; jeśli nadal nieidentyfikowalny, raportuje się ten fakt i prosty kontrast D na kompletnych uczestnikach jako analizę ograniczoną. Reguła nie zależy od kierunku efektu ani istotności.
```

Korekta:
```text
Stosuje się REML i przedziały z korektą stopni swobody Satterthwaite'a lub jawnie opisaną alternatywą z bootstrapem uczestników z zachowaniem bloków przydziału. Przy osobliwości lub braku zbieżności upraszcza się model do losowego wyrazu wolnego uczestnika; jeżeli model nadal jest nieidentyfikowalny, raportuje się ten fakt i prosty kontrast D na danych uczestników z kompletnymi obserwacjami jako analizę ograniczoną. Reguła nie zależy od kierunku efektu ani istotności.
```

#### main.tex-31: wiersz bazowy 289

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Ukończenie i błędy krytyczne raportuje się z licznikami, mianownikami i niepewnością uwzględniającą zależność wewnątrz uczestnika. Czas ekspozycji i czas do celu pozostają osobnymi zmiennymi; czas wśród sukcesów ma charakter opisu warunkowego. Logi nawigacji są eksploracyjne.
```

Korekta:
```text
Ukończenie i błędy krytyczne raportuje się z licznikami, mianownikami i niepewnością uwzględniającą zależność wewnątrz uczestnika. Czas ekspozycji i czas do celu pozostają osobnymi zmiennymi; czas wykonania w próbach zakończonych powodzeniem ma charakter opisu warunkowego. Logi nawigacji są eksploracyjne.
```

#### main.tex-32: wiersz bazowy 293

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Dla ukończenia zadania proponuje się logistyczny model mieszany oraz raportowanie standaryzowanej różnicy prawdopodobieństw. Dla liczby błędów należy rozważyć model Poissona lub ujemny dwumianowy w zależności od dyspersji, z jasno określoną jednostką ekspozycji. Czas do osiągnięcia celu powinien uwzględniać administracyjny limit czasu jako cenzurowanie prawostronne, jeśli założenia analizy czasu do zdarzenia są spełnione. Rezygnację, awarię i trwałe niepowodzenie należy odróżnić od takiego cenzurowania. Analiza czasu wyłącznie w ukończonych próbach będzie opisem warunkowym, a nie efektem dla wszystkich przypisanych prób.
```

Korekta:
```text
Dla ukończenia zadania proponuje się logistyczny model mieszany oraz raportowanie standaryzowanej różnicy prawdopodobieństw. Dla liczby błędów należy rozważyć model Poissona lub model regresji z ujemnym rozkładem dwumianowym w zależności od dyspersji, z jasno określoną jednostką ekspozycji. Czas do osiągnięcia celu powinien uwzględniać administracyjny limit czasu jako cenzurowanie prawostronne, jeśli założenia analizy czasu do zdarzenia są spełnione. Rezygnację, awarię i trwałe niepowodzenie należy odróżnić od takiego cenzurowania. Analiza czasu wyłącznie w ukończonych próbach będzie opisem warunkowym, a nie efektem dla wszystkich przypisanych prób.
```

#### main.tex-33: wiersz bazowy 295

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Model główny wykorzystuje wszystkie dostępne oceny z przypisanych, rozpoczętych prób przy założeniu MAR. Wrażliwość ocenia się modelem porządkowym, wielokrotną imputacją z przesunięciem brakujących ocen A względem S o $\pm5$ i $\pm10$ punktów (obcięcie do 0--100) oraz kontrastem D na kompletnych uczestnikach. Raportuje się przyczyny i częstość braków. Brak oceny nie jest zerem, a nieukończenie nie oznacza automatycznie braku oceny.
```

Korekta:
```text
Model główny wykorzystuje wszystkie dostępne oceny z przypisanych, rozpoczętych prób przy założeniu MAR. Wrażliwość ocenia się modelem porządkowym, wielokrotną imputacją z przesunięciem brakujących ocen A względem S o $\pm5$ i $\pm10$ punktów (obcięcie do 0--100) oraz kontrastem D na danych uczestników z kompletnymi obserwacjami. Raportuje się przyczyny i częstość braków. Brak oceny nie jest zerem, a nieukończenie nie oznacza automatycznie braku oceny.
```

#### main.tex-34: wiersz bazowy 299

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Dla pierwszorzędowego kontrastu przewiduje się przedstawienie oszacowania, przedziału ufności i oceny jego znaczenia praktycznego. Poziom błędu pierwszego rodzaju, ewentualną procedurę korekty wielokrotności oraz zasady interpretacji hipotez drugorzędowych należy określić przed rozpoczęciem badań. Brak statystycznej istotności nie będzie stanowił potwierdzenia równoważności. Analizy eksploracyjne powinny być jednoznacznie oznaczone, a wszystkie odstępstwa od planu udokumentowane.
```

Korekta:
```text
Dla pierwszorzędowego kontrastu przewiduje się przedstawienie oszacowania, przedziału ufności i oceny jego znaczenia praktycznego. Poziom błędu pierwszego rodzaju, ewentualną procedurę korekty wielokrotności oraz zasady interpretacji hipotez drugorzędowych należy określić przed rozpoczęciem badań. Brak istotności statystycznej nie będzie stanowił potwierdzenia równoważności. Analizy eksploracyjne powinny być jednoznacznie oznaczone, a wszystkie odstępstwa od planu udokumentowane.
```

#### main.tex-35: wiersz bazowy 317

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
W izolowanym środowisku Ubuntu z Tk/Xvfb wykonano 29 z 29 automatycznych testów zakończonych powodzeniem, bez pominięć, zarówno na rewizji roboczej, jak i integracyjnej z 10 grudnia 2026 r. (przebieg CI 48560749283, identyfikatory zadań 149202106202 i 149202105460). Wynik dotyczy oprogramowania, nie kwalifikacji stanowiska badawczego.
```

Korekta:
```text
W izolowanym środowisku Ubuntu z Tk/Xvfb wszystkie 29 testów automatycznych zakończyło się powodzeniem, bez pominięć, zarówno na rewizji roboczej, jak i integracyjnej z 10 grudnia 2026 r. (przebieg CI 48560749283, identyfikatory zadań 149202106202 i 149202105460). Wynik dotyczy oprogramowania, nie kwalifikacji stanowiska badawczego.
```

#### main.tex-36: wiersz bazowy 319

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
W zachowanym zbiorze 480 czasów kroków technicznych mediany w ośmiu komórkach scenariusz--wariant wynosiły od 2,216 do 2,451 ms, a percentyle 95. (metoda najbliższej rangi) od 2,816 do 3,389 ms. Różnice median A minus S wyniosły odpowiednio $-0{,}055$, $0{,}142$, $0{,}034$ i $-0{,}031$ ms dla prostego oświetlenia, prostej wentylacji, złożonego oświetlenia i złożonej wentylacji. Są to wcześniej zarejestrowane czasy programowe, nie pomiary reakcji człowieka. Brak pełnego manifestu i znaczników poszczególnych odcinków uniemożliwia przypisanie ich do fizycznej latencji lub formalną kwalifikację stanowiska.
```

Korekta:
```text
W zachowanym zbiorze 480 czasów kroków technicznych mediany w ośmiu komórkach scenariusz--wariant wynosiły od 2,216 do 2,451~ms, a 95. percentyle (metoda najbliższej rangi) od 2,816 do 3,389~ms. Różnice median A minus S wyniosły odpowiednio $-0{,}055$, $0{,}142$, $0{,}034$ i $-0{,}031$ ms dla prostego oświetlenia, prostej wentylacji, złożonego oświetlenia i złożonej wentylacji. Są to wcześniej zarejestrowane czasy programowe, nie pomiary reakcji człowieka. Brak pełnego manifestu i znaczników poszczególnych odcinków uniemożliwia przypisanie ich do fizycznej latencji lub formalną kwalifikację stanowiska.
```

#### main.tex-37: wiersz bazowy 323

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Dla kompletnych obserwacji przyjęto uproszczony kontrast uczestnika równy średniej różnic A minus S w obu poziomach złożoności. W symulacji rozkładu wariancji tego kontrastu (20\,000 iteracji na kombinację, ziarno 20261209) przy hipotetycznym odchyleniu standardowym 15 punktów i 48 kompletnych uczestnikach mediana oraz 90. percentyl połowy szerokości 95-procentowego przedziału ufności wyniosły 4,32 i 4,91 punktu. Przy odchyleniu standardowym 20 punktów nawet 64 kompletne obserwacje uczestników dawały 90. percentyl 5,55 punktu. Nie są to dane uczestników, oszacowania efektu ani zatwierdzone liczebności próby. Próg 5 punktów przyjęto następnie jako roboczą różnicę projektową i cel precyzji, nie zwalidowaną granicę kliniczną. Symulacja zakłada niezależne normalne kontrasty, kompletność danych i nie obejmuje pełnej struktury modelu mieszanego.
```

Korekta:
```text
Dla kompletnych obserwacji przyjęto uproszczony kontrast uczestnika równy średniej różnic A minus S w obu poziomach złożoności. W symulacji rozkładu wariancji tego kontrastu (20\,000 iteracji na kombinację, ziarno 20261209) przy hipotetycznym odchyleniu standardowym 15 punktów i kompletnych danych 48 uczestników mediana oraz 90. percentyl połowy szerokości 95-procentowego przedziału ufności wyniosły 4,32 i 4,91 punktu. Przy odchyleniu standardowym 20 punktów nawet 64 kompletne obserwacje uczestników dawały 90. percentyl 5,55 punktu. Nie są to dane uczestników, oszacowania efektu ani zatwierdzone liczebności próby. Próg 5 punktów przyjęto następnie jako roboczą różnicę projektową i cel precyzji, nie zwalidowaną granicę kliniczną. Symulacja zakłada niezależne normalne kontrasty, kompletność danych i nie obejmuje pełnej struktury modelu mieszanego.
```

#### main.tex-38: wiersz bazowy 329

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Artykuł pozostaje szkicem koncepcyjnym (IDEA / SOURCE\_PLANNED\_ARTICLE). Nie udokumentowano obserwacji uczestników, kwalifikacji docelowego stanowiska, zamrożenia protokołu ani wymaganych zgód. Kwalifikacja wymaga 30 prób technicznych i 5 rozgrzewkowych na parę scenariusz--wariant, p95 callback--idle nie więcej niż 50 ms, bezwzględnej różnicy median A--S nie więcej niż 10 ms w każdym scenariuszu, zera utraconych rekordów oraz wiarygodnego pomiaru fizycznego z budżetem błędu nie większym niż 100 ms (10\% roboczej różnicy czasu 1 s). Wyniki historyczne nie zastępują tej kwalifikacji. Nie ma podstaw do oszacowania efektu adaptacji na Mental Demand, błędy lub czas wykonania przez użytkownika ani do rozstrzygnięcia H1 i H2.
```

Korekta:
```text
Artykuł pozostaje szkicem koncepcyjnym (IDEA / SOURCE\_PLANNED\_ARTICLE). Nie udokumentowano obserwacji uczestników, kwalifikacji docelowego stanowiska, zamrożenia protokołu ani wymaganych zgód. Kwalifikacja wymaga 30 prób technicznych i 5 rozgrzewkowych na parę scenariusz--wariant, p95 callback--idle nie więcej niż 50~ms, bezwzględnej różnicy median A--S nie więcej niż 10~ms w każdym scenariuszu, zera utraconych rekordów oraz wiarygodnego pomiaru fizycznego z budżetem błędu nie większym niż 100~ms (10\% roboczej różnicy czasu 1~s). Wyniki historyczne nie zastępują tej kwalifikacji. Nie ma podstaw do oszacowania wpływu adaptacji na wymagania umysłowe (Mental Demand), błędy lub czas wykonania przez użytkownika ani do rozstrzygnięcia H1 i H2.
```

#### main.tex-39: wiersz bazowy 337

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
W badaniu \textcite{ref02} automatycznie adaptacyjne menu nie wykazało uniwersalnej przewagi nad porównywanymi rozwiązaniami. Wynik ten wspiera ostrożność wobec założenia, że reorganizacja interfejsu zawsze usprawnia działanie. \textcite{ref11} wskazują znaczenie interakcji poziomu inteligencji interfejsu, rodzaju zadania i wieku użytkownika w środowisku Smart Home. Z kolei \textcite{ref12} badali znaczenie właściwości nawigacji i przycisków dla interakcji starszych użytkowników z interfejsem inteligentnego domu. Prace te dotyczą odmiennych manipulacji i populacji. Nie można z nich obliczyć wspólnego efektu kontekstowej adaptacji ani uznać ich wyników za potwierdzenie hipotez H1, H2, H3a lub H3b w niniejszym projekcie.
```

Korekta:
```text
W badaniu \textcite{ref02} automatycznie adaptacyjne menu nie wykazało uniwersalnej przewagi nad porównywanymi rozwiązaniami. Wynik ten uzasadnia ostrożność wobec założenia, że reorganizacja interfejsu zawsze usprawnia działanie. \textcite{ref11} wskazują znaczenie interakcji poziomu inteligencji interfejsu, rodzaju zadania i wieku użytkownika w środowisku Smart Home. Z kolei \textcite{ref12} badali znaczenie właściwości nawigacji i przycisków dla interakcji starszych użytkowników z interfejsem inteligentnego domu. Prace te dotyczą odmiennych manipulacji i populacji. Nie można z nich obliczyć wspólnego efektu kontekstowej adaptacji ani uznać ich wyników za potwierdzenie hipotez H1, H2, H3a lub H3b w niniejszym projekcie.
```

#### main.tex-40: wiersz bazowy 345

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Interakcja rodzaju interfejsu ze złożonością zadania może pomóc ocenić, w jakich warunkach adaptacja ma potencjalne znaczenie. Jeżeli jednak warunki różnią się liczbą czynności koniecznych do uzyskania celu albo dostępnością funkcji, interpretacja interakcji jako czysto poznawczego skutku adaptacji będzie nieuprawniona. Podobnie hipoteza o szkodliwości błędnego rozpoznania kontekstu wymaga celowej manipulacji jakością adaptacji; bez niej wyniki będą miały charakter obserwacyjny lub eksploracyjny.
```

Korekta:
```text
Interakcja rodzaju interfejsu ze złożonością zadania może pomóc ocenić, w jakich warunkach adaptacja ma potencjalne znaczenie. Jeżeli jednak warunki różnią się liczbą czynności koniecznych do osiągnięcia celu albo dostępnością funkcji, interpretacja interakcji jako czysto poznawczego skutku adaptacji będzie nieuprawniona. Podobnie hipoteza o szkodliwości błędnego rozpoznania kontekstu wymaga celowej manipulacji jakością adaptacji; bez niej wyniki będą miały charakter obserwacyjny lub eksploracyjny.
```

#### main.tex-41: wiersz bazowy 357

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Jeżeli do badania zostanie włączona wygodna próba dorosłych użytkowników komputerów, zakres wnioskowania będzie ograniczony do osób podobnych do uczestników i porównywalnych warunków interakcji. Przeniesienie wniosków na osoby starsze, osoby z niepełnosprawnościami lub użytkowników z trudnościami poznawczymi wymaga odpowiedniej rekrutacji, oceny dostępności i niezależnej walidacji. Badania \textcite{ref11} oraz \textcite{ref12} uzasadniają uwzględnienie wieku i ergonomii, lecz nie zastępują takich analiz w przyszłym badaniu MSC-AAL-P02.
```

Korekta:
```text
Jeżeli do badania zostanie włączona próba dobrana metodą dogodnościową dorosłych użytkowników komputerów, zakres wnioskowania będzie ograniczony do osób podobnych do uczestników i porównywalnych warunków interakcji. Przeniesienie wniosków na osoby starsze, osoby z niepełnosprawnościami lub użytkowników z trudnościami poznawczymi wymaga odpowiedniej rekrutacji, oceny dostępności i niezależnej walidacji. Badania \textcite{ref11} oraz \textcite{ref12} uzasadniają uwzględnienie wieku i ergonomii, lecz nie zastępują takich analiz w przyszłym badaniu MSC-AAL-P02.
```

#### main.tex-42: wiersz bazowy 367

Kategoria: język / redakcja; uzasadnienie: precyzja i spójność wypowiedzi, bez zamierzonej zmiany parametrów.

Oryginał:
```text
Zestawienie wybranych badań nad personalizacją menu i ergonomią inteligentnego domu uzasadnia rozpatrywanie zarówno potencjalnej oszczędności wyszukiwania informacji, jak i kosztu ponownej orientacji podczas adaptacji interfejsu. Dostępna literatura nie pozwala jednak rozstrzygnąć kierunku ani wielkości tych efektów w proponowanej symulacji Smart Home 2D. W opracowaniu określono zatem pytania i przewidywania konkurencyjne, zaproponowano schemat porównawczy oraz wskazano warunki konieczne do poprawnej interpretacji przyszłych wyników.
```

Korekta:
```text
Zestawienie wybranych badań nad personalizacją menu i ergonomią inteligentnego domu uzasadnia rozpatrywanie zarówno potencjalnej zmniejszenia kosztu wyszukiwania informacji, jak i kosztu ponownej orientacji podczas adaptacji interfejsu. Dostępna literatura nie pozwala jednak rozstrzygnąć kierunku ani wielkości tych efektów w proponowanej symulacji Smart Home 2D. W opracowaniu określono zatem pytania i przewidywania konkurencyjne, zaproponowano schemat porównawczy oraz wskazano warunki konieczne do poprawnej interpretacji przyszłych wyników.
```

### references.bib

#### references.bib-1: wiersz bazowy 89

Kategoria: bibliografia; uzasadnienie: formatowanie rekordu, bez zmiany DOI.

Oryginał:
```text
  title = {Balancing information richness and cognitive load: A scoping review of multimodal AI systems for older adults in home environments},
```

Korekta:
```text
  title = {Balancing information richness and cognitive load: A scoping review of multimodal {AI} systems for older adults in home environments},
```

#### references.bib-2: wiersz bazowy 93

Kategoria: bibliografia; uzasadnienie: formatowanie rekordu, bez zmiany DOI.

Oryginał:
```text
  note = {Online publication; volume not present in the source.}
```

Korekta:
```text
  % Online publication; volume not present in the source.
```

#### references.bib-3: wiersz bazowy 126

Kategoria: bibliografia; uzasadnienie: formatowanie rekordu, bez zmiany DOI.

Oryginał:
```text
  pages = {9105}
```

Korekta:
```text
  eid = {9105}
```

## Nierozstrzygnięte uwagi

- A1–A3: pełna korekta kontekstowa, redukcja redundancji, weryfikacja terminologii i tłumaczenia Mental Demand (brak potwierdzenia walidacji polskiej).
- A4: niezależna kontrola DOI, metadanych ref09, lokalizacji APA i renderowania eid; kompilacja PDF.
- A5: H3a/H3b poza schematem podstawowym, niespójna liczba decyzji, estymanda dla rozpoczętych prób, reguła wyboru modelu, ograniczenia identyfikacji mechanizmów. Nie zmieniano automatycznie decyzji badawczych.
- A8: kontrola diff, kompilacja, PDF, CI, audit-live. Nie potwierdzono tych kontroli.
