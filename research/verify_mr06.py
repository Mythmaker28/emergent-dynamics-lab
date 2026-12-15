"""Independent Decimal reader for MR06 and its frozen MR05 calibrations."""
import csv
from decimal import Decimal as D, localcontext
import gzip
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
R3 = ROOT/"results/memory-restoration-03/paired-01"
R5 = ROOT/"results/memory-restoration-05/paired-01"
R6 = ROOT/"results/memory-restoration-06/paired-01"
H5 = ("LRLR", "LRRL", "RLLR", "RLRL")
H6 = ("LLRRLR", "LRLRLR", "RLLRLR")


def score(values):
    return sum((values[i+2]-values[i] for i in (0, 3, 6)), D(0))/D(3)


def paired(data, histories, channel):
    return {h: score(data[h]["on"][16]["global"]["m"][channel]) for h in histories}


def fit(seed, channel):
    d5 = json.loads(gzip.decompress((R5/f"{seed}.json.gz").read_bytes()), parse_float=D)
    x = paired(d5, H5, channel)
    a, b, c, d = (x[h] for h in H5)
    early = (a-c+b-d)/2
    late = (a-b+c-d)/2
    d3 = json.loads(gzip.decompress((R3/f"{seed}-on.json.gz").read_bytes()), parse_float=D)
    baseline = score(d3["base"][16]["LR"]["m"][channel])-score(d3["base"][16]["RL"]["m"][channel])
    mean = (baseline/late-D(1)-early/late)/2
    sigma = (early/late-mean*mean).sqrt()
    rates = (mean-sigma, mean+sigma)
    if not D(0) < rates[0] <= rates[1] < D(1):
        raise ValueError("inadmissible fit")
    return rates, late


def audit(data, seed):
    with localcontext() as ctx:
        ctx.prec = 48
        for history in H6:
            for mode in ("on", "off"):
                if len(data[history][mode]) != 17:
                    raise ValueError("horizon")
                for lag, item in enumerate(data[history][mode]):
                    for arm in ("intact", "global"):
                        frame = item[arm]
                        if frame["occupied"] != 9:
                            raise ValueError("support loss")
                        if len(frame["m"]) != 2 or any(len(v) != 9 for v in frame["m"]):
                            raise ValueError("shape")
                        if arm == "global" and (mode == "off" or lag == 0) and any(
                                v for channel in frame["m"] for v in channel):
                            raise ValueError("nonzero blank")
        result = []
        for channel in (0, 1):
            rates, late = fit(seed, channel)
            x = paired(data, H6, channel)
            for left, right, name, power in ((H6[0], H6[1], "middle", 3),
                                               (H6[1], H6[2], "early", 4)):
                observed = x[left]-x[right]
                predicted = late*sum(r**power for r in rates)/2
                error = abs(observed/predicted-D(1))
                result.append(dict(seed=seed, channel=channel, pair=name,
                                   observed=observed, predicted=predicted,
                                   relative_error=error, sign_pass=observed>D("1e-12"),
                                   accuracy_pass=error<=D(".01")))
        return result


if __name__ == "__main__":
    rows = []
    for seed in range(73125101, 73125107):
        with gzip.open(R6/f"{seed}.json.gz") as stream:
            rows.extend(audit(json.load(stream, parse_float=D), seed))
    writer = csv.DictWriter(sys.stdout, fieldnames=rows[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
