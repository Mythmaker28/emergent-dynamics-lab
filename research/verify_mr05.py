"""Reconstruct MR05's four history contrasts solely from stored concentrations."""
import csv
from decimal import Decimal as D, localcontext
import gzip
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1] / "results/memory-restoration-05/paired-01"
HISTORIES = ("LRLR", "LRRL", "RLLR", "RLRL")


def score(m):
    return sum((m[i+2] - m[i] for i in (0, 3, 6)), D(0)) / 3


def effects(s):
    a, b, c, d = (s[h] for h in HISTORIES)
    early1, early2 = a-c, b-d
    early = (early1+early2)/2
    late = ((a-b)+(c-d))/2
    return dict(E1=early1, E2=early2, E=early, L=late, J=early1-early2,
                E_over_L=early/late if late else None)


def audit(data, seed):
    with localcontext() as ctx:
        ctx.prec = 48
        final = {}
        for history in HISTORIES:
            for mode in ("on", "off"):
                series = data[history][mode]
                if len(series) != 17:
                    raise ValueError(f"{seed} {history} {mode} horizon")
                for t in range(17):
                    row = series[t] if isinstance(series, list) else series[str(t)]
                    for arm in ("intact", "global"):
                        label = f"{seed} {history} {mode} {t} {arm}"
                        record = row[arm]
                        if record["occupied"] != 9:
                            raise ValueError(label + " support loss")
                        m = record["m"]
                        if len(m) != 2 or any(len(v) != 9 for v in m):
                            raise ValueError(label + " patch shape")
                        if any(not (-1 <= x <= 1) for v in m for x in v):
                            raise ValueError(label + " invalid concentration")
                        if arm == "global" and (mode == "off" or t == 0):
                            if any(x for v in m for x in v):
                                raise ValueError(label + " nonzero blank")
                        if mode == "on" and t == 16 and arm == "global":
                            final[history] = tuple(score(v) for v in m)
        return [dict(seed=seed, channel=name,
                     **effects({h: final[h][k] for h in HISTORIES}))
                for k, name in enumerate(("fast", "slow"))]


if __name__ == "__main__":
    rows = []
    for seed in range(73125101, 73125107):
        with gzip.open(ROOT / f"{seed}.json.gz") as stream:
            rows.extend(audit(json.load(stream, parse_float=D), seed))
    writer = csv.DictWriter(sys.stdout, fieldnames=rows[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
