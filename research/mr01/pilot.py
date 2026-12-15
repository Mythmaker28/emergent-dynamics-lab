"""One fixed paired probe, initialized only from the two published MR00 blobs."""
import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path
import time
import zipfile

import numpy as np

from research.mr00.checkpoint import dumps, loads, validate, MEM_OFF
from research.mr00.comparison import region, same_state, same_arrays
from research.mr00.ledger import observe, check, CONCENTRATION
from research.mr00.pilot import DEV, encode, environment, pack, sha, save, code as prior_code
from research.mr00.source import cc
from .design import LABELS, ARMS, HORIZON, coordinates, drive, branches, signal, contrasts

HERE = Path(__file__).resolve().parent
OLD = HERE.parents[1] / "results/memory-restoration-00/pilot-01"
SEEDS = (73125101, 73125102)
RAW = "MR01-states.zip"


def code():
    return dict(mr00=prior_code(), mr01={p.name: sha(p.read_bytes()) for p in HERE.glob("*.py")})


def roots():
    return {str(seed): sha(gzip.decompress((OLD / f"{seed}.npz.gz").read_bytes())) for seed in SEEDS}


def root(seed):
    if seed == DEV:
        e, s = cc.build(cc.MEM_INTACT), cc.seed_world(DEV)
        for _ in range(800):
            s = e.step(s)
        return s
    if seed not in SEEDS:
        raise ValueError("outside existing MR00 inventory")
    payload = gzip.decompress((OLD / f"{seed}.npz.gz").read_bytes())
    summary = json.loads((OLD / f"{seed}.json").read_bytes())
    engine, s, original = loads(payload)
    if (original != seed or s.step != 800 or engine.mem != cc.MEM_INTACT
            or sha(payload) != summary["checkpoint_sha256"]
            or np.argwhere(region(s)).tolist() != summary["cells"]):
        raise ValueError("bad MR00 starting point")
    return s


def digest(record):
    h = sha256()
    for key in sorted(record):
        x = record[key]
        h.update(encode([key, str(x.dtype), x.shape]))
        h.update(x.tobytes())
    return h.hexdigest()


def read_patch(state, coords, log):
    """No label, condition, donor, time, seed or fit enters the signed readout."""
    y, x = coords
    patch = state.mem()[:, y, x]
    result = dict(m=patch.tolist(), score=signal(patch).tolist(),
                  rho=state.rho[y, x].tolist(), occupied=int((state.rho[y, x] > 1e-4).sum()))
    if log is not None:
        terms = {p: signal(log[p][:, y, x]) for p in CONCENTRATION}
        check("signed contrast ledger", signal(log["m_start"][:, y, x]) + sum(terms.values()),
              signal(patch))
        result["terms"] = {p: v.tolist() for p, v in terms.items()}
        result["ledger_sha256"] = digest(log)
    return result


def prepared(seed):
    base = root(seed)
    coords, cells = coordinates(base), region(base)
    histories = {h: drive(base, h, coords) for h in LABELS}
    restored = {}
    for h, s in histories.items():
        _, restored[h], _ = loads(dumps(cc.build(cc.MEM_INTACT), s, seed))
        same_state(s, restored[h])
    arms = {h: branches(restored[h], restored[other], cells)
            for h, other in zip(LABELS, LABELS[::-1])}
    return coords, arms


