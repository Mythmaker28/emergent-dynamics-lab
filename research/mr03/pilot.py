"""Bounded paired histories. Run from the repository root in an empty output path."""
import argparse
import gzip
import io
import json
from pathlib import Path
import time

import numpy as np

from research.mr00.checkpoint import FIELDS, dumps, loads, validate
from research.mr00.comparison import same_state
from research.mr00.ledger import observe, check
from research.mr00.pilot import DEV, encode, environment, sha, save
from research.mr00.source import cc
from research.mr01.design import LABELS, coordinates, drive
from research.mr01.pilot import SEEDS, root, read_patch
from research.mr02.pilot import MODES, code as prior_code, bindings as prior_bindings
from research.mr02.oracle import first_step
from research.mr02.intervention import components, contrasts, nutrient_budget, rms
from .design import ARMS, fork
from .physical import c_budget

HERE = Path(__file__).resolve().parent
OLD = HERE.parents[1] / "results/memory-restoration-02/paired-01"
FRESH = (73125103, 73125104, 73125105, 73125106)


def code():
    return dict(**prior_code(), mr03={p.name: sha(p.read_bytes()) for p in HERE.glob("*.py")})


def bindings():
    return dict(**prior_bindings(), mr02={p.name: sha(p.read_bytes()) for p in OLD.glob("73*.json*")})


def start(seed, budget):
    eng = cc.build(cc.MEM_INTACT)
    if seed in SEEDS:
        s = root(seed)
    else:
        s = cc.seed_world(seed)
        for t in range(800):
            if t % 20 == 0:
                budget()
            s = eng.step(s)
            validate(eng, s)
    checkpoint = dumps(eng, s, seed)
    same_state(s, loads(checkpoint)[1])
    coords = coordinates(s)
    pair = []
    for h in LABELS:
        item = drive(s, h, coords)
        item.Mf.fill(0.)
        _, clone, _ = loads(dumps(eng, item, seed))
        same_state(item, clone)
        pair.append(clone)
    return checkpoint, coords, pair


def state_id(s, log):
    """Same full NPZ digest as MR02. Retain the checkpoint and regenerate on audit."""
    buf = io.BytesIO()
    errors = {"ledger_"+k: v for k, v in (log or {}).items() if k.startswith("err_")}
    np.savez(buf, step=s.step, **{k: getattr(s, k) for k in FIELDS}, **errors)
    return sha(buf.getvalue())


def metrics(pair, frames, coords):
    a, b = pair
    out = contrasts(frames, pair, coords)
    for k in ("rho", "c", "N", "U", "V"):
        x, y = getattr(a, k), getattr(b, k)
        if k in ("U", "V"):
            x, y = x / np.maximum(a.rho, 1e-12), y / np.maximum(b.rho, 1e-12)
        out[k+"_grid"] = rms(x-y)
        out[k+"_patch"] = rms((x-y)[coords])
    return out


