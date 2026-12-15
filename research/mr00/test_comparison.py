from dataclasses import replace
import sys

import numpy as np
import pytest

from .checkpoint import dumps
from .comparison import account, boundary, intervene, measure, region, same_state, triplet
from .ledger import CONCENTRATION, observe, verify
from .source import cc


def development():
    e = cc.build(cc.MEM_INTACT)
    s = cc.seed_world(73125001)
    for _ in range(8):
        s = e.step(s)
    return e, s


@pytest.mark.parametrize("writing", [False, True])
def test_sham_passivity_and_damage(writing):
    engine, state = development()
    cells = region(state)
    original = state.copy()
    assert cells.sum() == 9
    damaged = intervene(state, cells, 1)
    assert np.any(state.Mf[:, cells]) and not np.any(damaged.Mf[:, cells])
    np.testing.assert_array_equal(state.Mf[:, ~cells], damaged.Mf[:, ~cells])
    same_state(state, replace(damaged, Mf=state.Mf))
    rng = np.random.get_state()
    for i, a, b, ra, rb in triplet(dumps(engine, state, 73125001), state, cells, writing, 5):
        if i:
            for r in (ra, rb):
                assert bool(np.any(r["write"])) == writing
                for k in (0, 1):
                    boundary(r, cells, k, engine.spec.dt)
    assert i == 5
    same_state(state, original)
    for x, y in zip(rng, np.random.get_state()):
        np.testing.assert_array_equal(x, y)
    assert sys.gettrace() is None


@pytest.mark.parametrize("fault", ["omit_zero", "duplicate", "double", "opposite", "nan", "forge"])
def test_corruptions_fail_even_if_regional_sum_unchanged(fault):
    e, s = development()
    after, r = observe(e, s)
    verify(e, s, after, r)
    if fault == "omit_zero":
        del r["clip"]
    elif fault == "duplicate":
        class Duplicate(dict):
            def __iter__(self):
                yield from super().__iter__()
                yield "copy"
        r = Duplicate(r)
    elif fault == "double":
        r["copy"] *= 2
    elif fault == "opposite":
        r["write"][0, 0, :2] += [.001, -.001]
        r["forget"][0, 0, :2] -= [.001, -.001]
    elif fault == "nan":
        r["transport"][1, 1, 1] = np.nan
    else:
        r["err_mask"][1, 0, 0] = 1.
    with pytest.raises(ValueError):
        verify(e, s, after, r)


def test_periodic_region_and_fixed_weights():
    _, s = development()
    s.rho[0, 0] = 1.
    cells = region(s)
    assert cells[-1, -1] and cells.sum() == 9
    a = s.copy()
    a.Mf[:, cells] = np.arange(9) * a.rho[cells] / 10
    b = a.copy()
    b.Mf[:, cells] = np.arange(8, -1, -1) * b.rho[cells] / 10
    f = measure(a, a, b, cells, 0, True)
    assert abs(f["bias"]) < 1e-12 and f["centered_mse"] > .2
    assert abs(f["region_mse"] * 9 - f["domain_mse"] * 4096) < 1e-12


def test_false_convergence_and_inventory():
    _, s = development()
    cells = region(s)
    zero = intervene(s, cells, 1)
    lost = zero.copy()
    lost.rho[cells] = 0
    f = measure(s, lost, lost, cells, 1, False)
    assert f["region_mse"] == 0
    assert {"absent_reference", "support_loss"} <= set(f["unavailable"])
    # Any intervening loss remains disqualifying even if the last frame recovers.
    end = measure(s, s, s, cells, 1, False)
    assert account(s, cells, 1, {}, [end, f, end])["status"] == "uninterpretable"
    for write in (False, True):
        # Paired counterexamples: moving reference alone or common rewriting.
        ref = replace(s, Mf=.5 * s.Mf)
        dest = ref if write else zero
        frames = [measure(s, s, zero, cells, 1, write), measure(s, ref, dest, cells, 1, write)]
        rec = {b: {k: np.zeros_like(s.Mf) for k in CONCENTRATION} for b in ("ref", "damaged")}
        rec["ref"]["forget"] = -.5 * s.mem()
        if write:
            rec["damaged"]["write"] = .5 * s.mem()
            rec["ref"]["write"] = .5 * s.mem()
            rec["ref"]["forget"] = -s.mem()
        result = account(s, cells, 1, rec, frames)
        assert frames[-1]["region_mse"] < frames[0]["region_mse"]
        assert result["status"] == ("writing_enabled" if write else "empty_damage_site")
        assert abs(result["amplitude"]["damaged"]["parts"]["write"] - .5 * write) < 1e-12


def test_uptake_clipping_limits_copied_quantity():
    state = cc.seed_world(73125001)
    state.rho.fill(.5)
    state.C[:] = 0.
    state.C[0] = state.rho
    state.U.fill(0.)
    state.V.fill(0.)
    state.Mf[0].fill(.25)
    state.Mf[1].fill(-.25)
    engine = cc.MultiChannelMemoryEngine(replace(cc.C.SPEC, g0=80.), cc.MEM_INTACT, cc.C.TRACER)
    after, r = observe(engine, state)
    np.testing.assert_array_equal(after.uptake, 1.)
    np.testing.assert_array_equal(r["uptake_clip"], -1.)
    np.testing.assert_array_equal(r["copy_clip"][0], -.5)
    np.testing.assert_array_equal(r["copy"][0], .5)
