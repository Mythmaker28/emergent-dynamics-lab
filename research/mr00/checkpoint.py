"""Step-boundary snapshots of the unforced, deterministic PR35 C1c continuation.

seed_world consumes a local default_rng(seed) in exp_sc_00.seed_state,
then discards it. There is no live generator or pending forcing schedule
in MultiChannelMemoryEngine.step. The seed records provenance only.
"""
import hashlib
import io
import json
from dataclasses import asdict, replace
from zipfile import BadZipFile

import numpy as np

from .source import SOURCE, cc


FIELDS = ("rho", "U", "V", "c", "N", "C", "uptake", "Mf")
MEM_OFF = replace(cc.MEM_INTACT, eta_w=0.0)


def validate(engine, state):
    """Reject unsupported continuations instead of silently dropping state."""
    if (type(engine) is not cc.MultiChannelMemoryEngine
            or set(vars(engine)) != {"spec", "tracer", "mem"}
            or engine.spec != cc.C.SPEC or engine.tracer != cc.C.TRACER
            or engine.mem not in (cc.MEM_INTACT, MEM_OFF)):
        raise ValueError("expected C1c with native or disabled writing")
    if (type(state) is not cc.IOMState or set(vars(state)) != {*FIELDS, "step"}
            or type(state.step) is not int or state.step < 0):
        raise ValueError("incomplete or extended state, or invalid step")
    n = engine.spec.size
    stacked = {"C": (engine.tracer.n_cohorts,), "Mf": (engine.mem.n_comp,)}
    for key in FIELDS:
        x = getattr(state, key)
        if (type(x) is not np.ndarray or x.dtype != np.float64
                or x.shape != stacked.get(key, ()) + (n, n)
                or not x.flags.c_contiguous or not np.isfinite(x).all()):
            raise ValueError(f"{key}: expected a finite native float64 field")
        if key != "Mf" and np.any(x < 0):
            raise ValueError(f"{key}: negative value")
    if np.any(np.abs(state.Mf) > state.rho):
        raise ValueError("memory outside [-rho, rho]")
    if np.any(np.abs(state.C.sum(axis=0) - state.rho) > 1e-12 + 1e-10 * state.rho):
        raise ValueError("cohorts do not partition density")


def _header(engine, state, seed):
    if type(seed) is not int or seed < 0:
        raise ValueError("expected a nonnegative integer seed")
    meta = {
        "format": "MR00-C1c-v1",
        "source_commit": SOURCE,
        "numpy": np.__version__, "boundary": "periodic", "step": state.step,
        "initializer": "causal_confirm.seed_world/default_rng", "seed": seed,
        "continuation_rng_state": None,
        "spec": asdict(engine.spec), "mem": asdict(engine.mem),
        "tracer": asdict(engine.tracer),
    }
    digest = hashlib.sha256(json.dumps(meta, sort_keys=True).encode())
    for key in FIELDS:
        digest.update(getattr(state, key))
    meta["sha256"] = digest.hexdigest()
    return json.dumps(meta, sort_keys=True)


def dumps(engine, state, seed: int) -> bytes:
    validate(engine, state)
    stream = io.BytesIO()
    np.savez(stream, header=_header(engine, state, seed),
             **{k: getattr(state, k) for k in FIELDS})
    return stream.getvalue()


def loads(blob: bytes):
    """Return an independent engine, writable state and original seed."""
    try:
        with np.load(io.BytesIO(blob), allow_pickle=False) as data:
            if sorted(data.files) != sorted((*FIELDS, "header")):
                raise ValueError("missing, extra or duplicate checkpoint field")
            header = data["header"].item()
            meta = json.loads(header)
            engine = cc.build(cc.MCParams(**meta["mem"]))
            state = cc.IOMState(**{k: data[k] for k in FIELDS}, step=meta["step"])
            seed = meta["seed"]
    except (BadZipFile, KeyError, TypeError, EOFError) as exc:
        raise ValueError("invalid MR00 checkpoint") from exc
    validate(engine, state)
    if header != _header(engine, state, seed):
        raise ValueError("checkpoint integrity, parameters or environment mismatch")
    return engine, state, seed
