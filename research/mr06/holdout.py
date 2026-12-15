"""MR06. Predict two unused six-block schedule contrasts from frozen MR05 fits."""
import argparse
import csv
import gzip
import json
from pathlib import Path
import tempfile
import time

import numpy as np

from research.mr00.checkpoint import dumps, loads, validate
from research.mr00.comparison import same_state
from research.mr00.pilot import DEV, encode, environment, sha, save
from research.mr00.source import cc
from research.mr01.design import coordinates, signal
from research.mr01.pilot import root
from research.mr04.interaction import ARMS, MODES, OLD, code as prior_code, series
from research.mr05.order import WORLDS
from research.report_mr05 import report as mr05_report, two_rates

HERE = Path(__file__).resolve().parent
REFERENCE = HERE.parents[1] / "results/memory-restoration-06/paired-01"
MR05 = HERE.parents[1] / "results/memory-restoration-05/paired-01"
HISTORIES = ("LLRRLR", "LRLRLR", "RLLRLR")
PAIRS = (("LLRRLR", "LRLRLR", "middle"),
         ("LRLRLR", "RLLRLR", "early"))


def schedule(history):
    if history not in HISTORIES:
        raise ValueError("history")
    pulse = {"L": (.03, 0.), "R": (0., .03)}
    return ([pulse[side] for side in history for _ in range(8)]
            + [(.015, .015)]*4 + [(0., 0.)]*8)


def drive(base, coords, history):
    engine = cc.build(cc.MEM_INTACT)
    y, x = coords
    state = base.copy()
    for left, right in schedule(history):
        state.N[y[::3], x[::3]] += left
        state.N[y[2::3], x[2::3]] += right
        state = engine.step(state)
        validate(engine, state)
    return state


def prediction(early, late, baseline):
    r1, r2 = two_rates(early, late, baseline)
    return dict(rates=[r1, r2],
                middle=late*(r1**3+r2**3)/2,
                early=late*(r1**4+r2**4)/2)


def calibrations():
    result = {}
    for row in mr05_report(MR05):
        result[f"{row['seed']}/{row['channel']}"] = prediction(row["E"], row["L"], row["B"])
    return result


def rows(seed, data, steps, fitted):
    supported = True
    for lag in range(steps+1):
        for history in HISTORIES:
            for mode in MODES:
                item = data[history][mode][lag]
                supported &= all(item[arm]["occupied"] == 9 for arm in ARMS)
                if (mode == "off" or lag == 0) and np.any(item["global"]["m"]):
                    raise ValueError("blank memory control")
        for mode in MODES:
            for arm in ARMS:
                values = {history: signal(np.array(data[history][mode][lag][arm]["m"]))
                          for history in HISTORIES}
                for channel in (0, 1):
                    for left, right, name in PAIRS:
                        observed = float(values[left][channel]-values[right][channel])
                        target = (fitted.get(f"{seed}/{channel}", {}).get(name)
                                  if mode == "on" and arm == "global" else None)
                        error = (abs(observed-target)/abs(target) if target is not None
                                 and abs(target) > 1e-12 and supported else None)
                        yield dict(seed=seed, lag=lag, channel=channel, mode=mode, arm=arm,
                                   pair=name, observed=observed, predicted=target,
                                   relative_error=error, support=supported,
                                   sign_pass=(observed > 1e-12) if target is not None and supported else None,
                                   accuracy_pass=(error <= .01) if error is not None else None)


def world(seed, steps, budget):
    if seed == DEV:
        base = root(seed)
    else:
        engine, base, original = loads(gzip.decompress((OLD/f"{seed}.npz.gz").read_bytes()))
        if original != seed or base.step != 800 or engine.mem != cc.MEM_INTACT:
            raise ValueError("checkpoint provenance")
    coords = coordinates(base)
    peaks = dict.fromkeys(("err_concentration", "err_cohorts", "err_extensive"), 0.)
    data = {}
    for history in HISTORIES:
        state = drive(base, coords, history)
        _, clone, _ = loads(dumps(cc.build(cc.MEM_INTACT), state, seed))
        same_state(state, clone)
        if clone.step != 860:
            raise ValueError("clock")
        data[history] = {mode: series(clone, mode, coords, steps, peaks, budget)
                         for mode in MODES}
    return data, dict(peaks=peaks, coords=np.column_stack(coords).tolist())


