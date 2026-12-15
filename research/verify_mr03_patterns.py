"""Recompute the archived MR03 spatial contrasts with decimal arithmetic.

This reader uses only Python's standard library. No simulation, fit, score,
published CSV, or table supplies a value to the reconstruction. The published
values are checked afterwards. All concentrations retain their native units
until the table and explicitly marked output in millionths.
"""
import csv
from decimal import Decimal as D, localcontext
import gzip
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "results/memory-restoration-03/paired-01"
TABLE = ROOT / "paper/memory-restoration-v3/manuscript/values.tex"
STRATA = {"seen": (73125101, 73125102), "new": (73125103, 73125104, 73125105, 73125106)}
CHANNELS = ("fast", "slow")
ARMS = ("base", "N", "c", "Nc", "rho", "uv", "null")
TERMS = ("clip", "dc_copy", "dc_removal", "dc_transport", "diffuse", "forget",
         "mask", "template", "write")
TIE = D("1e-12")
MILLION = D(10**6)


def require(ok, label):
    if not ok:
        raise ValueError(label)


def compare(value, ref, label):
    require(abs(value-ref) <= TIE + D("1e-10")*abs(ref), label)


def ratio(num, den):
    return num/den if abs(den) > TIE else None


def load_series(seed, mode):
    with gzip.open(DATA / f"{seed}-{mode}.json.gz") as f:
        return json.load(f, parse_float=D)


def read(row, k, blank, null):
    """Difference the two maps first, then project onto the fixed spatial axis."""
    patches = []
    for history in ("LR", "RL"):
        site = row[history]
        require(len(site["rho"]) == 9 and all(r > D("0.0001") for r in site["rho"]),
                "support loss invalidates this complete-support report")
        require(len(site["m"]) == 2, "channel count")
        m = site["m"][k]
        require(len(m) == 9 and all(-1 <= v <= 1 for v in m), "invalid patch")
        if blank:
            require(not any(m), "nonzero blank memory")
        patches.append(m)
    diff = [left-right for left, right in zip(*patches)]
    if null:
        require(not any(diff), "nonzero null difference")
    delta = sum((diff[i+2]-diff[i]) for i in (0, 3, 6))/3
    # The centre column has zero weight in delta but must enter the patch RMS.
    compare((sum(v*v for v in diff)/9).sqrt(), row["metrics"]["patch_rms"][k], "patch RMS")
    return delta


def balance(seq, k, t):
    parts = dict.fromkeys(TERMS, D(0))
    for row in seq[1:t+1]:
        for history, sign in (("LR", 1), ("RL", -1)):
            values = row[history]["terms"]
            require(values.keys() == parts.keys(), "operation inventory")
            for key, vec in values.items():
                parts[key] += sign * vec[k]
    compare(sum(parts.values()), read(seq[t], k, False, False), "integrated ledger")
    return {key: value*MILLION for key, value in parts.items()}


def verify_csv(path, records):
    remaining = set(records)
    with path.open(newline="") as stream:
        for r in csv.DictReader(stream):
            key = int(r["seed"]), r["mode"], r["channel"], int(r["t"])
            require(key in remaining, f"unknown or duplicate row {key}")
            remaining.remove(key)
            d = records[key]
            require(key[0] in STRATA[r["stratum"]] and r["support_ok"] == "True", "stratum/support")
            values = dict(d, interaction=d["Nc"]-d["c"]-d["N"]+d["base"],
                          Nc_minus_N=d["Nc"]-d["N"], rho_minus_Nc=d["rho"]-d["Nc"])
            for num, den in (("N", "base"), ("Nc", "N")):
                v = ratio(d[num], d[den])
                values[num+"_over_"+den] = v
                values["abs_"+num+"_over_"+den] = abs(v) if v is not None else None
            for field, value in values.items():
                if value is None:
                    require(r[field] == "", f"undefined {field} at {key}")
                else:
                    compare(D(r[field]), value, f"{field} at {key}")
    require(not remaining, "incomplete CSV")


