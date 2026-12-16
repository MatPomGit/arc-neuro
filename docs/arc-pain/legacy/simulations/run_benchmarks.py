"""Run deterministic toy benchmarks and label outputs as SYNTHETIC."""
import csv
import json
from pathlib import Path
from arc_pain.choice_models import recovery
from arc_pain.agent_model import Scenario, benchmark, simulate_dynamics, simulate_population

def main():
    out = Path(__file__).resolve().parent / "results"
    out.mkdir(parents=True, exist_ok=True)
    c = recovery()
    a = benchmark()
    trajectory = simulate_dynamics("transfer", Scenario(False, True, False, False, True))
    population = simulate_population("transfer", population=12, rounds=40, seed=602)
    by_round = []
    for t in range(40):
        block = [row for row in population if row["round"] == t]
        by_round.append({"round": t,
                         "synthetic_innocent_burdens": sum(row["action"] == "innocent_burden" for row in block),
                         "mean_transfer_norm": round(sum(row["transfer_norm"] for row in block)/len(block), 6)})
    (out/"m06_population_rounds.json").write_text(json.dumps(by_round, indent=2)+"\n", encoding="utf-8")
    (out/"m02_recovery.json").write_text(json.dumps(c, indent=2)+"\n", encoding="utf-8")
    (out/"m06_illustrative_trajectory.json").write_text(json.dumps(trajectory, indent=2)+"\n", encoding="utf-8")
    with (out/"m06_policy_grid.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(a[0]))
        writer.writeheader()
        writer.writerows(a)
    print("SYNTHETIC results, not human observations")
    for row in c+a:
        print(row)

if __name__ == "__main__":
    main()