def code():
    mr05 = HERE.parent/"mr05"
    return dict(**prior_code(),
                mr05={p.name: sha(p.read_bytes()) for p in mr05.glob("*.py")},
                mr06={p.name: sha(p.read_bytes()) for p in HERE.glob("*.py")})


def protocol(bench):
    checkpoint = [OLD/f"{seed}.npz.gz" for seed in WORLDS]
    old = list(MR05.glob("731251*.json.gz")) + list(MR05.glob("731251*.csv"))
    return dict(code=code(), environment=environment(), seeds=[DEV] if bench else list(WORLDS),
                steps=3 if bench else 16, histories=list(HISTORIES), pairs=[list(x) for x in PAIRS],
                fits={} if bench else calibrations(),
                bindings={} if bench else {p.relative_to(HERE.parents[1]).as_posix():
                                            sha(gzip.decompress(p.read_bytes()) if p.suffix == ".gz"
                                                else p.read_bytes()) for p in checkpoint+old},
                max_seconds=180, max_bytes=250_000_000, cadence=1)


def run(output, bench=False):
    plan = protocol(bench)
    if not bench:
        frozen = json.loads((HERE/"manifest.json").read_bytes())
        if any(frozen[key] != value for key, value in plan.items()):
            raise ValueError("frozen lot, runtime, fit or inputs differ")
        plan = frozen
    output.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    inventory = {str(seed): dict(status="pending") for seed in plan["seeds"]}
    save(output/"inventory.json", inventory)

    def budget():
        size = sum(p.stat().st_size for p in output.iterdir())
        if time.monotonic()-started > plan["max_seconds"] or size+4_000_000 > plan["max_bytes"]:
            raise RuntimeError("time or storage cap")

    for seed in plan["seeds"]:
        item = inventory[str(seed)]
        item["status"] = "started"
        save(output/"inventory.json", inventory)
        try:
            data, record = world(seed, plan["steps"], budget)
            payload = encode(data)
            (output/f"{seed}.json.gz").write_bytes(gzip.compress(payload, mtime=0))
            result = list(rows(seed, data, plan["steps"], plan["fits"]))
            with (output/f"{seed}.csv").open("x", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=result[0].keys(), lineterminator="\n")
                writer.writeheader()
                writer.writerows(result)
            endpoint = [r for r in result if r["lag"] == plan["steps"] and
                        r["mode"] == "on" and r["arm"] == "global"]
            item.update(**record, payload_sha256=sha(payload),
                        support=all(r["support"] for r in result),
                        endpoints=[{k: r[k] for k in ("channel", "pair", "sign_pass", "accuracy_pass")}
                                   for r in endpoint], status="complete")
            budget()
        except Exception as exc:
            item["status"] = "STOP "+repr(exc)
            raise
        finally:
            save(output/"inventory.json", inventory)
    save(output/"timing.json", dict(seconds=time.monotonic()-started,
         plan_sha256=sha(encode(plan)), data_bytes=sum(p.stat().st_size for p in output.iterdir())))


def replay():
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/"run"
        run(path)
        for p in path.iterdir():
            if p.name == "timing.json":
                continue
            decode = gzip.decompress if p.suffix == ".gz" else bytes
            if decode(p.read_bytes()) != decode((REFERENCE/p.name).read_bytes()):
                raise ValueError("replay mismatch: "+p.name)
    print("MR06 matched all 1152 non-sham transitions and 576 sham controls")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("bench", "pilot", "replay"))
    parser.add_argument("output", nargs="?", type=Path)
    args = parser.parse_args()
    if args.mode == "replay":
        replay()
    elif args.output:
        run(args.output, args.mode == "bench")
    else:
        parser.error("provide a fresh output directory")
