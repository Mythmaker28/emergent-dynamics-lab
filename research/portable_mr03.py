"""Verify the frozen MR00–03 inputs and replay MR02/03 across packaging differences.

Use "prepare" from a checkout, then "replay" inside the independent copy.
No Git settings, historical files, interpreter versions or manifests are edited.
"""
import argparse
import gzip
import hashlib
import json
import math
from pathlib import Path
import platform
import sys
import tempfile
import time
import zipfile
import zlib

ROOT = Path(__file__).resolve().parents[1]
INDEX = "research/portable_mr03.json"
INDEX_SHA = "22bd241cda9de637b86ce51c889cd0304f3089ce8f59b25d2fc94aa4c17e79b6"
FIELDS = ("N", "attractant", "mean_uptake")


def require(ok, label):
    if not ok:
        raise ValueError(label)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(raw, wanted, name):
    """Only uniform CRLF to LF and only if the resulting hash matches exactly."""
    if digest(raw) == wanted:
        return raw
    if name.endswith((".py", ".json", ".csv", ".tex")):
        lf = raw.replace(b"\r\n", b"\n")
        if lf.replace(b"\n", b"\r\n") == raw and digest(lf) == wanted:
            return lf
    raise ValueError("unrecognized bytes: " + name)


def inputs():
    raw = canonical((ROOT/INDEX).read_bytes(), INDEX_SHA, INDEX)
    index = json.loads(raw)
    content = {INDEX: raw}
    changed = []
    for name, wanted in index["sha256"].items():
        raw = (ROOT/name).read_bytes()
        content[name] = canonical(raw, wanted, name)
        if raw != content[name]:
            changed.append(name)
        if name.endswith(".gz"):
            require(digest(gzip.decompress(raw)) == index["payload_sha256"][name], name)
    return content, changed


def prepare(dst):
    content, changed = inputs()
    # These are tools, outside the four pinned engine/experiment file sets.
    for p in (ROOT/"research").glob("*mr0*.py"):
        content.setdefault(p.relative_to(ROOT).as_posix(), p.read_bytes())
    # Later experiments have separate freezes. Copy their narrowly scoped inputs.
    freezes = {
        "04": "1d70c56f33bc2bb816c00dd92ac6e191c353b611e36b451f3a5e5e5d9d400e05",
        "05": "2feebed173ee1aaf4572fd915f22d639b0a6ae9dfc61b0bda6398077e725bd51",
        "06": "4a8e8031483b1e48eabcc05845c42391db009ea0cbbc61d2a4776685d1460b7e",
    }
    for suffix, digest in freezes.items():
        folder = "research/mr"+suffix
        base = ROOT/folder
        if not (base/"manifest.json").is_file():
            continue
        plan = canonical((base/"manifest.json").read_bytes(), digest, "manifest.json")
        content[folder+"/manifest.json"] = plan
        for name, wanted in json.loads(plan)["code"]["mr"+suffix].items():
            content[folder+"/"+name] = canonical((base/name).read_bytes(), wanted, name)
        for p in (ROOT/("results/memory-restoration-"+suffix)/"paired-01").glob("*"):
            if p.suffix in (".gz", ".csv", ".json", ".png"):
                content[p.relative_to(ROOT).as_posix()] = p.read_bytes()
    dst.mkdir(parents=True, exist_ok=False)
    for name, raw in content.items():
        p = dst / name
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("xb") as f:
            f.write(raw)
    print(json.dumps(dict(prepared=str(dst.resolve()), normalized=changed), indent=2))


def diagnostics():
    return dict(checked=0, changed=0, max_abs=0.0, payloads_identical=0,
                recompressed=0, transitions=0)


def compare_series(experiment, mode, reference, candidate, stats):
    """Compare every field exactly except the three named direct writer diagnostics."""
    def rows(data):
        if experiment == "mr02":
            for block in data:
                yield from block.values()
        else:
            for seq in data.values():
                yield from seq

    if mode == "on":
        for a, b in zip(rows(reference), rows(candidate), strict=True):
            x = a["metrics"].get("writer")
            y = b["metrics"].get("writer")
            if x is None:
                continue
            require(isinstance(y, dict) and set(x) == set(y) == set(FIELDS), "writer keys")
            for key in FIELDS:
                u, v = x[key], y[key]
                require(type(u) is float and type(v) is float and math.isfinite(u)
                        and math.isfinite(v), "writer type")
                err = abs(v-u)
                require(err <= 1e-12 + 1e-10*abs(u), "writer " + key)
                stats["checked"] += 1
                stats["changed"] += int(err != 0.)
                stats["max_abs"] = max(stats["max_abs"], err)
            # Replace this diagnostic only in a private comparison view.
            b["metrics"] = dict(b["metrics"], writer=x)
    # Exact canonical JSON also distinguishes integer/float and signed zero.
    require(serialize(reference) == serialize(candidate), "non-writer difference")


