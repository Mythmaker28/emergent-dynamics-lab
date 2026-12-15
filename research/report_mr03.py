"""Checked contrasts, crossed effects, and figures for the completed MR03 inventory."""
import csv
import gzip
import json
from pathlib import Path
from research.mr03.audit import read, verify, require
from research.mr03.pilot import ARMS, HERE, MODES, SEEDS, FRESH, encode, sha

ROOT = HERE.parents[1] / "results/memory-restoration-03/paired-01"


def rows(path):
    plan = json.loads((HERE/"manifest.json").read_bytes())
    seeds = SEEDS + FRESH
    require(plan["seeds"] == list(seeds), "lot")
    require(json.loads((path/"inventory.json").read_bytes()) == {str(s): "complete" for s in seeds}, "inventory")
    require(json.loads((path/"timing.json").read_bytes())["plan_sha256"] == sha(encode(plan)), "manifest")
    for seed in seeds:
        summary = json.loads((path/f"{seed}.json").read_bytes())
        for mode in MODES:
            name = f"{seed}-{mode}.json.gz"
            blob = (path/name).read_bytes()
            require(sha(blob) == summary["files"][name], "digest")
            data = json.loads(gzip.decompress(blob))
            losses = verify(data, mode, plan["steps"])
            require(losses == [x for x in summary["losses"] if x[0]==mode], "support")
            for t in range(plan["steps"]+1):
                scores = {a: read(data[a][t]) for a in ARMS}
                for k, channel in enumerate(("fast", "slow")):
                    s = {a: float(v[k]) for a,v in scores.items()}
                    record = dict(seed=seed, stratum="seen" if seed in SEEDS else "new",
                                  mode=mode, channel=channel, t=t, support_ok=not summary["losses"], **s)
                    record.update(Nc_minus_N=s["Nc"]-s["N"], rho_minus_Nc=s["rho"]-s["Nc"],
                                  interaction=s["Nc"]-s["N"]-s["c"]+s["base"])
                    for a,b in (("N","base"), ("Nc","N")):
                        r = s[a]/s[b] if not summary["losses"] and abs(s[b])>1e-12 else None
                        record[a+"_over_"+b] = r
                        record["abs_"+a+"_over_"+b] = None if r is None else abs(r)
                    for key in ("N_grid", "c_grid", "rho_grid", "U_grid", "V_grid", "N_patch", "c_patch"):
                        record["Nc_"+key] = data["Nc"][t]["metrics"][key]
                    yield record


def plot(table, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    ink, gray = "#172F46", "#536778"
    plt.rcParams.update({"font.size":12, "text.color":ink, "axes.labelcolor":ink, "axes.titlecolor":ink,
                         "axes.spines.top":False, "axes.spines.right":False, "axes.spines.left":False,
                         "axes.spines.bottom":False, "xtick.color":gray, "ytick.color":gray})
    fig, grid = plt.subplots(2, 2, figsize=(10, 7.8), dpi=165)
    fig.subplots_adjust(left=.095, right=.97, top=.785, bottom=.105, hspace=.51, wspace=.28)
    fig.text(.04,.946,"What returns after global erasure?",size=22,weight="bold")
    fig.text(.04,.9,"Paired memory contrast in millionths of concentration   /   normal writing",color=gray,size=13)
    for i, key in enumerate(("N","Nc")):
        for j, channel in enumerate(("fast","slow")):
            ax = grid[i,j]
            for seed in SEEDS + FRESH:
                subset = [r for r in table if r["seed"]==seed and r["channel"]==channel and r["mode"]=="on"]
                x = [r["t"] for r in subset]
                y = [r[key]*1e6 for r in subset]
                ax.plot(x, y, color="#A44718" if seed in SEEDS else "#00797A", lw=1.8,
                        linestyle="--" if seed in SEEDS else "-", alpha=.9)
            ax.axhline(0,color=gray,lw=.8)
            ax.grid(axis="y",color="#dee7ee")
            ax.tick_params(length=0, pad=5)
            ax.set_xticks(range(0,17,4))
            ax.set_xlim(0,16)
            ax.set_title(("N matched" if not i else "N and c matched")+"   /   "+channel,loc="left",weight="bold",pad=10)
            if i:
                ax.set_xlabel("Steps after erasure", labelpad=8)
        lo, hi = zip(*(a.get_ylim() for a in grid[i]))
        for ax in grid[i]:
            ax.set_ylim(min(lo), max(hi))
    fig.legend(handles=[Line2D([],[],color="#A44718",ls="--",label="2 reused starts"),
                        Line2D([],[],color="#00797A",label="4 new starts")],
               loc="center left",bbox_to_anchor=(.026,.86),ncol=2,frameon=False)
    fig.savefig(path/"contrast.png")
    plt.close(fig)


if __name__ == "__main__":
    r = list(rows(ROOT))
    with (ROOT/"contrasts.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=r[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(r)
    plot(r, ROOT)
