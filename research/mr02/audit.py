"""Reconstruct the archived arms from the MR00 starts and check MR01 identity."""
import argparse
import gzip
import io
import json
from pathlib import Path
import zipfile

import numpy as np

from research.mr00.checkpoint import FIELDS, validate
from research.mr00.comparison import same_state, same_arrays
from research.mr00.ledger import observe, check
from research.mr00.pilot import DEV, encode, environment, sha
from research.mr00.source import cc
from research.mr01.design import LABELS
from research.mr01.pilot import read_patch
from .intervention import components, nutrient_budget, intervention_record, contrasts
from .pilot import RAW, HERE, MODES, code, bindings, mr01, forks, bench, endpoints


def require(ok, label):
    if not ok:
        raise ValueError(label)


def audit(results, raw, plan, compare=None):
    def read(name):
        return json.loads((results / name).read_bytes())

    require(code() == plan["code"] and environment() == plan["environment"], "code/runtime")
    if plan["seeds"] != [DEV]:
        require(bindings() == plan["bindings"], "prior bindings")
    require(read("inventory.json") == {str(s): "complete" for s in plan["seeds"]}, "inventory")
    require(read("timing.json")["plan_sha256"] == sha(encode(plan)), "manifest")
    names = []
    transitions = 0
    with zipfile.ZipFile(raw) as z:
        for seed in plan["seeds"]:
            summary = read(f"{seed}.json")
            if compare:
                require(summary == json.loads((compare/f"{seed}.json").read_bytes()), "published values")
            coords, erased = forks(seed)
            require(summary["coords"] == np.column_stack(coords).tolist(), "region")
            midpoint = np.mean(np.stack([s.N for s in erased]), axis=0)
            pooled = tuple(s.copy() for s in erased)
            for s in pooled:
                s.N[:] = midpoint
            require(intervention_record(erased, pooled) == summary["N"], "intervention totals")
            for mode, mem in MODES.items():
                engine = cc.build(mem)
                old = mr01(seed, mode)
                payload = gzip.decompress((results/f"{seed}-{mode}.json.gz").read_bytes())
                stats = summary["modes"][mode]
                require(sha(payload) == stats["sha256"], "series digest")
                series = json.loads(payload)
                require(len(series) == plan["steps"]+1, "horizon")
                require(dict(sha256=sha(payload), **endpoints(series)) == stats, "endpoints")
                for arm, initial in (("untouched", erased), ("pooled", pooled)):
                    previous = initial
                    for t, block in enumerate(series):
                        require(set(block) == {"untouched", "pooled"}, "arms")
                        entry = block[arm]
                        states, frames = [], []
                        for i, h in enumerate(LABELS):
                            key = f"{seed}/{mode}/{arm}/{h}/{t:03}.npz"
                            names.append(key)
                            payload = z.read(key)
                            require(sha(payload) == entry[h]["npz"], key)
                            expected, log = previous[i], None
                            if t:
                                expected, log = observe(engine, previous[i])
                                transitions += 1
                            with np.load(io.BytesIO(payload), allow_pickle=False) as row:
                                errors = {"ledger_"+k:v for k,v in (log or {}).items() if k.startswith("err_")}
                                require(sorted(row.files) == sorted([*FIELDS, "step", *errors]), "fields")
                                state = cc.IOMState(**{f: row[f] for f in FIELDS}, step=int(row["step"]))
                                validate(engine, state)
                                same_state(state, expected)
                                same_arrays(errors, {k: row[k] for k in errors})
                            record = read_patch(state, coords, log)
                            require(dict(record, npz=sha(payload)) == entry[h], key)
                            if old and arm == "untouched":
                                require(old[h][t]["global"] == entry[h], "MR01")
                            m = state.mem()[:, coords[0], coords[1]].reshape(2, 3, 3)
                            check("independent score", m[:,:,2].mean(1)-m[:,:,0].mean(1),
                                  np.array(record["score"]))
                            states.append(state)
                            frames.append(record)
                        metrics = contrasts(frames, states, coords)
                        if t:
                            nutrient_budget(previous, states, engine.spec)
                            direct = np.subtract(*[x["terms"]["write"] for x in frames])
                            metrics["writer"] = components(previous, states, coords, engine, direct)
                        require(metrics == entry["metrics"], "paired measures")
                        previous = states
        require(sorted(names) == sorted(z.namelist()), "archive inventory")
    print(dict(npz=len(names), verified_transitions=transitions))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--compare", type=Path)
    parser.add_argument("--bench", action="store_true")
    args = parser.parse_args()
    plan = bench() if args.bench else json.loads((HERE/"manifest.json").read_bytes())
    audit(args.results, args.archive or args.results / RAW, plan, args.compare)
