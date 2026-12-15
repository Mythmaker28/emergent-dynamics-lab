"""MR04. An interaction in a signed readout, not a decomposition of hidden paths."""
import argparse
import csv
import gzip
import json
from pathlib import Path
import tempfile
import time

import numpy as np

from research.mr00.checkpoint import dumps, loads, validate
from research.mr00.comparison import intervene, same_arrays, same_state
from research.mr00.ledger import observe
from research.mr00.pilot import DEV, encode, environment, sha, save
from research.mr00.source import cc
from research.mr01.design import LABELS, coordinates, drive
from research.mr01.pilot import read_patch, root
from research.mr03.pilot import FRESH, MODES, code as prior_code, state_id

HERE = Path(__file__).resolve().parent
OLD = HERE.parents[1] / "results/memory-restoration-03/paired-01"
REFERENCE = HERE.parents[1] / "results/memory-restoration-04/paired-01"
ARMS = ("intact", "global")
ORDER = (("on", "intact"), ("off", "intact"), ("on", "global"), ("off", "global"))


def bindings():
    return {f.name: sha(gzip.decompress(f.read_bytes()))
            for seed in FRESH for f in OLD.glob(str(seed)+"*.gz")}


def code():
    return dict(**prior_code(), mr04={p.name: sha(p.read_bytes()) for p in HERE.glob("*.py")})


def readout(vectors, supported):
    """Rows are intact on/off and globally erased on/off, columns are LR minus RL."""
    if vectors.shape != (4, 9) or not np.isfinite(vectors).all():
        raise ValueError("invalid paired patterns")
    a, b, c, d = (vectors[:, 2::3] - vectors[:, ::3]).mean(axis=1).tolist()
    interaction = a - b - c + d
    denom = min(abs(b), abs(c))
    q = abs(interaction) / denom if supported and denom > 1e-12 else None
    local = vectors[0] - vectors[1] - vectors[2] + vectors[3]
    scale = min(np.linalg.norm(vectors[i]) for i in (1, 2)) / 3
    rms = float(np.linalg.norm(local) / 3)
    return dict(intact_on=a, intact_off=b, global_on=c, global_off=d, interaction=interaction,
                q=q, within_limit=None if q is None else abs(interaction) <= .01*denom,
                rms=rms, q_rms=float(rms/scale) if supported and scale > 1e-12 else None,
                peak_site=float(np.max(np.abs(local))), support=supported)


def rows(seed, data, steps):
    supported = True
    pre = {}
    for t in range(steps+1):
        pairs = [[data[mode][h][t][arm] for h in LABELS] for mode, arm in ORDER]
        supported &= all(frame["occupied"] == 9 for pair in pairs for frame in pair)
        if any(np.any(frame["m"]) for frame in pairs[-1]):
            raise ValueError("global off not zero")
        diff = np.array([np.subtract(a["m"], b["m"]) for a, b in pairs])
        for k in (0, 1):
            values = readout(diff[:, k], supported)
            if t == 0:
                pre[k] = values["intact_on"]
            ratio = values["global_on"]/pre[k] if supported and abs(pre[k]) > 1e-12 else None
            yield dict(seed=seed, lag=t, channel=k, pre=pre[k], rewrite_over_pre=ratio, **values)


def series(s, mode, coords, steps, peaks, budget):
    eng = cc.build(MODES[mode])
    cells = np.ones_like(s.rho, dtype=bool)
    states = {"intact": s.copy(), "global": intervene(s, cells, 1), "sham": intervene(s, cells, 0)}
    states["global"].Mf.fill(0.)  # canonical +0, as in MR03
    plain = {arm: x.copy() for arm, x in states.items()}
    out = []
    for t in range(steps+1):
        budget()
        logs = dict.fromkeys(states)
        for arm in states:
            if t:
                states[arm], logs[arm] = observe(eng, states[arm])
                plain[arm] = eng.step(plain[arm])
                for key in peaks:
                    peaks[key] = max(peaks[key], float(abs(logs[arm][key]).max()))
            validate(eng, states[arm])
            same_state(states[arm], plain[arm])
        same_state(states["intact"], states["sham"])
        if t:
            same_arrays(logs["intact"], logs["sham"])
        if mode == "off" and np.any(states["global"].Mf):
            raise ValueError("writing-off zero control")
        out.append({a: dict(read_patch(states[a], coords, logs[a]), npz=state_id(states[a], logs[a]))
                    for a in ARMS})
    return out


def world(seed, steps, budget):
    if seed == DEV:
        base = root(seed)
    else:
        eng, base, original = loads(gzip.decompress((OLD/f"{seed}.npz.gz").read_bytes()))
        if original != seed or base.step != 800 or eng.mem != cc.MEM_INTACT:
            raise ValueError("checkpoint provenance")
    coords = coordinates(base)
    peaks = dict.fromkeys(("err_concentration", "err_cohorts", "err_extensive"), 0.)
    data = {mode: {} for mode in MODES}
    for h in LABELS:
        s = drive(base, h, coords)
        _, original, _ = loads(dumps(cc.build(cc.MEM_INTACT), s, seed))
        same_state(s, original)
        if original.step != 844:
            raise ValueError("clock")
        for mode in MODES:
            seq = series(original, mode, coords, steps, peaks, budget)
            if seed != DEV:
                old = json.loads(gzip.decompress((OLD/f"{seed}-{mode}.json.gz").read_bytes()))
                if [f["global"] for f in seq] != [f[h] for f in old["base"]]:
                    raise ValueError("MR03 path mismatch")
            data[mode][h] = seq
    return data, dict(peaks=peaks, coords=np.column_stack(coords).tolist())


def protocol(bench):
    return dict(code=code(), environment=environment(), seeds=[DEV] if bench else list(FRESH),
                steps=3 if bench else 16, bindings={} if bench else bindings(),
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
                        endpoints=[r["within_limit"] for r in result[-2:]])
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
    print("MR04 matched all 512 non-sham transitions and 256 sham controls")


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