def verify_table(lines, records):
    """Check all six numerical columns, channel names, seed labels and strata."""
    expected = []
    for group, seeds in STRATA.items():
        if group == "new":
            expected.append([r"\midrule"])
        for seed in seeds:
            for channel in CHANNELS:
                d = records[seed, "on", channel, 16]
                suffix = str(seed)[-3:] if channel == "fast" else ""
                fields = [f"{d[key]*MILLION:.{n}f}" for key, n in zip(ARMS[:-1], (2,3,2,4,4,5))]
                expected.append([suffix, channel, *fields])
    rows = [[s.strip() for s in line.strip().removesuffix(r"\\").split("&")] for line in lines]
    require(len(rows) == len(expected), "table length")
    for number, (row, want) in enumerate(zip(rows, expected), 1):
        require(row == want, f"table line {number}: {row} vs {want}")


def span(values):
    return [float(min(values)), float(max(values))]


def summarize(records, seeds):
    per_arm = {key: [] for key in ("N/base", "Nc/base", "Nc/N", "|rho-Nc|/|Nc|")}
    crossings, one, two, uv = {}, [], [], []
    for seed in seeds:
        crossings[seed] = []
        for channel in CHANNELS:
            seq = [records[seed, "on", channel, t] for t in range(17)]
            d = seq[-1]
            nc = [s["Nc"] for s in seq]
            require(abs(nc[1]) <= TIE and nc[2] < -TIE and nc[16] > TIE, "Nc signs")
            require(TIE < d["Nc"] < d["N"] < d["base"], "comparator order")
            require(d["rho"] > abs(d["uv"]), "density comparison")
            one.append(abs(nc[1]))
            two.append(nc[2]*MILLION)
            uv.append(abs(d["uv"])*MILLION)
            crossings[seed].append(next(t for t in range(3, 17) if nc[t] > TIE))
            for num, den in (("N", "base"), ("Nc", "base"), ("Nc", "N")):
                per_arm[num+"/"+den].append(100*ratio(d[num], d[den]))
            per_arm["|rho-Nc|/|Nc|"].append(100*abs(ratio(d["rho"]-d["Nc"], d["Nc"])))
    return dict(percent={k: span(v) for k,v in per_arm.items()}, plus1_abs_max=float(max(one)),
                plus2_millionths=span(two), first_positive_fast_slow=crossings,
                uv_abs_max_millionths=float(max(uv)))


def audit():
    with localcontext() as ctx:
        ctx.prec = 48
        records, example = {}, {}
        seeds = STRATA["seen"] + STRATA["new"]
        inventory = json.loads((DATA/"inventory.json").read_bytes())
        require(inventory == {str(s): "complete" for s in seeds}, "world inventory")
        for seed in seeds:
            for mode in ("on", "off"):
                data = load_series(seed, mode)
                require(set(data) == set(ARMS) and all(len(s)==17 for s in data.values()), "series inventory")
                for k, channel in enumerate(CHANNELS):
                    for t in range(17):
                        records[seed,mode,channel,t] = {
                            a: read(data[a][t], k, mode=="off" or t==0, a=="null") for a in ARMS}
                    if seed == 73125103 and mode == "on" and k == 0:
                        for t in (2, 16):
                            parts = balance(data["Nc"], k, t)
                            example[t] = dict(write=float(parts["write"]), transport=float(parts["dc_transport"]),
                                              forgetting=float(parts["forget"]),
                                              smoothing=float(parts["diffuse"]+parts["template"]),
                                              total=float(sum(parts.values())))
        verify_csv(DATA/"contrasts.csv", records)
        verify_table(TABLE.read_text().splitlines(), records)
        return dict(csv_rows=len(records), table_values=len(seeds)*2*6, world103_fast_Nc_millionths=example,
                    **{label: summarize(records, group) for label,group in STRATA.items()})


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
