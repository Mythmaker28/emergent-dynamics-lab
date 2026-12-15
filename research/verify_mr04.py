"""Read-only MR04 endpoint check from nine-cell patterns. Ratios are fractions."""
import csv
from decimal import Decimal as D, localcontext
import gzip
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1] / "results/memory-restoration-04/paired-01"
SEEDS = range(73125103, 73125107)


def contrast(v):
    return sum(v[i+2] - v[i] for i in (0, 3, 6)) / D(3)


def rms(v):
    return (sum(x*x for x in v) / D(9)).sqrt()


def ratio(num, den):
    return num / den if abs(den) > D("1e-12") else None


def endpoints(pre, intact_on, intact_off, global_on, global_off):
    interaction = [a-b-c+d for a,b,c,d in zip(intact_on, intact_off, global_on, global_off, strict=True)]
    i = contrast(interaction)
    scale = min(abs(contrast(intact_off)), abs(contrast(global_on)))
    spatial = min(rms(intact_off), rms(global_on))
    q = ratio(abs(i), scale)
    return dict(I=i, q=q, q_rms=ratio(rms(interaction), spatial),
                global_on_over_pre=ratio(contrast(global_on), contrast(pre)),
                q_le_1pct=None if q is None else q <= D("0.01"))


def audit(data, seed):
    with localcontext() as ctx:
        ctx.prec = 48
        saved = {}
        for mode in ("on", "off"):
            for h in ("LR", "RL"):
                series = data[mode][h]
                if len(series) != 17:
                    raise ValueError(f"{seed} {mode} {h} horizon")
                for t in range(17):
                    row = series[t] if isinstance(series, list) else series[str(t)]
                    for arm in ("intact", "global"):
                        record = row[arm]
                        label = f"{seed} {mode} {h} {t} {arm}"
                        if record["occupied"] != 9:
                            raise ValueError(label + " support loss")
                        m = record["m"]
                        if len(m) != 2 or any(len(v) != 9 for v in m):
                            raise ValueError(label + " patch shape")
                        for k, v in enumerate(m):
                            if any(not (-1 <= x <= 1) for x in v):
                                raise ValueError(label + " invalid concentration")
                            if arm == "global" and (mode == "off" or t == 0) and any(v):
                                raise ValueError(label + " nonzero blank")
                            if t in (0, 16):
                                saved[mode,h,t,arm,k] = v
                                if t == 0 and mode == "off" and v != saved["on",h,t,arm,k]:
                                    raise ValueError(label + " unmatched start")

        rows = []
        for k, channel in enumerate(("fast", "slow")):
            def paired(mode, arm, t=16):
                a, b = (saved[mode,h,t,arm,k] for h in ("LR", "RL"))
                return [x-y for x,y in zip(a,b)]
            measures = endpoints(paired("on","intact",0), paired("on","intact"),
                                 paired("off","intact"), paired("on","global"),
                                 paired("off","global"))
            rows.append(dict(seed=seed, channel=channel, **measures))
        return rows


if __name__ == "__main__":
    rows = []
    for seed in SEEDS:
        with gzip.open(ROOT / f"{seed}.json.gz") as stream:
            rows.extend(audit(json.load(stream, parse_float=D), seed))
    writer = csv.DictWriter(sys.stdout, fieldnames=rows[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