def series(seed, mode, initial, coords, steps, peaks, budget):
    eng = cc.build(MODES[mode])
    prior = json.loads(gzip.decompress((OLD/f"{seed}-{mode}.json.gz").read_bytes())) if seed in SEEDS else None
    data = {}
    for arm in (*ARMS, "sham"):
        current = fork(initial, arm)
        native = tuple(s.copy() for s in current)
        oracle = [first_step(eng, s) for s in current]
        rows = []
        for t in range(steps+1):
            budget()
            before = current
            logs = (None, None)
            if t:
                current, logs = zip(*(observe(eng, s) for s in before))
                native = tuple(eng.step(s) for s in native)
                for key, fn in (("N", nutrient_budget), ("c", c_budget)):
                    err = fn(before, current, eng.spec)
                    peaks[key] = max(peaks[key], float(np.max(abs(err))))
                if arm == "null":
                    same_state(*current)
            frames = []
            for i, (s, log) in enumerate(zip(current, logs)):
                validate(eng, s)
                same_state(s, native[i])
                if t == 1:
                    m, g, avg = oracle[i]
                    err = check("scalar memory", s.mem(), m)
                    check("scalar uptake", s.uptake, g)
                    live = s.rho > 1e-4
                    check("scalar mean", float(s.uptake[live].mean()) if live.any() else 0., avg)
                    peaks["oracle"] = max(peaks["oracle"], float(abs(err).max()))
                if mode == "off" and np.any(s.Mf):
                    raise ValueError("unexpected memory with writing off")
                if t:
                    for k in ("err_concentration", "err_extensive", "err_cohorts"):
                        peaks[k] = max(peaks[k], float(abs(log[k]).max()))
                frame = dict(read_patch(s, coords, log), npz=state_id(s, log))
                if prior and arm in ("base", "N"):
                    old = prior[t]["untouched" if arm == "base" else "pooled"][LABELS[i]]
                    if frame != old:
                        raise ValueError("MR02 trajectory mismatch")
                frames.append(frame)
            measures = metrics(current, frames, coords)
            if t:
                dw = np.subtract(*[x["terms"]["write"] for x in frames])
                measures["writer"] = components(before, current, coords, eng, dw)
            rows.append(dict(metrics=measures, **dict(zip(LABELS, frames))))
        if arm == "sham":
            if rows != data["base"]:
                raise ValueError("sham differs")
        else:
            data[arm] = rows
    return data


def benchmark():
    return dict(seeds=[DEV], steps=3, code=code(), environment=environment(),
                max_seconds=90, max_bytes=20_000_000)


def run(plan, output):
    if plan["code"] != code() or plan["environment"] != environment():
        raise ValueError("source/runtime mismatch")
    if plan["seeds"] != [DEV] and (plan["seeds"] != list(SEEDS + FRESH)
            or plan["steps"] != 16 or plan["bindings"] != bindings()):
        raise ValueError("frozen lot mismatch")
    output.mkdir(parents=True, exist_ok=False)
    started = time.monotonic()
    inventory = {str(seed): "pending" for seed in plan["seeds"]}
    save(output/"inventory.json", inventory)

    def budget():
        if (time.monotonic()-started > plan["max_seconds"] or
                sum(p.stat().st_size for p in output.iterdir()) + 2_000_000 > plan["max_bytes"]):
            raise RuntimeError("time or storage cap")

    for seed in plan["seeds"]:
        tag = str(seed)
        inventory[tag] = "started"
        save(output/"inventory.json", inventory)
        try:
            budget()
            checkpoint, coords, pair = start(seed, budget)
            (output/(tag+".npz.gz")).write_bytes(gzip.compress(checkpoint, mtime=0))
            peaks = dict.fromkeys(("N", "c", "oracle", "err_concentration", "err_extensive", "err_cohorts"), 0.)
            summary = dict(seed=seed, coords=np.column_stack(coords).tolist(), checkpoint=sha(checkpoint),
                           peaks=peaks, files={}, losses=[])
            for mode in MODES:
                data = series(seed, mode, pair, coords, plan["steps"], peaks, budget)
                for arm, seq in data.items():
                    for t, row in enumerate(seq):
                        if min(row["metrics"]["support"]) < 9:
                            summary["losses"].append([mode, arm, t])
                name = f"{seed}-{mode}.json.gz"
                raw = gzip.compress(encode(data), mtime=0)
                (output/name).write_bytes(raw)
                summary["files"][name] = sha(raw)
                save(output/(tag+".json"), summary)
                budget()
            inventory[tag] = "complete"
            print(tag, inventory[tag], flush=True)
        except Exception as exc:
            inventory[tag] = "STOP " + repr(exc)
            raise
        finally:
            save(output/"inventory.json", inventory)
    timing = dict(seconds=time.monotonic()-started, plan_sha256=sha(encode(plan)),
                  data_bytes=sum(p.stat().st_size for p in output.iterdir()))
    save(output/"timing.json", timing)
    print(timing)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["bench", "pilot"])
    parser.add_argument("output", type=Path)
    opt = parser.parse_args()
    run(benchmark() if opt.mode == "bench" else json.loads((HERE/"manifest.json").read_bytes()), opt.output)