def trajectory(initial, coords, engine, horizon, prefix, archive, budget, peaks):
    states = initial.copy()
    plain = {k: v.copy() for k, v in initial.items() if k != "sham"}
    rows = []
    for t in range(horizon + 1):
        row, ref = {}, None
        for arm in ARMS:
            budget()
            log = None
            if t:
                state, log = observe(engine, states[arm])
                validate(engine, state)
                states[arm] = state
                if arm in plain:
                    plain[arm] = engine.step(plain[arm])
                    same_state(plain[arm], state)
                if arm == "intact":
                    ref = log
                if arm == "sham":
                    same_arrays(ref, log)
                if arm == "global" and not engine.mem.eta_w:
                    for key in ("m_transport", "m_input", "rate", "preclip", "m_final"):
                        if np.any(log[key]):
                            raise ValueError("nonzero global-erase control")
                for key in ("err_extensive", "err_concentration", "err_cohorts"):
                    peaks[key] = max(peaks.get(key, 0.), float(np.abs(log[key]).max()))
            if arm == "sham":
                same_state(states["intact"], states["sham"])
                continue
            row[arm] = read_patch(states[arm], coords, log)
            # Archive every raw state and every cellwise error. Full ledger is
            # recoverable from consecutive states and checked against digest.
            errors = {k: v for k, v in (log or {}).items() if k.startswith("err_")}
            row[arm]["npz"] = pack(archive, f"{prefix}/{arm}/{t:03}.npz", states[arm], errors)
        rows.append(row)
    return rows


def join(data):
    """Only now associate the two frozen readout series with LR and RL."""
    ans = []
    for t in range(len(data["LR"])):
        scores = {h: {arm: x["score"] for arm, x in data[h][t].items()} for h in LABELS}
        ans.append([contrasts(scores, k) for k in (0, 1)])
    return ans


def world(seed, horizon, archive, budget, output):
    coords, arms = prepared(seed)
    summary = dict(seed=seed, coords=np.column_stack(coords).tolist(), delta_Mf={}, peaks={}, modes={})
    for h in LABELS:
        ref = arms[h]["intact"]
        summary["delta_Mf"][h] = {}
        for arm, state in arms[h].items():
            change = state.Mf - ref.Mf
            summary["delta_Mf"][h][arm] = dict(total=change.sum((1, 2)).tolist(),
                                               l1=abs(change).sum((1, 2)).tolist())
    for name, mem in (("off", MEM_OFF), ("on", cc.MEM_INTACT)):
        e = cc.build(mem)
        data = {h: trajectory(arms[h], coords, e, horizon, f"{seed}/{name}/{h}",
                              archive, budget, summary["peaks"]) for h in LABELS}
        # Persist individual observations before doing any paired arithmetic.
        path = output / f"{seed}-{name}.json.gz"
        payload = encode(data)
        path.write_bytes(gzip.compress(payload, mtime=0))
        paired = join(data)
        losses = [[h, t, arm] for h in LABELS for t, row in enumerate(data[h])
                  for arm, x in row.items() if x["occupied"] < 9]
        for k in (0, 1):
            for term in ("local", "global", "donor", "background"):
                if paired[0][k][term] != 0.:
                    raise ValueError("initial postdamage contrast")
        summary["modes"][name] = dict(records_sha256=sha(payload), support_losses=losses,
                                      pre=[x["intact"] for x in paired[0]], final=paired[-1])
        save(output / f"{seed}.json", summary)


def run(plan, output):
    if code() != plan["code"] or environment() != plan["environment"]:
        raise ValueError("source/runtime mismatch")
    if plan["seeds"] != [DEV] and (plan["seeds"] != list(SEEDS) or plan["roots"] != roots()
                                  or plan["horizon"] != HORIZON):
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
                world(seed, plan["horizon"], archive, budget, output)
                budget()
                status[str(seed)] = "complete"
            except Exception as exc:
                status[str(seed)] = "STOP " + repr(exc)
                raise
            finally:
                save(output / "inventory.json", status)
    evidence = dict(seconds=time.monotonic()-start, raw_bytes=(output/RAW).stat().st_size,
                    plan_sha256=sha(encode(plan)))
    save(output / "timing.json", evidence)
    print(evidence)


def bench():
    return dict(seeds=[DEV], code=code(), environment=environment(), horizon=2,
                max_seconds=90, max_bytes=100_000_000)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["bench", "pilot"])
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    run(bench() if args.mode == "bench" else json.loads((HERE/"manifest.json").read_bytes()), args.output)
