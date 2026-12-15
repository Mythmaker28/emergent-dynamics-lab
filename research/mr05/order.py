"""MR05 crossed early/late blocks. No new world or engine parameter."""
import argparse
import csv
import gzip
import json
import math
from pathlib import Path
import tempfile
import time

import numpy as np

from research.mr00.checkpoint import dumps, loads, validate
from research.mr00.comparison import same_state
from research.mr00.pilot import DEV, encode, environment, sha, save
from research.mr00.source import cc
from research.mr01.design import coordinates, signal
from research.mr01.pilot import SEEDS, root
from research.mr04.interaction import (ARMS, FRESH, MODES, OLD, code as prior_code, series)

HERE = Path(__file__).resolve().parent
REFERENCE = HERE.parents[1] / "results/memory-restoration-05/paired-01"
WORLDS = SEEDS + FRESH
HISTORIES = ("LRLR", "LRRL", "RLLR", "RLRL")


def schedule(h):
    if h not in HISTORIES:
        raise ValueError("history")
    pulse = {"L": (.03, 0.), "R": (0., .03)}
    return [pulse[side] for side in h for _ in range(8)] + [(.015, .015)]*4 + [(0., 0.)]*8


def drive(base, coords, h):
    eng = cc.build(cc.MEM_INTACT)
    y, x = coords
    s = base.copy()
    for left, right in schedule(h):
        s.N[y[::3], x[::3]] += left
        s.N[y[2::3], x[2::3]] += right
        s = eng.step(s)
        validate(eng, s)
    return s


def contrasts(values, baseline, supported=True):
    """S = right minus left. First two histories start with LR, first and third end in LR."""
    a, b, c, d = values
    e1, e2 = a-c, b-d
    early, late = (e1+e2)/2, ((a-b)+(c-d))/2
    ratio = early/late if supported and abs(late) > 1e-12 else None
    # A geometric block kernel (r^3, r^2, r, 1) gives E/L=r^2
    # and B/L=(1+r)^2 for the archived LLRR versus RRLL.
    predicted = late*(1+math.sqrt(ratio))**2 if ratio is not None and 0 < ratio < 1 else None
    error = (abs(predicted-baseline)/abs(baseline) if predicted is not None and
             baseline is not None and abs(baseline) > 1e-12 else None)
    return dict(E1=e1, E2=e2, E=early, L=late, J=e1-e2, ratio=ratio, B=baseline,
                predicted_B=predicted, relative_error=error, support=supported,
                prefix_pass=(min(e1, e2) > 1e-12 and early < late) if supported else None,
                geometric_pass=error <= .01 if error is not None else None)


def rows(seed, data, steps):
    old = None if seed == DEV else json.loads(gzip.decompress(
        (OLD/f"{seed}-on.json.gz").read_bytes()))["base"]
    supported = True
    for t in range(steps+1):
        for h in HISTORIES:
            for mode in MODES:
                row = data[h][mode][t]
                if (mode == "off" or t == 0) and np.any(row["global"]["m"]):
                    raise ValueError("blank")
                supported &= all(row[a]["occupied"] == 9 for a in ARMS)
        for mode in MODES:
            for arm in ARMS:
                scores = [signal(np.array(data[h][mode][t][arm]["m"])) for h in HISTORIES]
                for k in (0, 1):
                    baseline = None
                    if old and mode == "on" and arm == "global":
                        x, y = (old[t][h] for h in ("LR", "RL"))
                        if min(x["occupied"], y["occupied"]) != 9:
                            raise ValueError("prior support")
                        baseline = float(signal(np.subtract(x["m"], y["m"]))[k])
                    yield dict(seed=seed, lag=t, channel=k, mode=mode, arm=arm,
                               **contrasts([float(v[k]) for v in scores], baseline, supported))


