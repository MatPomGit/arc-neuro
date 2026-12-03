# ROADMAP — MSC-ADHD-S02 — Reprodukowany schemat zdarzeń recovery i deterministyczny replay

ROADMAP.md jest kanonicznym rejestrem planu, statusów i dowodów. Issues wyłącznie dla konkretnych blokad, usterek i wspólnych zależności; brak dowodu nie oznacza cofnięcia postępu.

Plan prospektywny. [Projekt](study.md), [manuskrypt](main.tex). Zależności: [plan programu](../../ROADMAP.md#adhd) Przed realizacją odczytaj aktualny protokół, Issues i dowody; nie duplikuj istniejących prac. Nie zmieniaj statusu naukowego ani zgód.

| ID | Zadanie | Kryterium odbioru | Zależność | Stan |
| --- | --- | --- | --- | --- |
| T01 | Audyt źródeł, odrębności i wykonalności MSC-ADHD-S02 | Macierz dowodów i GO/NO-GO | brak | COMPLETED |
| T02 | Zdefiniować schemat zdarzeń recovery, zegar monotoniczny i semantykę braków. | Jawne definicje i kryteria, zapisane w protokole | T01 GO | COMPLETED |
| T03 | Zaimplementować deterministyczny replay i walidator schematu z testami regresji. | Reprodukowalna procedura, źródła lub kod Python i testy | T02 | IN_PROGRESS |
| T04 | Testować duplikaty, zmianę kolejności, utratę zdarzeń i błędne timestampy. | Raport i dowody, wymagane zgody jeśli dotyczy | T03 | BLOCKED |
| T05 | Udokumentować wersjonowanie, odtwarzalność i granicę między testem syntetycznym a walidacją pomiaru. | Wyniki, niepewność i ograniczenia | T04 | BLOCKED |
| T06 | Redakcja i audyt manuskryptu | Kompilacja, zgodność twierdzeń z dowodami, decyzja właściciela | T05 | BLOCKED |

Następne zadanie: odbiór T03 (E5), wykonanie i weryfikacja procedury. Statusy oznaczają brak potwierdzenia w tej konsolidacji, nie cofnięcie prac. Rekrutacja, pomiary i publikacja wymagają odrębnych zgód.

## T01. Macierz dowodów i decyzja (2026-12-03)

Rewizja audytu źródeł ARC: `cf58f834f1b6df32a973997a5668265eea562bb4`. Odczyt GitHub: PR [#113](https://github.com/MatPomGit/arc-neuro/pull/113), otwarty. Poniższe dowody dotyczą obecności i zgodności źródeł, nie wykonania testów.

| Obszar | Dowód | Ocena |
| --- | --- | --- |
| Schemat recovery i kolejki | [lib-events @ 7863355](https://github.com/MatPomGit/lib-events/tree/786335535e7362626505e3dfe3a498d9ffd629ad/migration/arc-adhd); identyczne bloby schematów: `0a7ee0a3c7e8db771d64c2aa188692fbe0f6c751`, `bcd8f39cb0261be8e671ab68da52e77d1305ef5d` | zgodność źródeł |
| Walidator, kolejka i przykłady | lib-events, migration/arc-adhd/{scripts,tests,examples} | źródła obecne; NOT_RUN |
| Replay | [lib-adapt @ f35f592](https://github.com/MatPomGit/lib-adapt/tree/f35f59264a1ebadb63d6b699d3fe86c5e4476225/migration/arc-adhd); skrypt, przypadki i testy obecne | konfiguracja domyślna nieobecna; użyć przypiętej konfiguracji ARC |
| Aplikacja | [app-regulation-mobile @ 4023bec](https://github.com/MatPomGit/app-regulation-mobile/tree/4023becd6dac1ea7c0a5413c25f171266f1c22fb) | źródła istnieją; integracja niepotwierdzona |
| Korpus i raport | conformance/manifest.yaml; generator i test specyficzności diagnostyk nieodnalezione w sprawdzonych drzewach | odtworzenie w T03, bez deklaracji wyniku |
| Odrębność | P01: proces regulacji; P09: zgodność między urządzeniami; P10: cenzorowanie; R01: przegląd miar; S02: zgodność kontraktu i odtwarzalność decyzji | odrębność wewnątrz katalogu; nowość zewnętrzna niepotwierdzona |
| Dostęp i wykonanie | historyczne źródło niedostępne (HTTP 404); audit-live UNAVAILABLE; testy NOT_RUN | ograniczenie jawne |

Decyzja T01: GO dla dokumentacji i syntetycznych testów offline, bez badań z uczestnikami, walidacji klinicznej i publikacji. Odbiór merytoryczny E5: PASS dla kryterium macierzy dowodów i decyzji GO, na podstawie odczytu dokumentacji w rewizji `da952731ae1362f8a05ca4f73e2d86c8d07584b3`. CI i integracja pozostają odrębnymi bramkami; nie wykonano testów metodologicznych. T02 może rozpocząć się w tym samym PR. Procedura reprodukcji: [METHOD_VALIDATION_CHECKLIST.md](METHOD_VALIDATION_CHECKLIST.md).

## T02. Dowód realizacji dokumentacyjnej (2026-12-03)

[study.md](study.md#t02-protokół-zgodności-zdarzeń-i-sekwencji) zawiera definicje czasu, stanów końcowych i niezmienniki I01–I08; [study.yaml](study.yaml) zachowuje kryteria 3/7/7 i odrębne testy sekwencji. Schematy pozostają bez zmian. Rewizja bazowa: `45ee8007c0eb25ea221d4ed72e723992308e223b`. Odbiór E5: PASS dla jawnych definicji i kryteriów w protokole, odczyt rewizji `84233256705ce1059443b2c02a3c28aef74bc3b8`; identyczne bloby obu schematów; zgodność study.md i study.yaml. CI tej rewizji w toku w chwili odczytu, integracja odrębna. Wykonanie testów NOT_RUN; T03–T04 obejmują brakujący harness i testy sekwencji. Bez zmiany stanu naukowego i zgód.

## T03. Implementacja integracyjna (2026-12-03)

[analysis/conformance.py](analysis/conformance.py), [analysis/replay.py](analysis/replay.py), [conformance/expectations.json](conformance/expectations.json) oraz testy lokalne odtwarzają korpus i wywołują przypięte źródła bez kopiowania bibliotek. Rewizja bazowa: `4f1dbdb843556c0e9598d68404a1e12bf234df88`. Oczekiwania diagnostyczne ustalono z inspekcji kodu przed wykonaniem. Kontrola pełnej sekwencji kwalifikuje koperty, nie rekonstruuje całej logiki aplikacji; replay dotyczy referencyjnych decyzji. Testy NOT_RUN, odbiór otwarty. T04 obejmuje perturbacje sekwencji. Bez danych uczestników.

T03 E4 CI integration: existing arc-contract-tests.yml HEAD/merge matrix uses clean pinned public dependency checkouts in runner temporary storage; compares two independent process outputs and exposes synthetic reports in CI logs, then runs the existing manuscript unittest discovery. No separate workflow or privileged runner. Base `5f43546cf0ea922a121c9c6bc1c6dacc4dadefa8`; execution pending. No PASS claimed.
