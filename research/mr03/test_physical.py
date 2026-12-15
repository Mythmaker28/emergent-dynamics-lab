"""Analytical and adversarial checks on C1c attractant and auxiliary state."""
from dataclasses import replace

import numpy as np
import pytest

from research.mr00.checkpoint import MEM_OFF, validate
from research.mr00.comparison import same_arrays
from research.mr00.ledger import check
from research.mr00.pilot import DEV
from research.mr00.source import cc
from research.mr03.physical import c_budget


@pytest.mark.parametrize("memory", [cc.MEM_INTACT, MEM_OFF])
def test_first_attractant_contrast_reads_entering_density(memory):
    engine = cc.build(memory)
    x = cc.seed_world(DEV)
    y = x.copy()
    # Reflect the entire density and its partition. N and c stay identical.
    for field in (y.rho, y.U, y.V, y.C):
        field[...] = field[..., ::-1].copy()
    a, b = engine.step(x), engine.step(y)
    assert np.max(abs(a.rho - b.rho - (x.rho - y.rho))) > 1.e-5
    check("first source", a.c - b.c, .02 * (x.rho - y.rho))
    error = c_budget((x, y), (a, b), engine.spec)
    assert error.shape == x.rho.shape and np.max(abs(error)) < 1.e-12


def test_periodic_impulse_has_four_equal_neighbours():
    engine = cc.build(cc.MEM_INTACT)
    x = cc.seed_world(DEV)
    y = x.copy()
    x.c[0, 0] = 1.e-3
    a, b = engine.step(x), engine.step(y)
    expected = np.zeros_like(x.c)
    expected[0, 0] = 1.e-3 * (1. - .1 * (.06909 + 4 * .68))
    expected[[0, 0, 1, -1], [1, -1, 0, 0]] = 1.e-3 * .068
    check("periodic impulse", a.c - b.c, expected)
    c_budget((x, y), (a, b), engine.spec)


def test_feedback_uses_updated_memory_and_detects_shared_error():
    engine = cc.build(cc.MEM_INTACT)
    x = cc.seed_world(DEV)
    y = x.copy()
    x.Mf[0] = .25 * x.rho
    a, b = engine.step(x), engine.step(y)
    c_budget((x, y), (a, b), engine.spec)
    stale = .02 * x.rho * .15 * np.tanh(.25)
    assert np.max(abs(a.c - b.c - stale)) > 1.e-7
    with pytest.raises(ValueError, match="attractant"):
        c_budget((x, y), (replace(a, Mf=x.Mf), b), engine.spec)
    # Equal corruptions cancel in the pair. The individual balances catch them.
    a.c[-1, 0] += 1.e-8
    b.c[-1, 0] += 1.e-8
    with pytest.raises(ValueError, match="attractant update"):
        c_budget((x, y), (a, b), engine.spec)


@pytest.mark.parametrize("memory", [cc.MEM_INTACT, MEM_OFF])
def test_cohort_history_and_lagged_uptake_cannot_drive_rewriting(memory):
    engine = cc.build(memory)
    x = cc.seed_world(DEV)
    x.step = 199  # Exercise the change of active feed cohort.
    y = x.copy()
    y.C.fill(0.)
    y.C[-1] = y.rho
    y.uptake.fill(.001)
    assert not x.Mf.any() and not y.Mf.any()
    assert not np.array_equal(x.uptake, y.uptake)
    for _ in range(16):
        for state in (x, y):
            validate(engine, state)
        assert not np.array_equal(x.C, y.C)
        a, b = engine.step(x), engine.step(y)
        c_budget((x, y), (a, b), engine.spec)
        fields = ("rho", "U", "V", "N", "c", "Mf", "uptake")
        same_arrays({k: getattr(a, k) for k in fields}, {k: getattr(b, k) for k in fields})
        x, y = a, b
    assert bool(x.Mf.any()) == bool(memory.eta_w)
