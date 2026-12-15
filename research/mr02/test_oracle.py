"""DEV and analytic checks only, no paired MR02 observations."""
from dataclasses import replace
import math

import numpy as np
import pytest

from research.mr00.checkpoint import MEM_OFF
from research.mr00.source import cc
from research.mr02.oracle import first_step


def close(actual, reference):
    np.testing.assert_allclose(actual, reference, rtol=1e-10, atol=1e-12, equal_nan=False)


def compare(engine, state):
    m, g, avg = first_step(engine, state)
    native = engine.step(state)
    live = native.rho > 1e-4
    close(g, native.uptake)
    close(avg, native.uptake[live].mean() if live.any() else 0.)
    close(m, native.mem())
    return m, g, avg


@pytest.mark.parametrize("mem", [cc.MEM_INTACT, MEM_OFF])
def test_first_step_on_heterogeneous_erased_dev_state(mem):
    s = cc.seed_world(73125001)
    e = cc.build(cc.MEM_INTACT)
    for _ in range(10):
        s = e.step(s)
    s.Mf.fill(0.)
    # Force gradients at both seams and a subthreshold region surrounded by
    # zero mass. A low attractant gradient lets diffusion win on some faces.
    s.N[0, ::2] += .11
    s.c[::2, -1] += .001
    for f in (s.rho, s.U, s.V, s.C):
        f[..., 8:12, 9:13] = 0.
    m, g, avg = compare(cc.build(mem), s)
    assert g.max() > avg > 0.
    assert not m[:, 9, 10].any()
    assert bool(m.any()) == bool(mem.eta_w)


def test_same_local_N_and_c_cancel_local_uptake_despite_opposite_toggles():
    s = cc.seed_world(73125001)
    s.rho.fill(.25)
    s.C.fill(0.)
    s.C[0] = s.rho
    s.U.fill(.25)
    s.V.fill(0.)
    s.U[:, 32:] = 0.
    s.V[:, 32:] = .25
    m, g, avg = compare(cc.build(cc.MEM_INTACT), s)
    assert g[0, 0] > g[0, -1]
    close(avg, .1 * .06154 * .25 * .75)
    close(m, .0015 * math.tanh(1. - avg))


@pytest.mark.parametrize("rho", [0., 1e-4])
def test_empty_living_set_and_strict_threshold(rho):
    s = cc.seed_world(73125001)
    s.rho.fill(rho)
    s.U.fill(0.)
    s.V.fill(0.)
    s.C.fill(0.)
    s.C[0] = s.rho
    sp = replace(cc.C.SPEC, g0=0., k=0.)
    m, g, avg = compare(cc.MultiChannelMemoryEngine(sp, cc.MEM_INTACT, cc.C.TRACER), s)
    assert avg == 0. and not g.any() and not m.any()


def test_refuse_residual_memory_or_mismatched_gains():
    s = cc.seed_world(73125001)
    with pytest.raises(ValueError):
        first_step(cc.build(replace(cc.MEM_INTACT, k_exp=.5)), s)
    s.Mf[1, 0, 0] = 1e-15
    with pytest.raises(ValueError):
        first_step(cc.build(cc.MEM_INTACT), s)


def test_growth_changes_membership_before_the_uptake_average():
    s = cc.seed_world(73125001)
    s.rho.fill(1e-4)
    s.U.fill(0.)
    s.V.fill(0.)
    s.C.fill(0.)
    s.C[0] = s.rho
    s.N.fill(.1)
    s.N[0, 0] = 1.
    m, g, avg = compare(cc.build(cc.MEM_INTACT), s)
    # Removal wins everywhere except the one strongly fed cell. The native
    # average includes this cell only, despite positive uptake elsewhere.
    assert g.min() > 0. and np.count_nonzero(m) == 2
    close(avg, g[0, 0])
    close(m[:, 0, 0], .0015 * math.tanh(1. - avg))