def serialize(data):
    return json.dumps(data, sort_keys=True, allow_nan=False, separators=(",", ":")).encode()


def compare_payload(experiment, mode, reference, candidate, stats):
    a, b = gzip.decompress(reference), gzip.decompress(candidate)
    if a == b:
        stats["payloads_identical"] += 1
        stats["recompressed"] += int(reference != candidate)
    compare_series(experiment, mode, json.loads(a), json.loads(b), stats)


def runtime_guard(current, frozen, allow_patch):
    diff = {k for k in current.keys() | frozen.keys() if current.get(k) != frozen.get(k)}
    if diff == {"python"} and allow_patch:
        if current["python"].split(".")[:2] == frozen["python"].split(".")[:2]:
            return
    require(not diff, "runtime mismatch " + str(sorted(diff)))


def replay(experiment, allow_patch=False):
    _, changed = inputs()
    require(not changed, "run prepare first")
    import numpy as np
    from research.mr00.pilot import encode, environment
    from research.mr02 import pilot as two
    from research.mr03 import pilot as three
    from research.mr03.audit import verify

    module = two if experiment == "mr02" else three
    plan = json.loads((module.HERE/"manifest.json").read_bytes())
    current = environment()
    runtime_guard(current, plan["environment"], allow_patch)
    require(module.code() == plan["code"] and module.bindings() == plan["bindings"], "bindings")
    folder = ROOT / ("results/memory-restoration-" + experiment[-2:]) / "paired-01"
    inventory = {str(s): "complete" for s in plan["seeds"]}
    require(json.loads((folder/"inventory.json").read_bytes()) == inventory, "inventory")
    require(json.loads((folder/"timing.json").read_bytes())["plan_sha256"] == digest(encode(plan)), "plan")
    stats = diagnostics()
    begin = time.monotonic()

    def budget():
        if time.monotonic() - begin > plan["max_seconds"]:
            raise RuntimeError("replay timeout")

    for seed in plan["seeds"]:
        summary = json.loads((folder/f"{seed}.json").read_bytes())
        peaks = {k: 0. for k in summary["peaks"]}
        if module is two:
            coords, pair = two.forks(seed)
            require(two.intervention_record(pair, two.equalize(*pair, active=True)) == summary["N"], "N")
        else:
            checkpoint, coords, pair = three.start(seed, budget)
            saved = (folder/f"{seed}.npz.gz").read_bytes()
            require(checkpoint == gzip.decompress(saved) and digest(checkpoint) == summary["checkpoint"],
                    "checkpoint")
            require(not summary["losses"], "unsupported loss")
        require(summary["seed"] == seed and summary["coords"] == np.column_stack(coords).tolist(), "region")
        for mode, mem in two.MODES.items():
            name = f"{seed}-{mode}.json.gz"
            archived = (folder/name).read_bytes()
            if module is two:
                with tempfile.TemporaryFile() as tmp, zipfile.ZipFile(tmp, "w") as archive:
                    seq = two.run_pair(pair, coords, two.cc.build(mem), plan["steps"], archive,
                                       f"{seed}/{mode}", budget, two.mr01(seed, mode), peaks)
                    require(tmp.tell() < plan["max_bytes"], "storage cap")
                raw = gzip.decompress(archived)
                expected = dict(sha256=digest(raw), **two.endpoints(json.loads(raw)))
                require(expected == summary["modes"][mode], "MR02 endpoints")
                arms = 2
            else:
                require(digest(archived) == summary["files"][name], "archived gzip")
                seq = three.series(seed, mode, pair, coords, plan["steps"], peaks, budget)
                require(not verify(seq, mode, plan["steps"]), "support lost")
                arms = len(three.ARMS)
            compare_payload(experiment, mode, archived, gzip.compress(encode(seq), mtime=0), stats)
            stats["transitions"] += arms * 2 * plan["steps"]
            budget()
        require(summary["peaks"] == peaks, "residual maxima")
        print(experiment, seed, "verified", flush=True, file=sys.stderr)
    features = np._core._multiarray_umath.__cpu_features__
    return dict(experiment=experiment, seconds=time.monotonic()-begin, cpu=platform.processor(),
                machine=platform.machine(), numpy=np.__version__, python=current["python"],
                frozen_python=plan["environment"]["python"], zlib=zlib.ZLIB_RUNTIME_VERSION,
                cpu_features=sorted(k for k, v in features.items() if v), **stats)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cmd = cli.add_subparsers(dest="action", required=True)
    cmd.add_parser("prepare").add_argument("destination", type=Path)
    run = cmd.add_parser("replay")
    run.add_argument("experiment", choices=("mr02", "mr03"))
    run.add_argument("--allow-python-patch", action="store_true")
    args = cli.parse_args()
    if args.action == "prepare":
        prepare(args.destination)
    else:
        print(json.dumps(replay(args.experiment, args.allow_python_patch), indent=2))
