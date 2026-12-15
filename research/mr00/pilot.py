"""Small fixed MR00 inventory. Use a fresh output directory for each replay."""
import argparse
from dataclasses import asdict
import gzip
from hashlib import sha256
import io
import json
from pathlib import Path
import platform
import time
import zipfile

import numpy as np

from .checkpoint import dumps, FIELDS, validate
from .comparison import account, boundary, measure, region, triplet
from .ledger import CONCENTRATION
from .source import cc, MANIFEST_SHA256, SOURCE

HERE = Path(__file__).resolve().parent
DEV = 73125001
RAW = "MR00-cellwise.zip"


def sha(data):
    return sha256(data).hexdigest()


def code():
    return {p.name: sha(p.read_bytes()) for p in sorted(HERE.glob("*.py"))}


def environment():
    return dict(python=platform.python_version(), implementation=platform.python_implementation(),
                machine=platform.machine(), numpy=np.__version__, capsule=MANIFEST_SHA256,
                source=SOURCE, memory=asdict(cc.MEM_INTACT), physics=asdict(cc.C.SPEC),
                tracer=asdict(cc.C.TRACER))


def encode(data):
    return (json.dumps(data, sort_keys=True, allow_nan=False, indent=2) + "\n").encode()


def save(path, data):
    path.write_bytes(encode(data))


def pack(archive, name, state, log):
    """All arrays, including signed per-operation residuals. Sham aliases ref only after equality."""
    stream = io.BytesIO()
    np.savez(stream, step=state.step, **{k: getattr(state, k) for k in FIELDS}, **{"ledger_" + k: v for k, v in (log or {}).items()})
    payload = stream.getvalue()
    archive.writestr(zipfile.ZipInfo(name), payload, compress_type=zipfile.ZIP_DEFLATED,
                     compresslevel=1)
    return sha(payload)


def paired(blob, state, cells, writing, horizon, archive, tag, budget):
    totals = {b: {term: np.zeros_like(state.Mf) for term in CONCENTRATION}
              for b in ("ref", "damaged")}
    errors, frames = {}, [[], []]
    hashes = {}
    counts = dict(memory_clip=0, uptake_clip=0, floor=0, masked=0)
    for t, a, b, ra, rb in triplet(blob, state, cells, writing, horizon):
        for k in range(2):
            frames[k].append(measure(state, a, b, cells, k, writing))
        for branch, snapshot, log in (("ref", a, ra), ("damaged", b, rb)):
            budget()
            key = f"{tag}/{branch}/{t:03}.npz"
            hashes[key] = pack(archive, key, snapshot, log)
            if t == 0:
                continue
            for term in CONCENTRATION:
                totals[branch][term] += log[term]
            for k in range(2):
                flow = boundary(log, cells, k, cc.C.SPEC.dt)
                row = frames[k][-1]
                row[branch + "_boundary_in_out"] = flow
                row[branch + "_terms_mean"] = {
                    p: float(log[p][k, cells].mean()) for p in CONCENTRATION}
                row[branch + "_amounts_sum"] = {
                    p: float(log[p][k, cells].sum()) for p in ("transport", "copy", "removal", "floor")}
            counts["memory_clip"] += int(np.count_nonzero(log["clip"]))
            counts["uptake_clip"] += int(np.count_nonzero(log["uptake_clip"]))
            counts["floor"] += int(np.count_nonzero(log["rho_input"] < 1e-12))
            counts["masked"] += int(np.count_nonzero(~log["alive"]))
            for label, x in log.items():
                if label.startswith("err_"):
                    errors[label] = max(errors.get(label, 0.), float(np.abs(x).max()))
    return dict(cellwise_sha256=hashes, peak_abs=errors, counts_ref_plus_damaged=counts,
                channels=[account(state, cells, k, totals, frames[k]) for k in range(2)]), frames


def run(plan, output):
    if code() != plan["code"] or environment() != plan["environment"]:
        raise ValueError("unmatched source, C1c parameters or environment")
    seeds = plan["seeds"]
    if len(set(seeds)) != len(seeds) or not 1 <= len(seeds) <= 8:
        raise ValueError("invalid inventory")
    started = time.monotonic()
    output.mkdir(parents=True, exist_ok=False)
    inventory = {str(seed): "pending" for seed in seeds}
    raw = output / RAW
    timings = {}

    def budget():
        size = sum(p.stat().st_size for p in output.iterdir())
        # Reserve more than the maximum next NPZ plus inventory and summary.
        if size + 12_000_000 > plan["max_bytes"] or time.monotonic() - started > plan["seconds"]:
            raise RuntimeError("MR00 time or storage stop")

    save(output / "inventory.json", inventory)
    with zipfile.ZipFile(raw, "x") as archive:
        for seed in seeds:
            tag = str(seed)
            inventory[tag] = "started"
            save(output / "inventory.json", inventory)
            try:
                budget()
                start = time.monotonic()
                s = cc.seed_world(seed)
                engine = cc.build(cc.MEM_INTACT)
                for i in range(plan["warmup"]):
                    if i % 16 == 0:
                        budget()
                    s = engine.step(s)
                    validate(engine, s)
                blob = dumps(engine, s, seed)
                (output / (tag + ".npz.gz")).write_bytes(gzip.compress(blob, mtime=0))
                cells = region(s)
                summary = dict(seed=seed, step=s.step, checkpoint_sha256=sha(blob),
                               cells=np.argwhere(cells).tolist(),
                               damage_delta_Mf=(-s.Mf[:, cells]).tolist(),
                               damage_delta_m=(-s.mem()[:, cells]).tolist(),
                               other_changes=[], conditions={})
                timings[tag + "_warmup_s"] = time.monotonic() - start
                for writing in (False, True):
                    start = time.monotonic()
                    name = "on" if writing else "off"
                    result, frames = paired(blob, s, cells, writing, plan["horizon"], archive,
                                            tag + "/" + name, budget)
                    data = encode(frames)
                    (output / f"{tag}-{name}.json.gz").write_bytes(gzip.compress(data, mtime=0))
                    result["frames_sha256"] = sha(data)
                    summary["conditions"][name] = result
                    save(output / (tag + ".json"), summary)
                    timings[tag + "_" + name + "_s"] = time.monotonic() - start
                    budget()
                inventory[tag] = "complete"
            except Exception as exc:
                inventory[tag] = "STOP " + repr(exc)
                raise
            finally:
                save(output / "inventory.json", inventory)
    timings["elapsed_s"] = time.monotonic() - started
    timings["raw_bytes"] = raw.stat().st_size
    timings["plan_sha256"] = sha(encode(plan))
    save(output / "timing.json", timings)
    print(encode(timings).decode())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("bench", "pilot"))
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.mode == "bench":
        plan = dict(code=code(), environment=environment(), seeds=[DEV], warmup=800, horizon=4,
                    seconds=90, max_bytes=150_000_000)
    else:
        plan = json.loads((HERE / "manifest.json").read_bytes())
    run(plan, args.output)


if __name__ == "__main__":
    main()
