# M06 ODD protocol, descriptive draft (version 0.1)

**Status:** An implementation-matched description of an illustrative networked synthetic model, NOT a complete validated ODD report. Follow the seven-part ODD structure (Grimm et al., 2020, JASSS; https://www.jasss.org/23/2/7.html). Do not claim independently observed emergence of punitive social norms.

## 1. Purpose and patterns
Investigate identifiability limits of alternative policies producing cost imposition on a nonculpable target versus offender sanction, help, restitution and fair allocation. Reference patterns are *hypothetical*; no human calibration.

## 2. Entities, state variables and scales
A population of synthetic decision agents each has bounded transfer_norm and resources, updated per action. Context includes culpability, scarcity, restitution availability, compassion, prior observed hardship, alternative fairness, authority, and mistaken culpability. One round is an arbitrary simulation time step with no mapping to real minutes/days.

## 3. Process overview and scheduling
Agents sample an action using competing utility scores. For population runs, all agents see neighbors' **preceding-round** choices; they select their next action, update private states, then choices become visible in the next round. Ring (left/right neighbors) and complete graph observation policies are implemented. A synchronous schedule prevents same-round cascade effects.

## 4. Design concepts
- Emergence: group-level observed rates are generated from code-specified policies; no claim of spontaneous empirically validated contagion.
- Adaptation: transfer_norm is an explicitly stipulated exponential update based on an agent's own selected action.
- Objectives: synthetic alternatives weight helping, restitution, sanction, innocent harm, deterrence and resource cost; no real utility has been estimated.
- Learning: no independent observational learning parameters have been inferred.
- Sensing: boolean lagged observation of neighbors' innocent-burden decisions; missing/erroneous observations are not modeled.
- Interaction: information about prior actions; no negotiated roles or speech.
- Stochasticity: seeded pseudorandom choices with softmax scores.
- Collectives: observation graph plus per-agent states, no empirical network structure.
- Observation: action counts, harm/help rates and norm/resource trajectories.

## 5. Initialization
Default population experiment: 12 agents, 40 rounds, pseudorandom seed 602, ring topology. Initial norm is zero; resources begin at one. Contextual role/compassion/restoration differences follow deterministic index patterns; these are *convenience settings*, not a representative population.

## 6. Input data
No real participants, questionnaires, social network data or clinical measurements. Context and coefficient values are programmed; implementation: [agent_model.py](../MSC-PAIN-P01/all_pain_manuscripts/simulations/arc_pain/agent_model.py), with [runner](../MSC-PAIN-P01/all_pain_manuscripts/simulations/run_benchmarks.py).

## 7. Submodels
Available actions: neutral, help, restitution (if feasible), sanction (if culpable) and avoidable innocent burden (if feasible/authority allows). Rival policies: transfer, scarcity, retribution, care, restoration, random. Resource and transfer-norm dynamics are hard-coded; see update(), probabilities(), simulate_population() for exact semantics.

## Reproducibility and fitness-for-purpose gates

- [x] Descriptive skeleton and source function links.
- [x] Synchronous lagged observation and seeded regression test in source.
- [ ] Empirically or theoretically defend parameter ranges and social graph families.
- [ ] Parameter-sensitivity surfaces and multi-seed stochastic uncertainty.
- [ ] Cross-policy identification/confusion under noisy observation.
- [ ] Baseline null world, no-neighbor network, alternative update dynamics and ablation.
- [ ] Validation of any proposed real-world analogy against external evidence.
- [ ] Released immutable run manifest and checksum for all reported figures.

Current partial acceptance and open robustness requirements: [ROADMAP](ROADMAP.md). Historical ODD version 0.1 and model semantics are unchanged.

## Prospective sensitivity decision (2026-12-13)
Prospektywna siatka wrażliwości: sześć istniejących polityk, 32 konteksty, sieć pierścieniowa, pełna i kontrola bez informacji od sąsiadów; populacja 12, 40 rund jako odniesienie, dodatkowo 24 agentów i 80 rund osobno. Temperatura odwrotna 0,5/1,5/3; tempo aktualizacji 0/0,2/0,5; władza 0/0,5/1; współczynniki transferu i mylnej atrybucji skalowane 0/0,5/1/2 względem prototypu. Najpierw zmiana jednego czynnika, następnie interakcje transfer × informacja od sąsiadów i atrybucja × władza; wspólne seedy w blokach, niezależne bloki testowe. Porównać odzyskiwanie polityki na podstawie log-loss warunkowych wyborów na wspólnym zbiorze dopuszczalnych działań; macierz pomyłek i przedziały na poziomie sieci, osobno z brakami i błędami obserwacji. Liczbę seedów dobrać do precyzji Monte Carlo przed uruchomieniem głównym. Parametry są jednostkami modelu, nie estymatami ludzkimi; brak rozróżnienia rywali jest wynikiem.
Nie wykonano nowych symulacji ani nie zmieniono implementacji.
