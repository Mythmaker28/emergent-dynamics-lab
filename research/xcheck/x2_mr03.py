"""X2 · independent recomputation of the MR03 headline numbers from raw patches (Claude).

Written from the frozen readout definition in research/mr03/manifest.json, WITHOUT importing
anything from research/mr0* or reading the derived CSV/README numbers as inputs:

  per history h in {LR, RL}, channel k: r_h,k = mean(m over right column) - mean(m over left column)
  signed paired contrast Delta_k = r_LR,k - r_RL,k

The 3x3 patch values `m[k]` are ordered like the world's `coords` list (row, col). Columns are
identified from those coordinates (torus wrap handled by the column offsets around the centre),
not from a hard-coded index pattern. The stored per-history `score` is NOT used for the result;
it is only compared afterwards as a consistency check.

Usage, from the repository root:  python research/xcheck/x2_mr03.py results/memory-restoration-03/paired-01
Prints a JSON report; exit code 1 if any check against the published CSV fails.
"""
import csv
import gzip
import json
import sys
from pathlib import Path

SIZE = 64
ARMS = ("base", "N", "c", "Nc", "rho", "uv", "null")
CH = ("fast", "slow")
NEW = (73125103, 73125104, 73125105, 73125106)
SEEN = (73125101, 73125102)


def columns(coords):
    """Return, for each of the 9 sites, -1 (left), 0, +1 (right) on the torus."""
    xs = sorted({x for _, x in coords})
    # unwrap: choose the column that has its two neighbours present as centre
    for cx in xs:
        if {(cx - 1) % SIZE, (cx + 1) % SIZE} <= set(xs):
            break
    else:
        raise ValueError("not a 3-column window")
    off = {(cx - 1) % SIZE: -1, cx: 0, (cx + 1) % SIZE: 1}
    return [off[x] for _, x in coords]


def readout(values, cols):
    right = [v for v, c in zip(values, cols) if c == 1]
    left = [v for v, c in zip(values, cols) if c == -1]
    assert len(right) == len(left) == 3
    return sum(right) / 3 - sum(left) / 3


def load(root, seed, mode):
    return json.loads(gzip.decompress((root / f"{seed}-{mode}.json.gz").read_bytes()))


def main(root):
    root = Path(root)
    D = {}             # D[seed][mode][arm][t][k] = signed contrast
    score_dev = 0.0    # max |own readout - stored score|
    support = True
    for seed in SEEN + NEW:
        cols = columns(json.loads((root / f"{seed}.json").read_text())["coords"])
        D[seed] = {}
        for mode in ("on", "off"):
            data = load(root, seed, mode)
            D[seed][mode] = {}
            for arm in ARMS:
                series = []
                for t, row in enumerate(data[arm]):
                    pair = []
                    for k in range(2):
                        r = {h: readout(row[h]["m"][k], cols) for h in ("LR", "RL")}
                        for h in r:
                            score_dev = max(score_dev, abs(r[h] - row[h]["score"][k]))
                            support &= row[h]["occupied"] == 9
                        pair.append(r["LR"] - r["RL"])
                    series.append(pair)
                D[seed][mode][arm] = series

    U = 1e6  # millionths of concentration
    rep = {"score_consistency_max_abs": score_dev, "support_all_9": support}
    t16 = {s: {a: D[s]["on"][a][16] for a in ARMS} for s in D}
    rep["table_t16_millionths"] = {str(s): {a: [round(v * U, 4) for v in t16[s][a]] for a in ARMS} for s in D}

    def rng(seeds, f):
        vals = [f(s, k) for s in seeds for k in range(2)]
        return [min(vals), max(vals)]
    pct = lambda a, b: (lambda s, k: 100 * t16[s][a][k] / t16[s][b][k])
    for name, seeds in (("new", NEW), ("seen", SEEN)):
        rep[f"{name}_N_over_base_pct"] = rng(seeds, pct("N", "base"))
        rep[f"{name}_Nc_over_base_pct"] = rng(seeds, pct("Nc", "base"))
        rep[f"{name}_Nc_over_N_pct"] = rng(seeds, pct("Nc", "N"))
    rep["new_rho_vs_Nc_rel_dev_pct"] = rng(NEW, lambda s, k: 100 * abs(t16[s]["rho"][k] - t16[s]["Nc"][k]) / abs(t16[s]["Nc"][k]))
    rep["all_rho_vs_Nc_rel_dev_pct"] = rng(SEEN + NEW, lambda s, k: 100 * abs(t16[s]["rho"][k] - t16[s]["Nc"][k]) / abs(t16[s]["Nc"][k]))
    rep["uv_abs_t16_max_millionths"] = max(abs(v) * U for s in D for v in t16[s]["uv"])
    rep["Nc_abs_t1_max_native"] = max(abs(v) for s in D for v in D[s]["on"]["Nc"][1])
    rep["Nc_sign_t2"] = sorted({(v > 0) - (v < 0) for s in D for v in D[s]["on"]["Nc"][2]})
    rep["Nc_sign_t16"] = sorted({(v > 0) - (v < 0) for s in D for v in t16[s]["Nc"]})
    rep["N_between_0_and_base_t16"] = all(0 < t16[s]["N"][k] < t16[s]["base"][k] for s in D for k in range(2))
    rep["Nc_smaller_than_N_t16"] = all(abs(t16[s]["Nc"][k]) < abs(t16[s]["N"][k]) for s in D for k in range(2))
    rep["rho_same_sign_as_Nc_and_larger_than_uv_t16"] = all(
        t16[s]["rho"][k] * t16[s]["Nc"][k] > 0 and abs(t16[s]["rho"][k]) > abs(t16[s]["uv"][k]) for s in D for k in range(2))
    # first strictly positive step after the first strictly negative one (descriptive)
    first = []
    for s in D:
        for k in range(2):
            seq = [D[s]["on"]["Nc"][t][k] for t in range(17)]
            neg = next(t for t in range(17) if seq[t] < -1e-12)
            first.append(next(t for t in range(neg, 17) if seq[t] > 1e-12))
    rep["Nc_first_positive_after_negative"] = [min(first), max(first)]
    rep["null_all_zero_from_t1"] = all(v == 0.0 for s in D for t in range(1, 17) for v in D[s]["on"]["null"][t])
    rep["writing_off_all_arms_zero"] = all(v == 0.0 for s in D for a in ARMS for row in D[s]["off"][a] for v in row)

    # Compare with the integrator's derived CSV (read only now, after the independent computation)
    worst = 0.0
    with open(root / "contrasts.csv") as f:
        for r in csv.DictReader(f):
            s, t, k = int(r["seed"]), int(r["t"]), CH.index(r["channel"])
            for a in ARMS:
                ref = float(r[a]); own = D[s][r["mode"]][a][t][k]
                if abs(own - ref) > 1e-12 + 1e-10 * abs(ref):
                    worst = max(worst, abs(own - ref))
                    rep.setdefault("csv_mismatches", []).append([s, r["mode"], a, t, r["channel"], ref, own])
    rep["csv_rows_checked_ok"] = "csv_mismatches" not in rep
    print(json.dumps(rep, indent=1))
    return 0 if rep["csv_rows_checked_ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
