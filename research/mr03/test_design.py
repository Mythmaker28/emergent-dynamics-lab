from dataclasses import replace

import numpy as np
import pytest

from research.mr00.checkpoint import FIELDS
from research.mr00.comparison import same_state
from research.mr00.pilot import DEV
from research.mr00.source import cc
from research.mr02.intervention import equalize
from .design import ARMS, fork


def fixture():
    a, b = cc.seed_world(DEV), cc.seed_world(DEV)
    for s, d, u, v, n, c in ((a, .75, .2, .8, .8, .2), (b, .25, .6, .4, .4, .5)):
        s.rho.fill(d)
        s.C.fill(0.)
        s.C[0] = s.rho
        s.U[:] = d*u
        s.V[:] = d*v
        s.N.fill(n)
        s.c.fill(c)
        s.uptake.fill(n/100)
    return a, b


@pytest.mark.parametrize("arm", (*ARMS, "sham"))
def test_symmetry_conservation_and_copies(arm):
    pair = fixture()
    x, y = fork(pair, arm)
    ry, rx = fork(pair[::-1], arm)
    same_state(x, rx)
    same_state(y, ry)
    for k in FIELDS:
        l, r = getattr(x, k), getattr(y, k)
        assert not np.shares_memory(l, r) and not np.shares_memory(l, getattr(pair[0], k))
        np.testing.assert_allclose(l+r, sum(getattr(s, k) for s in pair), atol=1e-15, rtol=0.)
    for s, z in zip(pair, fixture()):
        same_state(s, z)


def test_weighted_pooling_and_donor_example():
    pair = fixture()
    x, y = fork(pair, "rho")
    for s in (x, y):
        np.testing.assert_allclose(s.U/s.rho, .3)
        np.testing.assert_allclose(s.V/s.rho, .7)
    assert x.rho[0,0] == .75 and y.rho[0,0] == .25
    x, y = fork(pair, "uv")
    np.testing.assert_array_equal(x.rho, .5)
    np.testing.assert_array_equal(y.rho, .5)
    np.testing.assert_allclose(x.U, .1)
    np.testing.assert_allclose(y.U, .2)
    np.testing.assert_allclose(x.V, .4)
    np.testing.assert_allclose(y.V, .3)


def test_sham_and_prior_arms():
    pair = fixture()
    for arm in ("sham", "base", "N"):
        for x, y in zip(fork(pair, arm), equalize(*pair, active=arm=="N")):
            same_state(x, y)
    for arm in ("c", "Nc"):
        for old, new in zip(pair, fork(pair, arm)):
            np.testing.assert_array_equal(new.c, .35)
            np.testing.assert_allclose(new.N, .6 if arm=="Nc" else old.N)


def test_null_overwrites_stale_uptake():
    x, y = fork(fixture(), "null")
    assert not np.array_equal(x.uptake, y.uptake)
    eng = cc.build(cc.MEM_INTACT)
    same_state(eng.step(x), eng.step(y))


def test_guards():
    x,y = fixture()
    with pytest.raises(ValueError):
        fork((x,replace(y, step=y.step+1)), "N")
    with pytest.raises(ValueError):
        fork((x,y), "unknown")
    y.Mf[0,2,2] = 1e-15
    with pytest.raises(ValueError):
        fork((x,y), "Nc")
    y.Mf.fill(0.)
    y.C[:,2,2] = y.rho[2,2] = 0.
    with pytest.raises(ValueError):
        fork((x,y), "rho")
