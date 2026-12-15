"""Rebuild both histories, then independently read every stored state and replay its ledger."""
import argparse
import gzip
import io
import json
from pathlib import Path
import zipfile

import numpy as np

from research.mr00.checkpoint import FIELDS, MEM_OFF, validate
from research.mr00.comparison import same_state, same_arrays
from research.mr00.ledger import observe
from research.mr00.source import cc
from research.mr00.pilot import sha, encode, environment
from .design import LABELS
from .pilot import RAW, HERE, code, prepared, read_patch, join, roots, SEEDS, bench


def require(ok, label):
    if not ok:
        raise ValueError(label)


def audit(results, raw, plan, compare=None):
    def read(name):
        return json.loads((results / name).read_bytes())

    require(code() == plan["code"] and environment() == plan["environment"], "code/runtime")
    if plan["seeds"] == list(SEEDS):
        require(roots() == plan["roots"], "MR00 checkpoint hash")
    require(read("inventory.json") == {str(s): "complete" for s in plan["seeds"]}, "inventory")
    require(read("timing.json")["plan_sha256"] == sha(encode(plan)), "manifest")
    names = []
    transitions = 0
    with zipfile.ZipFile(raw) as z:
        for seed in plan["seeds"]:
            summary = read(f"{seed}.json")
            if compare:
                require(summary == json.loads((compare/f"{seed}.json").read_bytes()), "published values")
            coords, arms = prepared(seed)
            require(summary["coords"] == np.column_stack(coords).tolist(), "region")
            for mode in ("off", "on"):
                engine = cc.build(cc.MEM_INTACT if mode == "on" else MEM_OFF)
                payload = gzip.decompress((results/f"{seed}-{mode}.json.gz").read_bytes())
                stats = summary["modes"][mode]
                require(sha(payload) == stats["records_sha256"], "series digest")
                frames = json.loads(payload)
                require(set(frames) == set(LABELS), "labels")
                losses = []
                for h in LABELS:
                    require(len(frames[h]) == plan["horizon"]+1, "horizon")
                    previous = arms[h].copy()
                    for t, frame in enumerate(frames[h]):
                        require(set(frame) == {"intact", "global", "local", "cross"}, "arms")
                        for arm, observed in frame.items():
                            key = f"{seed}/{mode}/{h}/{arm}/{t:03}.npz"
                            names.append(key)
                            data = z.read(key)
                            require(sha(data) == observed["npz"], key)
                            with np.load(io.BytesIO(data), allow_pickle=False) as row:
                                require(len(row.files) == len(set(row.files)), key)
                                state = cc.IOMState(**{f: row[f] for f in FIELDS}, step=int(row["step"]))
                                validate(engine, state)
                                expected, log = previous[arm], None
                                if t:
                                    expected, log = observe(engine, previous[arm])
                                    transitions += 1
                                same_state(state, expected)
                                errors = {k: row[k] for k in row if k.startswith("ledger_")}
                                same_arrays(errors, {"ledger_"+k:v for k,v in (log or {}).items()
                                                     if k.startswith("err_")})
                            record = read_patch(state, coords, log)
                            require(dict(record, npz=sha(data)) == observed, key)
                            if record["occupied"] < 9:
                                losses.append([h, t, arm])
                            previous[arm] = state
                require(sorted(stats["support_losses"]) == sorted(losses), "losses")
                pairs = join(frames)
                require(pairs[-1] == stats["final"], "endpoint")
                require([x["intact"] for x in pairs[0]] == stats["pre"], "pre-erase")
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
