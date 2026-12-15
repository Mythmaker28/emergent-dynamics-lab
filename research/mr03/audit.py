"""Read-only replay of every stored state and ledger hash, with an independent reader."""
import argparse
import gzip
import json
from pathlib import Path
import numpy as np

from research.mr00.checkpoint import loads
from research.mr00.comparison import same_state
from research.mr00.ledger import check, CONCENTRATION
from research.mr00.pilot import DEV, encode, environment, sha
from research.mr01.design import LABELS
from .pilot import ARMS, HERE, MODES, code, bindings, benchmark, start, series


def require(ok, label):
    if not ok:
        raise ValueError(label)


def read(row):
    scores = []
    for h in LABELS:
        m = np.asarray(row[h]["m"]).reshape(2, 3, 3)
        scores.append((m[:, :, 2].sum(axis=1)-m[:, :, 0].sum(axis=1))/3)
        check("scores", scores[-1], np.asarray(row[h]["score"]))
    return scores[0] - scores[1]


def verify(data, mode, steps):
    require(set(data) == set(ARMS), "arm inventory")
    losses = []
    for arm, seq in data.items():
        total = np.zeros(2)
        require(len(seq) == steps + 1, "horizon")
        for t, row in enumerate(seq):
            delta = read(row)
            check("paired reading", delta, np.asarray(row["metrics"]["delta"]))
            if t:
                for h, sign in zip(LABELS, (1., -1.)):
                    terms = row[h]["terms"]
                    require(set(terms) == set(CONCENTRATION), "ledger inventory")
                    total += sign * sum(np.asarray(v) for v in terms.values())
            check("cumulative ledger", total, delta)
            if mode == "off" or arm == "null" or t == 0:
                require(not delta.any(), "nonzero blank or null")
            if min(row[h]["occupied"] for h in LABELS) < 9:
                losses.append([mode, arm, t])
    return losses


def audit(path, plan, compare=None):
    def load(name):
        return json.loads((path/name).read_bytes())
    require(plan["code"] == code() and plan["environment"] == environment(), "code/runtime")
    if plan["seeds"] != [DEV]:
        require(bindings() == plan["bindings"], "prior bindings")
    require(load("timing.json")["plan_sha256"] == sha(encode(plan)), "manifest")
    require(load("inventory.json") == {str(s): "complete" for s in plan["seeds"]}, "inventory")
    count = 0
    for seed in plan["seeds"]:
        summary = load(f"{seed}.json")
        if compare:
            require(summary == json.loads((compare/f"{seed}.json").read_bytes()), "published summary")
        ckpt = gzip.decompress((path/f"{seed}.npz.gz").read_bytes())
        _, item, key = loads(ckpt)
        rebuilt, coords, pair = start(seed, lambda: None)
        same_state(item, loads(rebuilt)[1])
        require(key == seed == summary["seed"] and sha(ckpt) == summary["checkpoint"]
                and ckpt == rebuilt, "checkpoint")
        require(summary["coords"] == np.column_stack(coords).tolist(), "region")
        peaks = dict.fromkeys(("N", "c", "oracle", "err_concentration", "err_extensive", "err_cohorts"), 0.)
        losses = []
        for mode in MODES:
            name = f"{seed}-{mode}.json.gz"
            raw = (path/name).read_bytes()
            require(summary["files"][name] == sha(raw), "series digest")
            data = json.loads(gzip.decompress(raw))
            losses.extend(verify(data, mode, plan["steps"]))
            require(data == series(seed, mode, pair, coords, plan["steps"], peaks, lambda: None),
                    "replayed records")
            count += len(data) * len(LABELS) * plan["steps"]
        require(losses == summary["losses"] and peaks == summary["peaks"], "summary")
        print(seed, "verified", flush=True)
    print(dict(transitions_excluding_sham=count))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("path", type=Path)
    p.add_argument("--bench", action="store_true")
    p.add_argument("--compare", type=Path)
    a = p.parse_args()
    audit(a.path, benchmark() if a.bench else json.loads((HERE/"manifest.json").read_bytes()), a.compare)