def world(seed, steps, budget):
    if seed == DEV:
        base = root(seed)
    else:
        eng, base, original = loads(gzip.decompress((OLD/f"{seed}.npz.gz").read_bytes()))
        if original != seed or base.step != 800 or eng.mem != cc.MEM_INTACT:
            raise ValueError("checkpoint provenance")
    coords = coordinates(base)
    peaks = dict.fromkeys(("err_concentration", "err_cohorts", "err_extensive"), 0.)
    data = {}
    for h in HISTORIES:
        s = drive(base, coords, h)
        _, original, _ = loads(dumps(cc.build(cc.MEM_INTACT), s, seed))
        same_state(s, original)
        if original.step != 844:
            raise ValueError("clock")
        data[h] = {m: series(original, m, coords, steps, peaks, budget) for m in MODES}
    return data, dict(peaks=peaks, coords=np.column_stack(coords).tolist())


def protocol(bench):
    paths = [OLD/f"{seed}{suffix}" for seed in WORLDS for suffix in (".npz.gz", "-on.json.gz")]
    code = dict(**prior_code(), mr05={p.name: sha(p.read_bytes()) for p in HERE.glob("*.py")})
    return dict(code=code, environment=environment(), seeds=[DEV] if bench else list(WORLDS),
                steps=3 if bench else 16, histories=list(HISTORIES),
                bindings={} if bench else {p.name: sha(gzip.decompress(p.read_bytes())) for p in paths},
                max_seconds=180, max_bytes=250_000_000, cadence=1)


def run(output, bench=False):
    plan = protocol(bench)
    if not bench:
        frozen = json.loads((HERE/"manifest.json").read_bytes())
        if any(frozen[key] != value for key, value in plan.items()):
            raise ValueError("frozen lot, runtime or inputs differ")
        plan = frozen
    output.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    inventory = {str(seed): dict(status="pending") for seed in plan["seeds"]}
    save(output/"inventory.json", inventory)

    def budget():
        if (time.monotonic()-started > plan["max_seconds"] or
                sum(f.stat().st_size for f in output.iterdir()) + 4_000_000 > plan["max_bytes"]):
            raise RuntimeError("time or storage cap")

    for seed in plan["seeds"]:
        item = inventory[str(seed)]
        item.update(status="started")
        save(output/"inventory.json", inventory)
        try:
            data, record = world(seed, plan["steps"], budget)
            payload = encode(data)
            (output/f"{seed}.json.gz").write_bytes(gzip.compress(payload, mtime=0))
            result = list(rows(seed, data, plan["steps"]))
            with (output/f"{seed}.csv").open("x", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=result[0].keys(), lineterminator="\n")
                writer.writeheader()
                writer.writerows(result)
            item.update(**record, payload_sha256=sha(payload),
                        support=all(r["support"] for r in result),
                        endpoints=[{k: r[k] for k in ("channel", "prefix_pass", "geometric_pass")}
                                   for r in result if r["lag"] == plan["steps"] and
                                   r["mode"] == "on" and r["arm"] == "global"])
            budget()
            item.update(status="complete")
        except Exception as exc:
            item.update(status="STOP "+repr(exc))
            raise
        finally:
            save(output/"inventory.json", inventory)
    timing = dict(seconds=time.monotonic()-started, plan_sha256=sha(encode(plan)),
                  data_bytes=sum(f.stat().st_size for f in output.iterdir()))
    save(output/"timing.json", timing)
    print(timing)


def replay():
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/"run"
        run(path)
        for p in path.iterdir():
            if p.name == "timing.json":
                continue
            decode = gzip.decompress if p.suffix == ".gz" else bytes
            if decode(p.read_bytes()) != decode((REFERENCE/p.name).read_bytes()):
                raise ValueError("replay mismatch: " + p.name)
    print("MR05 matched all 1536 non-sham transitions and 768 sham controls")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["bench", "pilot", "replay"])
    parser.add_argument("output", nargs="?", type=Path)
    opt = parser.parse_args()
    if opt.mode == "replay":
        replay()
    elif opt.output:
        run(opt.output, opt.mode == "bench")
    else:
        parser.error("provide a fresh output directory")
