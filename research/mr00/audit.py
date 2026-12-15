"""Read back all raw states, compare native replay, check archived accounts and hashes."""
import argparse
import gzip
import io
import json
from pathlib import Path
import zipfile

import numpy as np

from .checkpoint import FIELDS, loads, MEM_OFF, validate
from .comparison import same_state, region, intervene
from .ledger import verify
from .pilot import HERE, RAW, code, environment, sha, encode
from .source import cc


def require(ok, label):
    if not ok:
        raise ValueError(label)


def audit(results, raw, plan, comparison=None):
    require(plan["code"] == code() and plan["environment"] == environment(), "source or runtime")
    read = lambda path: json.loads((results / path).read_bytes())
    require(read("inventory.json") == {str(s): "complete" for s in plan["seeds"]}, "inventory")
    require(read("timing.json")["plan_sha256"] == sha(encode(plan)), "plan")
    checked, names = 0, []
    with zipfile.ZipFile(raw) as z:
        for seed in plan["seeds"]:
            tag = str(seed)
            summary = read(tag + ".json")
            if comparison:
                require(summary == json.loads((comparison / (tag + ".json")).read_bytes()), tag)
            blob = gzip.decompress((results / (tag + ".npz.gz")).read_bytes())
            require(sha(blob) == summary["checkpoint_sha256"], "checkpoint digest")
            e, state, source_seed = loads(blob)
            require(source_seed == summary["seed"] == seed and state.step == plan["warmup"], tag)
            cells = region(state)
            require(summary["cells"] == np.argwhere(cells).tolist(), "region")
            for mode in ("off", "on"):
                engine = cc.build(MEM_OFF) if mode == "off" else e
                arm = summary["conditions"][mode]
                data = gzip.decompress((results / f"{tag}-{mode}.json.gz").read_bytes())
                require(sha(data) == arm["frames_sha256"], "frames digest")
                frames = json.loads(data)
                for branch in ("ref", "damaged"):
                    previous = state if branch == "ref" else intervene(state, cells, 1)
                    for t in range(plan["horizon"] + 1):
                        key = f"{tag}/{mode}/{branch}/{t:03}.npz"
                        names.append(key)
                        payload = z.read(key)
                        require(sha(payload) == arm["cellwise_sha256"][key], key)
                        with np.load(io.BytesIO(payload), allow_pickle=False) as row:
                            require(len(row.files) == len(set(row.files)), "duplicate field")
                            current = cc.IOMState(**{k: row[k] for k in FIELDS}, step=int(row["step"]))
                            validate(engine, current)
                            if t == 0:
                                same_state(previous, current)
                            else:
                                rec = {k.removeprefix("ledger_"): row[k]
                                       for k in row if k.startswith("ledger_")}
                                verify(engine, previous, current, rec)
                                checked += 1
                            for k in range(2):
                                pattern = frames[k][t][branch + "_pattern"]
                                require(np.array_equal(pattern, current.mem()[k, cells]), key)
                            previous = current
        require(sorted(names) == sorted(z.namelist()), "missing or extra record")
    return dict(verified_transitions=checked, npz_files=len(names), original_worlds=len(plan["seeds"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--compare", type=Path, help="published summary directory")
    args = parser.parse_args()
    print(audit(args.results, args.archive or args.results / RAW,
                json.loads((HERE / "manifest.json").read_bytes()), args.compare))
