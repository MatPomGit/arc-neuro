"""Plot generated synthetic stress outputs. Requires matplotlib, not needed by tests."""
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent / "results/m02_stress"
summary = json.loads((ROOT/"summary.json").read_text())["summary"]
plt.rcParams.update({"svg.hashsalt": "arc-pain-m02-20261019", "font.size": 10})
fig, axes = plt.subplots(1, 2, figsize=(11, 4), constrained_layout=True)
for family in ("uncertainty", "backlash", "desert", "effort", "null", "mixture"):
    rows = sorted((r for r in summary if r["generator"] == family
                   and r["repeats_per_context"] == 64), key=lambda r:r["noise_sd"])
    axes[0].plot([r["noise_sd"] for r in rows],
                 [r["mean_heldout_truth_probability_rmse"] for r in rows], "o-", label=family)
axes[0].set(xlabel="Cue-error SD", ylabel="Mean held-out probability RMSE",
            title="Prediction error (64 repeats/context)")
axes[0].legend(fontsize=8)
for sd in (0.0, 0.4, 0.8):
    rows = sorted((r for r in summary if r["generator"] == "uncertainty"
                   and r["noise_sd"] == sd), key=lambda r:r["repeats_per_context"])
    axes[1].errorbar([r["repeats_per_context"] for r in rows],
        [r["recovery_rate"] for r in rows],
        yerr=[[r["recovery_rate"]-r["recovery_wilson95"][0] for r in rows],
              [max(0,r["recovery_wilson95"][1]-r["recovery_rate"]) for r in rows]],
        marker="o", capsize=3, label=f"SD={sd}")
axes[1].set(xlabel="Repeats/context (24 training contexts)", ylabel="Unique family recovery",
            ylim=(0,1.05), title="Uncertainty generator; 32 seeds, Wilson 95%")
axes[1].legend()
fig.suptitle("Exploratory synthetic sensitivity, not human validation")
fig.savefig(ROOT/"error_recovery.svg", metadata={"Date": None})
plt.close(fig)
with (ROOT/"calibration.csv").open() as f:
    bins = list(csv.DictReader(f))
fig, ax = plt.subplots(figsize=(5.5,4.5), constrained_layout=True)
for sd in (0.0,0.4,0.8):
    rows = sorted((r for r in bins if r["generator"] == "uncertainty"
                   and int(r["repeats_per_context"]) == 64 and float(r["noise_sd"]) == sd),
                  key=lambda r:float(r["mean_predicted"]))
    ax.plot([float(r["mean_predicted"]) for r in rows],
            [float(r["observed_fraction"]) for r in rows], "o-", label=f"SD={sd}")
ax.plot([0,1],[0,1],"--",color="grey")
ax.set(xlabel="Mean predicted probability (10 equal-width bins)",
       ylabel="Observed held-out choice fraction", xlim=(0,1), ylim=(0,1),
       title="Synthetic calibration: uncertainty, 64 repeats/context")
ax.legend()
fig.savefig(ROOT/"calibration.svg", metadata={"Date": None})
plt.close(fig)
