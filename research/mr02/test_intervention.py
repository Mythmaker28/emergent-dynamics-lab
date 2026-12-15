from dataclasses import replace
import gzip
import numpy as np
import pytest

from research.mr00.comparison import same_state
from research.mr00.pilot import DEV
from research.mr00.source import cc
from .intervention import equalize, nutrient_budget
from . import audit, pilot


def example():
    s = cc.seed_world(DEV)
    s.N[:] = .4
    b = s.copy()
    b.c[:] = .1
    s.N[0,0], b.N[0,0], b.N[-1,-1] = 0., 1., 1.2
    return s, b


def test_treatment_preserves_every_pair_sum_and_background():
    a, b = example()
    copies = a.copy(), b.copy()
    sham = equalize(a, b, active=False)
    left, right = equalize(a, b, active=True)
    for i, (start, end) in enumerate(((a,left), (b,right))):
        same_state(start, copies[i])
        same_state(start, sham[i])
        same_state(start, replace(end, N=start.N))
        assert not np.shares_memory(start.N, end.N)
    assert not np.shares_memory(left.N, right.N)
    assert left.N[0,0] == .5 and left.N[-1,-1] == .8 and right.N[3,3] == .4
    np.testing.assert_array_equal(left.N + right.N, a.N + b.N)
    np.testing.assert_array_equal(left.N, right.N)
    reverse = equalize(b, a, active=True)
    same_state(reverse[0], right)
    same_state(reverse[1], left)
    same_state(left, equalize(left, right, active=True)[0])


def test_reject_mismatch_and_unerased_state():
    a, b = example()
    with pytest.raises(ValueError):
        equalize(a, replace(b,step=1), active=True)
    b.Mf[0, 0, 1] = 1e-14
    with pytest.raises(ValueError):
        equalize(a, b, active=True)


def test_one_time_only_identical_N_diverges_after_different_uptake():
    a = cc.seed_world(DEV)
    b = replace(a.copy(), U=a.V.copy(), V=a.U.copy())
    initial = equalize(a, b, active=True)
    engine = cc.build(cc.MEM_INTACT)
    after = tuple(engine.step(s) for s in initial)
    nutrient_budget(initial, after, engine.spec)
    assert np.max(abs(after[0].N - after[1].N)) > 1e-6
    # A fictitious clamp would erase the response and must fail the identity.
    with pytest.raises(ValueError, match="paired N"):
        nutrient_budget(initial, [after[0], replace(after[1], N=after[0].N)], engine.spec)


def test_only_N_different_treatment_closes_all_differences():
    a, b = example()
    b.c.fill(0.)
    e = cc.build(cc.MEM_INTACT)
    assert not np.array_equal(e.step(a).Mf, e.step(b).Mf)
    x, y = equalize(a, b, active=True)
    for _ in range(3):
        x, y = e.step(x), e.step(y)
        same_state(x, y)


def test_residual_from_attractant_when_N_is_matched():
    a, b = example()
    e = cc.MultiChannelMemoryEngine(replace(cc.C.SPEC, g0=0.), cc.MEM_INTACT, cc.C.TRACER)
    x, y = equalize(a, b, active=True)
    delta = (e.step(x).mem() - e.step(y).mem())[:,0,0]
    np.testing.assert_allclose(delta, .0015*(np.tanh(.5)-np.tanh(.4)), atol=1e-12, rtol=1e-10)


def test_archive_tamper_and_no_overwrite(tmp_path, monkeypatch):
    x, y = example()
    # Synthetic pair, substitute only initialization, exercise both modes.
    monkeypatch.setattr(pilot, "root", lambda seed: replace(x, step=800))
    plan, path = pilot.bench(), tmp_path/"fixture"
    plan["steps"] = 2
    pilot.run(plan, path)
    audit.audit(path, path/pilot.RAW, plan)
    with pytest.raises(FileExistsError):
        pilot.run(plan, path)
    (path/f"{DEV}-on.json.gz").write_bytes(gzip.compress(b"{}"))
    with pytest.raises(ValueError, match="series digest"):
        audit.audit(path, path/pilot.RAW, plan)


def test_resource_stop(tmp_path):
    plan, path = pilot.bench(), tmp_path/"test"
    plan["max_bytes"] = 4096
    with pytest.raises(RuntimeError, match="storage"):
        pilot.run(plan, path)
    assert "STOP" in (path/"inventory.json").read_text()
