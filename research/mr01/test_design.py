from dataclasses import replace
import numpy as np
import pytest

from research.mr00.comparison import region, same_state
from research.mr00.pilot import DEV
from research.mr00.source import cc
from .design import (schedule, coordinates, signal, drive, external, branches,
                     split, contrasts, DOSE, COMMON, REST, PHASE)
from .pilot import read_patch


def test_matched_drive_but_opposite_order():
    a, b = [np.array(schedule(h)) for h in ("LR", "RL")]
    assert not np.array_equal(a, b)
    np.testing.assert_array_equal(a[:PHASE], np.tile([DOSE, 0], (PHASE, 1)))
    np.testing.assert_array_equal(a[:, ::-1], b)
    np.testing.assert_array_equal(a[-COMMON-REST:], b[-COMMON-REST:])
    np.testing.assert_array_equal(a[-REST:], 0.)
    np.testing.assert_array_equal(a.sum(axis=1), b.sum(axis=1))
    np.testing.assert_allclose(a.sum(axis=0), b.sum(axis=0), atol=1e-12, rtol=0.)


def test_periodic_seam_fixed_geometry_and_offset_blindness():
    s = cc.seed_world(DEV)
    s.rho[0, 0] = 1.
    y, x = coordinates(s)
    np.testing.assert_array_equal(x.reshape(3,3)[0], [63, 0, 1])
    assert region(s)[y, x].all()
    v = np.tile([0., .3, .25], (2, 3))
    np.testing.assert_allclose(signal(v), [.25, .25])
    np.testing.assert_allclose(signal(v[:, ::-1]), [-.25, -.25])
    np.testing.assert_allclose(signal(v + .7), [.25, .25])
    with pytest.raises(ValueError):
        signal(np.ones((2, 10)))


def test_factorial_sign_swap_interaction_and_negative_control():
    r = split(.5, .25, -.25, -.125)
    assert r["donor"] == .0625 and r["background"] == .5625
    assert r["interaction"] == .375 and r["local"] == .625
    assert split(.1, .1, -.2, -.2)["donor"] == 0.
    assert split(.1, -.2, .1, -.2)["background"] == 0.
    fields = {k: [v,v] for k,v in dict(local=.5, global_=.1, intact=-.25, cross=.2).items()}
    fields["global"] = fields.pop("global_")
    zeros = {k:[0.,0.] for k in fields}
    forward = contrasts(dict(LR=fields, RL=zeros), 0)
    reverse = contrasts(dict(LR=zeros, RL=fields), 0)
    for k in ("local","intact","donor","background","global","local_minus_global"):
        assert forward[k] == -reverse[k]


def test_identical_histories_and_self_donors():
    base = cc.seed_world(DEV)
    idx = coordinates(base)
    a, b = [drive(base, "LR", idx) for _ in range(2)]
    same_state(a, b)
    pair = branches(a, b, region(base))
    same_state(pair["local"], pair["cross"])
    assert np.any(a.Mf) and not np.any(base.Mf)
    for name in ("global","cross","local"):
        assert not any(read_patch(pair[name], idx, None)["score"])


def test_concentration_not_quantity_and_no_donor_leak():
    a = cc.seed_world(DEV)
    b = a.copy()
    b.rho *= .5
    b.C *= .5
    b.Mf[0] = .25 * b.rho
    b.Mf[1] = -.5 * b.rho
    mask = region(a)
    new = external(a, b, mask)
    np.testing.assert_array_equal(new.Mf[:, mask], 0.)
    np.testing.assert_allclose(new.Mf[:, ~mask], 2*b.Mf[:, ~mask], rtol=1e-10, atol=1e-12)
    same_state(a, replace(new, Mf=a.Mf))
    b.Mf[:, mask] *= -1
    same_state(new, external(a, b, mask))
    with pytest.raises(ValueError):
        external(a, replace(b, step=b.step+1), mask)
    b.rho[0, 0] = 1e-12
    with pytest.raises(ValueError):
        external(a, b, mask)


def test_global_erase_can_rewrite_a_contrast_from_N_alone():
    s = cc.seed_world(DEV)
    s.rho.fill(.25)
    s.C.fill(0.)
    s.C[0] = s.rho
    s.N.fill(0.)
    coords = coordinates(s)
    s.N[coords[0][2::3], coords[1][2::3]] = .5
    spec = replace(cc.C.SPEC, g0=0., k=0.)
    for eta in (0., .015):
        e = cc.MultiChannelMemoryEngine(spec, replace(cc.MEM_INTACT,eta_w=eta), cc.C.TRACER)
        after = e.step(s)
        patch = after.mem()[:, coords[0], coords[1]]
        np.testing.assert_allclose(signal(patch), .1*eta*np.tanh(.5), atol=1e-12, rtol=1e-10)


def test_archive_replay_detects_forged_series(tmp_path, monkeypatch):
    from . import pilot, audit
    e = cc.build(cc.MEM_INTACT)
    base = cc.seed_world(DEV)
    for _ in range(7):
        base = e.step(base)
    monkeypatch.setattr(pilot, "root", lambda seed: base)
    path = tmp_path / "synthetic"
    plan = pilot.bench()
    plan["horizon"] = 1
    pilot.run(plan, path)
    audit.audit(path, path / pilot.RAW, plan)
    with pytest.raises(FileExistsError):
        pilot.run(plan, path)
    import gzip
    (path/f"{DEV}-on.json.gz").write_bytes(gzip.compress(b"{}"))
    with pytest.raises(ValueError, match="series digest"):
        audit.audit(path, path / pilot.RAW, plan)
