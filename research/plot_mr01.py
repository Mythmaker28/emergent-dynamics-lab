"""Paired schedule contrasts over time. One trajectory per original background."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

DATA = Path(__file__).resolve().parents[1] / "results/memory-restoration-01/paired-01"
rows = list(csv.DictReader((DATA/"contrasts.csv").open()))
ink, green, rust = "#172F46", "#007667", "#B24B21"
fig, axes = plt.subplots(2, 1, figsize=(8.6, 8.6))
fig.subplots_adjust(left=.116, right=.95, top=.80, bottom=.125, hspace=.56)
fig.text(.065, .945, "L’ordre des impulsions laisse-t-il une trace ?", color=ink,
         size=18, weight="bold")
fig.text(.065, .897, "Écart entre les deux séquences, en millionièmes de concentration", color=ink, size=12)
legend = [Line2D([], [], lw=3, color=c, label=s) for c, s in
          ((green, "Effacement local"), (rust, "Effacement total"))]
fig.legend(handles=legend, loc="upper left", bbox_to_anchor=(.08, .874), frameon=False,
           ncol=2, fontsize=11, labelcolor=ink)
for ax, (channel, mode, title, low, high, ticks) in zip(axes, (
        ("1", "on", "Canal rapide  ·  écriture active", -30, 860, [0, 200, 400, 600, 800]),
        ("2", "off", "Canal lent  ·  écriture coupée", -163, 13, [-150, -100, -50, 0]))):
    ax.set_title(title, loc="left", fontsize=13, color=ink, pad=9, weight="bold")
    for term, c, lw in (("global", rust, 3.8), ("local", green, 1.8)):
        for seed, ls in (("73125101","-"), ("73125102","--")):
            group = [r for r in rows if r["seed"] == seed and r["writing"] == mode and r["channel"] == channel]
            ax.plot([int(r["step"]) for r in group], [1e6*float(r[term]) for r in group],
                    color=c, lw=lw, ls=ls)
    ax.set_xlim(0,16)
    ax.set_ylim(low, high)
    ax.set_yticks(ticks)
    ax.set_xticks(range(0,17,2))
    ax.set_xlabel("Pas depuis l’effacement", color=ink)
    ax.tick_params(colors=ink, length=0, pad=7)
    ax.grid(axis="y", color="#E1E9EF")
    ax.spines[:].set_visible(False)
fig.text(.068, .025, "Monde 101 en trait continu, monde 102 en tirets. Les courbes proches se superposent.",
         fontsize=10, color=ink)
fig.savefig(DATA / "histoires.png", dpi=145)
