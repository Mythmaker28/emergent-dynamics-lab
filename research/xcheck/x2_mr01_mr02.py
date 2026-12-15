"""X2 · independent recomputation of the MR01 and MR02 headline numbers from raw patches (Claude).

Same frozen readout as x2_mr03.py (right-column mean minus left-column mean, LR minus RL), recomputed
from the stored 3x3 patches without importing research/mr0*. "Before" = the intact arm at t = 0
(state at step 844, before any erasure). Also checks that the MR02 'untouched' arm is the MR01
'global' arm (same NPZ digests at every step), i.e. that the two lots really share their comparator.

Usage, from the repository root:  python research/xcheck/x2_mr01_mr02.py
"""
import gzip
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from x2_mr03 import columns, readout  # Claude's own helpers, no research/mr0* import

R1 = Path("results/memory-restoration-01/paired-01")
R2 = Path("results/memory-restoration-02/paired-01")
SEEDS = (73125101, 73125102)
U = 1e6


def gz(p):
    return json.loads(gzip.decompress(p.read_bytes()))


def delta(rowLR, rowRL, cols, k):
    return readout(rowLR["m"][k], cols) - readout(rowRL["m"][k], cols)


def main():
    rep = {"mr01": {}, "mr02": {}, "shared_comparator_digests_equal": True}
    for seed in SEEDS:
        cols = columns(json.loads((R1 / f"{seed}.json").read_text())["coords"])
        out1 = {}
        for mode in ("on", "off"):
            d = gz(R1 / f"{seed}-{mode}.json.gz")
            for k, ch in enumerate(("fast", "slow")):
                before = delta(d["LR"][0]["intact"], d["RL"][0]["intact"], cols, k)
                at16 = {arm: delta(d["LR"][16][arm], d["RL"][16][arm], cols, k)
                        for arm in ("intact", "local", "global", "cross")}
                out1[f"{ch}/{mode}"] = dict(
                    before_millionths=round(before * U, 2),
                    t16_millionths={a: round(v * U, 2) for a, v in at16.items()},
                    pct_of_before={a: round(100 * v / before, 2) for a, v in at16.items()})
        rep["mr01"][str(seed)] = out1

        d1 = gz(R1 / f"{seed}-on.json.gz")
        d2 = gz(R2 / f"{seed}-on.json.gz")
        out2 = {}
        for t in range(17):
            for h in ("LR", "RL"):
                if d2[t]["untouched"][h]["npz"] != d1[h][t]["global"]["npz"]:
                    rep["shared_comparator_digests_equal"] = False
        for k, ch in enumerate(("fast", "slow")):
            for t in (1, 16):
                base = delta(d2[t]["untouched"]["LR"], d2[t]["untouched"]["RL"], cols, k)
                pooled = delta(d2[t]["pooled"]["LR"], d2[t]["pooled"]["RL"], cols, k)
                out2[f"{ch}/t{t}"] = dict(untouched_millionths=round(base * U, 3),
                                          pooled_millionths=round(pooled * U, 3),
                                          remaining_pct=round(100 * pooled / base, 4),
                                          reduction_pct=round(100 * (1 - pooled / base), 2))
        off = gz(R2 / f"{seed}-off.json.gz")
        out2["writing_off_all_zero"] = all(v == 0.0 for row in off for arm in row.values()
                                           for h in ("LR", "RL") for ch in arm[h]["m"] for v in ch)
        rep["mr02"][str(seed)] = out2
    print(json.dumps(rep, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
