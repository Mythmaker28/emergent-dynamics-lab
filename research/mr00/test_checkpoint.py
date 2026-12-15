"""Development-only checks. No historical or pilot seed is used here."""
import io
import json
from dataclasses import replace

import numpy as np
import pytest

from .checkpoint import dumps, loads, validate
from .source import cc


SEED = 73125001


def _same_bits(a, b):
    assert a.step == b.step and vars(a).keys() == vars(b).keys()
    for k in vars(a).keys() - {"step"}:
        x, y = getattr(a, k), getattr(b, k)
        assert x.shape == y.shape and x.dtype == y.dtype
        assert x.tobytes() == y.tobytes(), k
        assert not np.shares_memory(x, y)


@pytest.mark.parametrize("writing", [True, False])
def test_native_continuation_across_feed_rotation(writing):
    ref = cc.build(cc.MEM_INTACT)
    state = cc.seed_world(SEED)
    for _ in range(ref.tracer.tau_feed - 2):
        state = ref.step(state)
    if not writing:
        ref = cc.build(replace(ref.mem, eta_w=0.0))
    blob = dumps(ref, state, SEED)
    engine, clone, seed = loads(blob)
    assert seed == SEED and vars(engine) == vars(ref)
    assert dumps(engine, clone, seed) == blob
    _same_bits(state, clone)
    # A clock reset would assign uptake to the wrong passive cohort.
    for _ in range(8):
        state = ref.step(state)
        clone = engine.step(clone)
        _same_bits(state, clone)
    assert clone.C[ref.tracer.n_spatial + 1].sum() > 0
    clone.Mf.fill(0)
    assert state.Mf.any()


@pytest.mark.parametrize("fault", ["absent", "clock", "value", "boundary"])
def test_loss_or_mutation_even_with_recomputed_zip_crc(fault):
    engine = cc.build(cc.MEM_INTACT)
    blob = dumps(engine, cc.seed_world(SEED), SEED)
    with np.load(io.BytesIO(blob), allow_pickle=False) as data:
        payload = dict(data)
    if fault == "absent":
        del payload["uptake"]  # not needed to step, still part of the state
    elif fault == "value":
        payload["N"][0, 0] = np.nextafter(1.0, 0.0)
    else:
        meta = json.loads(payload["header"].item())
        if fault == "clock":
            meta["step"] += 1
        else:
            meta["boundary"] = "reflecting"
        payload["header"] = json.dumps(meta, sort_keys=True)
    invalid = io.BytesIO()
    np.savez(invalid, **payload)
    with pytest.raises(ValueError):
        loads(invalid.getvalue())


def test_only_complete_c1c_states():
    engine = cc.build(cc.MEM_INTACT)
    state = cc.seed_world(SEED)
    for bad in (replace(state, C=np.roll(state.C, 1, axis=-1)),
                replace(state, Mf=np.ones_like(state.Mf)),
                replace(state, N=state.N.astype(np.float32)),
                replace(state, V=np.full_like(state.V, np.nan))):
        with pytest.raises(ValueError):
            dumps(engine, bad, SEED)
    with pytest.raises(ValueError):
        validate(cc.build(cc.MEM_ABLATE), state)
    engine.pending_forcing = "test"
    with pytest.raises(ValueError):
        dumps(engine, state, SEED)
