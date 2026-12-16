# GitHub Actions: polityka repozytorium prywatnego

Obowiązuje wszystkich agentów AI, maintainerów i automatyzacje.

- **Domyślnie ręcznie**: `workflow_dispatch` dla kompilacji publikacji, symulacji, GPU, Android, testów integracyjnych, wydawnictw oraz kosztownych obliczeń.
- Dopuszczalne wyjątki automatyczne: tylko uzasadniona, niedroga publikacja lub zadania utrzymaniowe na `push` do `main`, z wąskim filtrem `paths`. Nie dodawać automatycznego CI dla pull requestów ani innych gałęzi.
- Każdy job ma skuteczne zabezpieczenie `github.ref == 'refs/heads/main'`; wymagane są dotychczasowe wejścia autoryzacyjne i limity.
- Agenci nie wywołują Actions na innych gałęziach. Najpierw wykonują możliwe kontrole lokalnie i weryfikują rzeczywiste rezultaty.
- Nie zmieniać przy okazji uprawnień, sekretów, runnerów, concurrency i zatwierdzeń. Wyjątki takie jak backup, alerty, krytyczny monitoring i zabezpieczenia wymagają osobnego przeglądu.
- Zmiana polityki może oznaczać brak statusów CI dla PR. Sprawdzać zasady branch protection przed scaleniem.
- Stare kopie workflow na innych gałęziach niekoniecznie podlegają nowym regułom. Nie uruchamiać ich ręcznie.
