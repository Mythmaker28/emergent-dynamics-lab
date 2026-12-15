"""Cross-environment replay of a frozen MEMORY-RESTORATION pilot (Claude, X1).

Purpose: test whether the published MR results depend on the exact interpreter patch
version pinned in the manifests (CPython 3.12.16). The frozen pilots refuse any other
environment. This driver keeps every other guard and substitutes ONLY the reported
`python` version string, after checking that every other environment field (machine,
implementation, numpy version, capsule digest, source commit, C1c parameters) is equal.

It then runs the unmodified `run(plan, output)` of the chosen pilot into a NEW folder
and compares every published, non-derived output file byte for byte. The per-world
JSON summaries contain the SHA-256 of every archived cellwise state, so equality of
those files implies equality of every state and every ledger field at every step.
Finally it runs the unmodified audit (engine replay of every archived transition).

Nothing here feeds back into physics. Nothing is written outside `output`.

Usage, from the repository root:
    python -m research.xcheck.replay_xenv mr00 /tmp/xc-mr00
"""
import argparse
import gzip
import hashlib
import runpy
import zlib
import importlib
import json
import platform
import sys
import time
from pathlib import Path

import research.mr00.pilot as base  # must be imported first: every MR pilot imports environment() from here

PUBLISHED = {
    "mr00": "results/memory-restoration-00/pilot-01",
    "mr01": "results/memory-restoration-01/paired-01",
    "mr02": "results/memory-restoration-02/paired-01",
    "mr03": "results/memory-restoration-03/paired-01",
}
# Files written by report scripts or wall-clock dependent; not produced by run().
DERIVED = {"README.md", "timing.json"}
DERIVED_SUFFIX = (".png", ".csv")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("experiment", choices=sorted(PUBLISHED))
    ap.add_argument("output", type=Path)
    args = ap.parse_args()

    root = Path(__file__).resolve().parents[2]
    pilot = importlib.import_module(f"research.{args.experiment}.pilot")
    plan = json.loads((root / "research" / args.experiment / "manifest.json").read_bytes())
    frozen = plan["environment"]
    real = base.environment()
    differing = sorted(k for k in set(real) | set(frozen) if real.get(k) != frozen.get(k))
    report = dict(experiment=args.experiment, real_python=platform.python_version(),
                  frozen_python=frozen.get("python"), differing_fields=differing,
                  executable=sys.executable)
    if differing not in ([], ["python"]):
        raise SystemExit(f"refused: environment differs beyond the python version: {differing}")
    if pilot.code() != plan["code"]:
        raise SystemExit("refused: pilot source differs from the frozen manifest")

    substitute = lambda: dict(frozen)
    base.environment = substitute
    for name in ("pilot", "audit"):
        mod = importlib.import_module(f"research.{args.experiment}.{name}")
        if hasattr(mod, "environment"):
            mod.environment = substitute

    t0 = time.monotonic()
    pilot.run(plan, args.output)
    report["run_seconds"] = round(time.monotonic() - t0, 1)

    published = root / PUBLISHED[args.experiment]
    compared, recompressed, mismatched, missing = [], [], [], []
    for f in sorted(published.iterdir()):
        if f.name in DERIVED or f.name.endswith(DERIVED_SUFFIX):
            continue
        g = args.output / f.name
        if not g.exists():
            missing.append(f.name)
        elif sha(f) != sha(g):
            # gzip bytes depend on the zlib build (zlib vs zlib-ng); compare the content too.
            if f.name.endswith(".gz") and gzip.decompress(f.read_bytes()) == gzip.decompress(g.read_bytes()):
                recompressed.append(f.name)
            else:
                mismatched.append(f.name)
        else:
            compared.append(f.name)
    report.update(zlib=zlib.ZLIB_RUNTIME_VERSION, identical_files=compared,
                  identical_content_different_gzip_bytes=recompressed,
                  mismatched_files=mismatched, missing_files=missing)

    # Unmodified audit: engine replay of every archived transition, then comparison with the
    # published summaries. It re-imports its module, which picks up the substituted environment().
    argv = sys.argv
    sys.argv = ["audit", str(args.output), "--compare", str(published)]
    try:
        runpy.run_module(f"research.{args.experiment}.audit", run_name="__main__")
        report["audit"] = "passed"
    except BaseException as exc:  # record, never hide
        report["audit"] = f"FAILED {exc!r}"
    finally:
        sys.argv = argv
    print(json.dumps(report, indent=2))
    (args.output.parent / f"{args.output.name}.xcheck.json").write_text(json.dumps(report, indent=2) + "\n")
    return 0 if not mismatched and not missing and report["audit"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
