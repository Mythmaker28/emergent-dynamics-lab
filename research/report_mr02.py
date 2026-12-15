"""Rebuild MR02's long table and figure from its archived nine-cell measurements."""
import csv
import gzip
import hashlib
import json
from math import fsum
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "results/memory-restoration-02/paired-01"
SEEDS = (73125101, 73125102)
ARMS = ("untouched", "pooled")
SOURCES = ("N", "attractant", "mean_uptake")
TERMS = ("dc_transport", "dc_copy", "dc_removal", "write", "forget",
         "template", "diffuse", "mask", "clip")


def check(value, reference):
    if not abs(value - reference) <= 1e-12 + 1e-10 * abs(reference):
        raise ValueError((value, reference))


def readout(patch):
    right = fsum(patch[i] for i in (2, 5, 8))
    left = fsum(patch[i] for i in (0, 3, 6))
    return (right - left) / 3


def rows(seed, mode):
    summary = json.loads((ROOT / f"{seed}.json").read_bytes())["modes"][mode]
    payload = gzip.decompress((ROOT / f"{seed}-{mode}.json.gz").read_bytes())
    data = json.loads(payload)
    if len(data) != 17 or hashlib.sha256(payload).hexdigest() != summary["sha256"]:
        raise ValueError("unexpected series")
    if summary["support_losses"]:
        raise ValueError("this complete-support report does not apply")
    for k, channel in enumerate(("fast", "slow")):
        for arm in ARMS:
            terms = dict.fromkeys(TERMS, 0.)
            sources = dict.fromkeys(SOURCES, 0.)
            for t, frame in enumerate(data):
                obs = frame[arm]
                metrics = obs["metrics"]
                a, b = obs["LR"], obs["RL"]
                scores = [readout(history["m"][k]) for history in (a, b)]
                delta = scores[0] - scores[1]
                check(delta, metrics["delta"][k])
                if t:
                    for key in terms:
                        terms[key] += a["terms"][key][k] - b["terms"][key][k]
                    for key in sources:
                        sources[key] += metrics["writer"][key]
                check(fsum(terms.values()), delta)
                check(fsum(sources.values()), terms["write"])
                control = frame["untouched"]["metrics"]["delta"][k]
                ratio = delta / control if abs(control) > 1e-12 else None
                if arm == "pooled" and t in (1, 16):
                    endpoint = summary[str(t)]
                    check(delta - control, endpoint["change"][k])
                    expected = endpoint["residual_ratio"][k]
                    if (ratio is None) != (expected is None):
                        raise ValueError("unexpected numerical tie")
                    if ratio is not None:
                        check(ratio, expected)
                yield dict(seed=seed, writing=mode, channel=channel, arm=arm, t=t,
                           LR=scores[0], RL=scores[1], delta=delta,
                           change=delta - control if arm == "pooled" else None,
                           percent_left=100 * ratio if ratio is not None and arm == "pooled" else None,
                           patch_rms=metrics["patch_rms"][k], grid_rms=metrics["grid_rms"][k],
                           N_rms=metrics["nutrient_rms"], c_patch_rms=metrics["attractant_patch_rms"],
                           **{"sum_" + key: value for key, value in terms.items()},
                           **{"writer_sum_" + key: value for key, value in sources.items()})


def plot(table):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter

    ink, gray = "#132E44", "#4A6072"
    palette = {"fast": "#0A7477", "slow": "#AC4817"}
    plt.rcParams.update({"font.size": 13, "text.color": ink, "ytick.color": gray,
                         "xtick.color": gray, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.spines.left": False, "axes.spines.bottom": False})
    fig, grid = plt.subplots(2, 2, figsize=(9, 8.6), dpi=150, sharex=True)
    fig.subplots_adjust(left=.11, right=.965, top=.758, bottom=.125, hspace=.61, wspace=.23)
    fig.text(.045, .945, "Après effacement des deux mémoires", weight="bold", size=22)
    fig.text(.045, .9, "Contraste entre les deux histoires, en millionièmes de concentration", color=gray)
    for i, arm in enumerate(ARMS):
        fig.text(.045, (.787, .385)[i], ("A    Nutriments inchangés",
                 "B    Nutriments égalisés une fois   ·   échelle agrandie")[i], size=16, weight="bold")
        for j, seed in enumerate(SEEDS):
            ax = grid[i, j]
            ax.set_xlim(0, 20.5)
            ax.set_xticks(range(0, 17, 4))
            ax.set_yticks(([0, 500, 1000], [0, 2, 4])[i])
            ax.set_ylim((-.03 * (1100, 4.3)[i], (1180, 4.7)[i]))
            ax.tick_params(length=0, pad=6)
            ax.grid(axis="y", color="#DAE3E8")
            ax.text(.01, .94, f"Monde {seed % 1000}", transform=ax.transAxes, color=gray, weight="bold")
            ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
            for channel, color in palette.items():
                y = [r["delta"] * 1e6 for r in table if r["seed"] == seed and
                     r["arm"] == arm and r["channel"] == channel and r["writing"] == "on"]
                ax.plot(range(17), y, lw=2.7, color=color, marker="o", markersize=4,
                        label="Rapide" if channel == "fast" else "Lent")
                label = (f"{y[-1]:.1f}" if not i else f"{y[-1]:.2f}").replace(".", ",")
                ax.text(16.55, y[-1], label, va="center", color=color, size=12, weight="bold")
    fig.legend(*grid[0, 0].get_legend_handles_labels(), loc="center left",
               bbox_to_anchor=(.03, .855), ncol=2, frameon=False)
    fig.text(.5, .060, "Pas depuis l’effacement global   ·   écriture active", ha="center", color=gray)
    fig.text(.5, .023, "Écriture coupée, les deux canaux restent à zéro dans les deux mondes.",
             ha="center", color=gray, size=11)
    fig.savefig(ROOT / "contrast.png")
    plt.close(fig)


if __name__ == "__main__":
    table = [r for s in SEEDS for m in ("on", "off") for r in rows(s, m)]
    with (ROOT / "contrast.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=table[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(table)
    plot(table)
