"""MR02. Two previously viewed MR01 pairs, one instantaneous N intervention."""
import argparse
import gzip
import json
from pathlib import Path
import time
import zipfile

import numpy as np

from research.mr00.checkpoint import MEM_OFF, validate, dumps, loads
from research.mr00.comparison import same_state, same_arrays
from research.mr00.ledger import observe, check
from research.mr00.pilot import DEV, encode, environment, pack, sha, save
from research.mr00.source import cc
from research.mr01.design import LABELS, coordinates, drive
from research.mr01.pilot import code as prior_code, root, roots, SEEDS, read_patch
from research.write_sources_mr01 import secant
from .intervention import (equalize, intervention_record, components, nutrient_budget, contrasts)
from .oracle import first_step

HERE = Path(__file__).resolve().parent
OLD = HERE.parents[1] / "results/memory-restoration-01/paired-01"
RAW = "MR02-states.zip"
HORIZON = 16
ARMS = ("untouched", "sham", "pooled")
MODES = {"on": cc.MEM_INTACT, "off": MEM_OFF}


def code():
    parent = prior_code()
    parent["secant"] = sha(Path(secant.__code__.co_filename).read_bytes())
    parent["mr02"] = {p.name: sha(p.read_bytes()) for p in HERE.glob("*.py")}
    return parent


def bindings():
    return dict(mr00=roots(), mr01={p.name: sha(p.read_bytes()) for p in OLD.glob("73*.json*")})


def mr01(seed, mode):
    if seed == DEV:
        return None
    data = gzip.decompress((OLD / f"{seed}-{mode}.json.gz").read_bytes())
    summary = json.loads((OLD / f"{seed}.json").read_bytes())
    if sha(data) != summary["modes"][mode]["records_sha256"]:
        raise ValueError("unverified MR01 records")
    return json.loads(data)


def forks(seed):
    base = root(seed)
    coords = coordinates(base)
    erased = []
    for h in LABELS:
        s = drive(base, h, coords)
        if s.step != 844:
            raise ValueError("unexpected intervention time")
        s.Mf.fill(0.)
        _, clone, _ = loads(dumps(cc.build(cc.MEM_INTACT), s, seed))
        same_state(s, clone)
        erased.append(clone)
    return coords, tuple(erased)


def run_pair(pair, coords, engine, steps, archive, tag, budget, old, peaks):
    arms = dict(untouched=pair, sham=equalize(*pair, active=False),
                pooled=equalize(*pair, active=True))
    for a, b in zip(pair, arms["sham"]):
        same_state(a, b)
    plain = {k: tuple(s.copy() for s in arms[k]) for k in ("untouched", "pooled")}
    oracle = {k: [first_step(engine, s) for s in states] for k, states in plain.items()}
    series = []
    for t in range(steps + 1):
        block = {}
        for arm in ARMS:
            budget()
            before = arms[arm]
            if t:
                nxt, logs = zip(*(observe(engine, s) for s in before))
                arms[arm] = nxt
                if arm == "untouched":
                    sham_ref = logs
                if arm == "sham":
                    for i in range(2):
                        same_state(arms["untouched"][i], nxt[i])
                        same_arrays(sham_ref[i], logs[i])
                    continue
                plain[arm] = tuple(engine.step(s) for s in plain[arm])
                dn_error = nutrient_budget(before, nxt, engine.spec)
                peaks["delta_N"] = max(peaks["delta_N"], float(abs(dn_error).max()))
                for i, (state, log) in enumerate(zip(nxt, logs)):
                    validate(engine, state)
                    same_state(plain[arm][i], state)
                    if t == 1:
                        m, g, avg = oracle[arm][i]
                        err = check("scalar memory", state.mem(), m)
                        check("scalar uptake", state.uptake, g)
                        alive = state.rho > 1e-4
                        check("scalar uptake mean", state.uptake[alive].mean() if alive.any() else 0., avg)
                        peaks["scalar_m"] = max(peaks["scalar_m"], float(abs(err).max()))
                    if not engine.mem.eta_w and (np.any(state.Mf) or any(np.any(log[p]) for p in
                            ("m_start","m_transport","m_input","rate","preclip","m_final"))):
                        raise ValueError("global blank not invariant")
                    for name in ("err_concentration", "err_extensive", "err_cohorts"):
                        peaks[name] = max(peaks[name], float(abs(log[name]).max()))
            else:
                if arm == "sham":
                    continue
                nxt, logs = before, (None, None)
            frames = []
            for h, s, log in zip(LABELS, nxt, logs):
                row = read_patch(s, coords, log)
                errors = {k: v for k,v in (log or {}).items() if k.startswith("err_")}
                row["npz"] = pack(archive, f"{tag}/{arm}/{h}/{t:03}.npz", s, errors)
                if old and arm == "untouched" and row != old[h][t]["global"]:
                    raise ValueError(f"{tag}/{h}/{t}: MR01 baseline mismatch")
                frames.append(row)
            metrics = contrasts(frames, nxt, coords)
            if t:
                direct = np.subtract(*[x["terms"]["write"] for x in frames])
                metrics["writer"] = components(before, nxt, coords, engine, direct)
            block[arm] = dict(metrics=metrics, **dict(zip(LABELS, frames)))
        series.append(block)
    return series


