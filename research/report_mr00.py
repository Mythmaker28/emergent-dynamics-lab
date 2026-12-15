"""Recompute both endpoint projections from the nine raw concentrations and render pilot 01."""
import csv
import gzip
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


DATA = Path(__file__).resolve().parents[1] / "results/memory-restoration-00/pilot-01"
MODES = {"off": "Sans écriture", "on": "Avec écriture"}
COLORS = {"off": "#9B421C", "on": "#006C69"}
INK = "#162F45"


def endpoints():
    for path in sorted(DATA.glob("73*.json")):
        summary = json.loads(path.read_bytes())
        for mode, arm in summary["conditions"].items():
            frames = json.loads(gzip.decompress((DATA / f"{path.stem}-{mode}.json.gz").read_bytes()))
            for k, row in enumerate(arm["channels"]):
                obs = frames[k]
                x = np.array([f["ref_pattern"] for f in obs])
                y = np.array([f["damaged_pattern"] for f in obs])
                mse = np.mean((x-y)**2, axis=1)
                np.testing.assert_allclose(mse, [f["region_mse"] for f in obs], rtol=1e-10, atol=1e-12)
                entry = dict(seed=summary["seed"], writing=mode, channel=k+1, status=row["status"],
                             mse0=mse[0], mse16=mse[-1], mse_drop_pct=100*(1-mse[-1]/mse[0]))
                for projection in ("amplitude", "contrast"):
                    if projection == "contrast":
                        x -= x.mean(axis=1, keepdims=True)
                        y -= y.mean(axis=1, keepdims=True)
                    for key, pattern in (("ref", x), ("damaged", y)):
                        q = pattern[-1] @ x[0] / (x[0] @ x[0])
                        np.testing.assert_allclose(q, row[projection][key]["end"], rtol=1e-10, atol=1e-12)
                        entry[projection + "_" + key + "_pct"] = 100*q
                parts = row["amplitude"]["damaged"]["parts"]
                entry.update({"pp_" + term: 100*v for term, v in parts.items()})
                yield entry


def draw(rows):
    fig = plt.figure(figsize=(8, 6.6), facecolor="white")
    fig.text(.055, .935, "Canal rapide  ·  16 pas après effacement", size=19, weight="bold", color=INK)
    fig.text(.055, .878, "Deux mondes, une zone fixe de neuf cellules dans chacun.", size=12, color=INK)
    for i, (metric, label) in enumerate((
        ("mse_drop_pct", "Baisse de l’erreur quadratique locale"),
        ("amplitude_damaged_pct", "Amplitude projetée du champ endommagé"))):
        axis = fig.add_axes([.21, .555 - .395*i, .63, .224])
        axis.set_title(label, loc="left", fontsize=13, weight="bold", pad=10, color=INK)
        axis.set_xlim(0, 80)
        axis.set_xticks(range(0, 81, 20), [f"{n} %" for n in range(0, 81, 20)])
        axis.grid(axis="x", color="#E5EBEF")
        axis.set_axisbelow(True)
        axis.spines[:].set_visible(False)
        axis.tick_params(length=0, pad=7, colors=INK, labelsize=10.5)
        for pos, r in enumerate(rows):
            y = [3.4, 2.4, 1, 0][pos]
            c = COLORS[r["writing"]]
            v = r[metric]
            axis.barh(y, v, color=c, height=.73)
            axis.text(v+1.1, y, f"{v:.2f} %".replace(".", ","), va="center",
                      weight="bold", color=c, size=11.5)
        axis.set_yticks([2.9, .5], ["Monde 101", "Monde 102"])
    for mode, xpos in zip(MODES, [.055, .373]):
        fig.text(xpos, .045, "■  " + MODES[mode], color=COLORS[mode], size=12, weight="bold")
    fig.text(.75, .045, "MR00  /  pilote 01", color=INK, size=10)
    fig.savefig(DATA / "canal-rapide.png", dpi=170)
    plt.close(fig)


if __name__ == "__main__":
    rows = list(endpoints())
    with (DATA / "endpoints.csv").open("w", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    draw([r for r in rows if r["channel"] == 1])
