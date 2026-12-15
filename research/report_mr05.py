"""Read the whole MR05 inventory, cross-check the 12 endpoints in Decimal."""
import csv
from decimal import Decimal as D, localcontext
import gzip
import json

from research.mr05.order import HERE, OLD, REFERENCE, WORLDS, rows, sha
from research.verify_mr05 import audit, score


def require(ok, label):
    if not ok:
        raise ValueError(label)


def near(value, ref):
    if ref is None:
        return value is None
    return abs(float(value)-float(ref)) <= 1e-12+1e-10*abs(float(ref))


def checked(seed, payload, table):
    """Independent prediction B = E + 2 sqrt(E L) + L within the admissible range."""
    with localcontext() as ctx:
        ctx.prec = 48
        old = json.loads(gzip.decompress((OLD/f"{seed}-on.json.gz").read_bytes()),
                         parse_float=D)["base"][16]
        result = audit(json.loads(payload, parse_float=D), seed)
        for k, item in enumerate(result):
            r = next(v for v in table if v["channel"] == k and v["lag"] == 16 and
                     v["arm"] == "global" and v["mode"] == "on")
            for key in ("E1", "E2", "E", "L", "J"):
                require(near(r[key], item[key]), key)
            b = score(old["LR"]["m"][k])-score(old["RL"]["m"][k])
            e, late = item["E"], item["L"]
            pred = None
            if abs(late) > D("1e-12") and 0 < e/late < 1:
                pred = e + late + D(2)*(e*late).sqrt()*(1 if late > 0 else -1)
            err = abs(pred/b-1) if pred is not None and abs(b) > D("1e-12") else None
            require(near(r["predicted_B"], pred) and near(r["B"], b), "block calibration")
            require(near(r["relative_error"], err), "ratio")
            require(r["prefix_pass"] == (min(item["E1"], item["E2"]) > D("1e-12") and e < late),
                    "prefix verdict")
            require(r["geometric_pass"] == (err <= D(".01") if err is not None else None),
                    "geometric verdict")
            yield r


def report(path=REFERENCE):
    inv = json.loads((path/"inventory.json").read_bytes())
    require(set(inv) == set(map(str, WORLDS)), "inventory")
    require(sha((HERE/"manifest.json").read_bytes()) ==
            json.loads((path/"timing.json").read_bytes())["plan_sha256"], "manifest")
    for seed in WORLDS:
        raw = gzip.decompress((path/f"{seed}.json.gz").read_bytes())
        rec = inv[str(seed)]
        require(rec["status"] == "complete" and rec["payload_sha256"] == sha(raw), "payload")
        table = list(rows(seed, json.loads(raw), 16))
        with (path/f"{seed}.csv").open() as stream:
            for a, b in zip(csv.DictReader(stream), table, strict=True):
                require(a.keys() == b.keys(), "columns")
                for key, v in b.items():
                    require(near(a[key], v) if isinstance(v, float) else
                            a[key] == ("" if v is None else str(v)), key)
        results = list(checked(seed, raw, table))
        require(rec["support"] and rec["endpoints"] == [
            {k: r[k] for k in ("channel", "prefix_pass", "geometric_pass")} for r in results],
            "support or verdict")
        yield from results


def two_rates(early, late, base):
    """Post hoc counterexample only. Equal shares of the late contrast, not equal gains."""
    if late <= 1e-12:
        raise ValueError("late contrast")
    m2 = early/late
    mean = (base/late - 1 - m2)/2
    if m2 < mean**2:
        raise ValueError("negative variance")
    sigma = (m2 - mean**2)**.5
    rates = (mean-sigma, mean+sigma)
    if not 0 < rates[0] <= rates[1] < 1:
        raise ValueError("inadmissible rates")

    def read(history):
        result = 0.
        for r in rates:
            state = 0.
            for side in history:
                state = r*state + (1 if side == "R" else -1)
            result += state*late/(4*(1-r))
        return result

    a, b, c, d = (read(h) for h in ("LRLR", "LRRL", "RLLR", "RLRL"))
    require(near((a+b-c-d)/2, early), "two rates E")
    require(near((a+c-b-d)/2, late), "two rates L")
    require(near(read("LLRR")-read("RRLL"), base), "two rates B")
    require(near(a-c-b+d, 0), "model has zero interaction")
    return rates


if __name__ == "__main__":
    data = list(report())
    print("seed channel E1 E2 E L J B predicted_B (millionths) E/L error (%)")
    for x in data:
        print(x["seed"], x["channel"],
              *[round(x[k]*1e6, 6) if x[k] is not None else None
                for k in ("E1", "E2", "E", "L", "J", "B", "predicted_B")],
              *[round(x[k]*100, 6) if x[k] is not None else None
                for k in ("ratio", "relative_error")])
    print("Post hoc example, rates per eight-step block. Reconstructed E,L,B only.")
    for x in data:
        print(x["seed"], x["channel"], *two_rates(x["E"], x["L"], x["B"]))