def endpoints(series):
    losses = [[t, arm] for t, frame in enumerate(series) for arm, row in frame.items()
              if min(row["metrics"]["support"]) < 9]
    out = dict(support_losses=losses)
    for t in (1, len(series)-1):
        a, b = [series[t][arm]["metrics"] for arm in ("untouched", "pooled")]
        out[str(t)] = dict(control=a, pooled=b, change=np.subtract(b["delta"], a["delta"]).tolist(),
                           residual_ratio=[v/u if not losses and abs(u) > 1e-12 else None
                                           for u,v in zip(a["delta"], b["delta"])])
    return out


def bench():
    return dict(seeds=[DEV], code=code(), environment=environment(), steps=3,
                max_bytes=100_000_000, max_seconds=90)


def run(plan, output):
    if code() != plan["code"] or environment() != plan["environment"]:
        raise ValueError("source/runtime mismatch")
    if plan["seeds"] != [DEV] and (plan["seeds"] != list(SEEDS) or plan["bindings"] != bindings()
                                  or plan["steps"] != HORIZON):
        raise ValueError("non-frozen lot")
    output.mkdir(parents=True, exist_ok=False)
    status = {str(seed): "pending" for seed in plan["seeds"]}
    save(output / "inventory.json", status)
    start = time.monotonic()

    def budget():
        if (time.monotonic() - start > plan["max_seconds"] or
                sum(p.stat().st_size for p in output.iterdir()) + 6_000_000 > plan["max_bytes"]):
            raise RuntimeError("time or storage cap")

    with zipfile.ZipFile(output / RAW, "x") as archive:
        for seed in plan["seeds"]:
            status[str(seed)] = "started"
            save(output / "inventory.json", status)
            try:
                budget()
                coords, pair = forks(seed)
                summary = dict(seed=seed, coords=np.column_stack(coords).tolist(), modes={},
                               N=intervention_record(pair, equalize(*pair, active=True)),
                               peaks=dict.fromkeys(("scalar_m","delta_N","err_concentration",
                                                    "err_extensive","err_cohorts"), 0.))
                for mode, mem in MODES.items():
                    data = run_pair(pair, coords, cc.build(mem), plan["steps"], archive,
                                    f"{seed}/{mode}", budget, mr01(seed,mode), summary["peaks"])
                    payload = encode(data)
                    (output/f"{seed}-{mode}.json.gz").write_bytes(gzip.compress(payload, mtime=0))
                    summary["modes"][mode] = dict(sha256=sha(payload), **endpoints(data))
                    save(output/f"{seed}.json", summary)
                    budget()
                status[str(seed)] = "complete"
            except Exception as exc:
                status[str(seed)] = "STOP " + repr(exc)
                raise
            finally:
                save(output / "inventory.json", status)
    timing = dict(seconds=time.monotonic()-start, raw_bytes=(output/RAW).stat().st_size,
                  plan_sha256=sha(encode(plan)))
    save(output / "timing.json", timing)
    print(timing)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["bench", "pilot"])
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    run(bench() if args.mode == "bench" else json.loads((HERE/"manifest.json").read_bytes()), args.output)
