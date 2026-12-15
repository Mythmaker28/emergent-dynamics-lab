"""Verify the frozen observations and reconstruct the paper figure (no dynamics)."""
import csv
from decimal import Decimal
import gzip
import json

from research.mr04.interaction import FRESH, HERE, REFERENCE, rows, sha
from research.verify_mr04 import audit


def require(ok, label):
    if not ok:
        raise ValueError(label)


def read(path=REFERENCE):
    inventory = json.loads((path/"inventory.json").read_bytes())
    plan = (HERE/"manifest.json").read_bytes()
    require(sha(plan) == json.loads((path/"timing.json").read_bytes())["plan_sha256"], "manifest")
    require(set(inventory) == set(map(str, FRESH)) and json.loads(plan)["seeds"] == list(FRESH), "worlds")
    table = []
    for seed in FRESH:
        meta = inventory[str(seed)]
        raw = gzip.decompress((path/f"{seed}.json.gz").read_bytes())
        require(sha(raw) == meta["payload_sha256"] and meta["status"] == "complete", "payload")
        check = audit(json.loads(raw, parse_float=Decimal), seed)
        expected = list(rows(seed, json.loads(raw), 16))
        with (path/f"{seed}.csv").open() as f:
            actual = list(csv.DictReader(f))
        for a, b in zip(actual, expected, strict=True):
            require(a.keys() == b.keys(), "columns")
            for key, v in b.items():
                if isinstance(v, float):
                    require(abs(float(a[key])-v) <= 1e-12+1e-10*abs(v), key)
                else:
                    require(a[key] == ("" if v is None else str(v)), key)
        for i, d in enumerate(check):
            b = expected[32+i]
            require(b["within_limit"] == d["q_le_1pct"] == meta["endpoints"][i], "decision")
            for x, y in (("q", "q"), ("q_rms", "q_rms"), ("I", "interaction"),
                         ("global_on_over_pre", "rewrite_over_pre")):
                ref = float(d[x])
                require(abs(b[y]-ref) <= 1e-12+1e-10*abs(ref), x)
        table.extend(expected)
    return table


def draw(table, target):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MultipleLocator
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.65), sharey=True)
    colors = ("#174b77", "#b65120", "#177360")
    styles = ("-", "--", "-.")
    keys = ("intact_on", "intact_off", "global_on")
    labels = ("Intact, writing on", "Intact, writing off", "Erased, writing on")
    for k, ax in enumerate(axes):
        ax.axhline(0, color="#414952", lw=.9)
        for j, key in enumerate(keys):
            for seed in FRESH:
                seq = [r for r in table if r["seed"] == seed and r["channel"] == k]
                ax.plot([r["lag"] for r in seq], [1e6*r[key] for r in seq], styles[j],
                        lw=1.35, color=colors[j], alpha=.88,
                        label=labels[j] if seed == FRESH[0] else None)
        ax.set_title(("A    Fast channel", "B    Slow channel")[k], loc="left",
                     fontsize=12, weight="bold", color="#16324b")
        ax.set(xlim=(0, 16), ylim=(-1150, 2000), xticks=[0, 4, 8, 12, 16], xlabel="Steps since intervention")
        ax.yaxis.set_major_locator(MultipleLocator(500))
        ax.spines[["right", "top"]].set_visible(False)
        ax.grid(axis="y", alpha=.18)
        ax.tick_params(labelsize=9)
    axes[0].set_ylabel("Signed contrast (millionths)")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", frameon=False, ncol=3, fontsize=10)
    fig.subplots_adjust(left=.11, right=.98, bottom=.26, top=.88, wspace=.10)
    fig.savefig(target, dpi=220)
    plt.close(fig)


if __name__ == "__main__":
    table = read()
    print(len(table), "rows verified, 8 independent decimal endpoint checks")
    draw(table, REFERENCE/"rewrite.png")
