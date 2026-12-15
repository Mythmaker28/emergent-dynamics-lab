"""Analytic one-step controls. Constructed fields and parameter limits are DEV only."""
from dataclasses import replace

import numpy as np
import pytest

from .ledger import observe
from .source import cc


SEED = 73125001
PASSIVE = replace(cc.MEM_INTACT, eta_w=0., eta_d1=0., eta_d2=0., eta_t=0., D_m=0.)


def close(actual, reference):
    np.testing.assert_allclose(actual, reference, rtol=1e-10, atol=1e-12, equal_nan=False)


def uniform():
    state = cc.seed_world(SEED)
    state.rho.fill(.25)
    state.C.fill(0.)
    state.C[0] = state.rho
    state.U.fill(0.)
    state.V.fill(0.)
    return state


def closed(mem, **spec):
    return cc.MultiChannelMemoryEngine(replace(cc.C.SPEC, g0=0., k=0., **spec), mem, cc.C.TRACER)


@pytest.mark.parametrize("peak", [.001, .1])
def test_periodic_transport_follows_total_flux_even_against_attractant(peak):
    state = uniform()
    state.rho[0, 0] = state.C[0, 0, 0] = .75
    state.c[0, 0] = peak
    inner, outer = np.array([.5, -.25]), np.array([.125, -.125])
    state.Mf[:] = .25 * outer[:, None, None]
    state.Mf[:, 0, 0] = .75 * inner
    # Positive outward mass flux for the weak peak, negative for the strong peak.
    j = .07778 * .5 - 9.5 * peak * .25**2 / (1 + (.5 * peak)**2)
    outward = j * (inner if peak == .001 else outer)
    after, rec = observe(closed(PASSIVE), state)
    close(rec["face_x"][:, 0, -1], -outward)
    close(rec["face_y"][:, -1, 0], -outward)
    close(rec["face_x"][:, 0, 0], outward)
    close(rec["face_y"][:, 0, 0], outward)
    close(rec["outgoing"][:, 0, 0], 4 * .1 * outward if j > 0 else 0.)
    close(rec["incoming"][:, 0, 0], -4 * .1 * outward if j < 0 else 0.)
    delta = np.zeros_like(state.Mf)
    delta[:, 0, 0] = -4 * .1 * outward
    for y, x in ((0, -1), (-1, 0), (0, 1), (1, 0)):
        delta[:, y, x] = .1 * outward
    close(rec["transport"], delta)
    close(after.Mf, state.Mf + delta)
    close(after.rho.sum(), state.rho.sum())


def test_copy_removal_preserve_concentration_but_not_quantity():
    state = uniform()
    m = np.array([.5, -.5])
    state.Mf[:] = .25 * m[:, None, None]
    after, rec = observe(cc.build(PASSIVE), state)
    # No uptake modulation since u=v and m_plus=0. Removal includes new mass.
    g = .1 * .06154 * .25 * .75
    close(after.uptake, g)
    close(rec["copy"][:, 0, 0], g * m)
    close(rec["removal"][:, 0, 0], -.1 * .02588 * (.25 + g) * m)
    close(rec["dc_copy"], 0.)
    close(rec["dc_removal"], 0.)
    close(after.mem(), state.mem())
    close(after.c, .1 * .2 * .25 * (1 + .15 * np.tanh(1.)))  # rho_start drives production


def test_apparent_recovery_in_hole_from_surrounding_concentrations_alone():
    state = uniform()
    m = np.array([.75, -.25])
    state.Mf[:] = .25 * m[:, None, None]
    engine = closed(replace(PASSIVE, eta_t=.01, D_m=.01))
    intact = engine.step(state)
    state.Mf[:, 0, 0] = 0.
    after, rec = observe(engine, state)
    for key in ("transport", "copy", "removal", "write", "forget"):
        close(rec[key], 0.)
    close(rec["template"][:, 0, 0], .001 * m)
    close(rec["diffuse"][:, 0, 0], .004 * m)
    close(intact.mem()[:, 0, 0], m)
    close(after.mem()[:, 0, 0], .005 * m)
    # Smaller regional error coincides with a deficit just across the boundary.
    close(after.mem()[:, -1, 0], (1 - .00125) * m)


def test_experience_uses_post_consumption_N_and_common_preupdate_m():
    state = uniform()
    m = np.array([.25, -.25])
    state.Mf[:, 0, 0] = .25 * m
    state.N.fill(0.)
    state.N[0, 0] = 1.
    after, rec = observe(cc.build(cc.MEM_INTACT), state)
    g = .1 * .06154 * .25 * .75
    psi = np.tanh((1 - g) + (g - g / 4096))
    close(rec["psi"][0, 0], psi)
    close(rec["write"][:, 0, 0], .0015 * psi)
    close(rec["forget"][:, 0, 0], -np.array([.035, .0006]) * m)
    close(rec["template"][:, 0, 0], -.001 * m)
    close(rec["diffuse"][:, 0, 0], -.004 * m)
    close(after.mem()[:, 0, 0], np.array([.96, .9944]) * m + .0015 * psi)


@pytest.mark.parametrize("rho", [5e-13, 1e-4, np.nextafter(1e-4, 1.)])
def test_density_floor_and_strict_alive_boundary(rho):
    state = uniform()
    state.rho[0, 0] = state.C[0, 0, 0] = rho
    state.Mf[:, 0, 0] = .75 * rho
    after, rec = observe(closed(PASSIVE, D_rho=0.), state)
    expected = .375 if rho < 1e-12 else .75
    close(rec["m_input"][:, 0, 0], expected)
    # Divide by rho here to detect loss of a term smaller than the absolute tolerance.
    close(rec["floor"][:, 0, 0] / rho, expected - .75)
    close(rec["mask"][:, 0, 0], -expected if rho <= 1e-4 else 0.)
    close(after.mem()[:, 0, 0], 0. if rho <= 1e-4 else expected)


def test_subthreshold_trace_is_read_by_neighbor_before_final_mask():
    state = uniform()
    state.rho[0, 0] = state.C[0, 0, 0] = 1e-4
    state.Mf[:, 0, 0] = .5e-4
    engine = closed(cc.MEM_INTACT, D_rho=0.)
    after, rec = observe(engine, state)
    for key in ("write", "forget", "template", "diffuse"):
        close(rec[key][:, 0, 0], 0.)  # no local rate at the masked site
    close(rec["mask"][:, 0, 0], -.5)
    close(after.mem()[:, 0, 0], 0.)
    close(rec["template"][:, 0, 1], .00025 * .5)
    close(rec["diffuse"][:, 0, 1], .001 * .5)
    close(after.mem()[:, 0, 1], .0015 * np.tanh(1.) + .00125 * .5)


def test_removal_under_floor_does_change_concentration_before_mask():
    state = uniform()
    state.rho[0, 0] = state.C[0, 0, 0] = 5e-13
    state.Mf[:, 0, 0] = .75 * 5e-13
    spec = replace(cc.C.SPEC, g0=0., D_rho=0.)
    _, rec = observe(cc.MultiChannelMemoryEngine(spec, PASSIVE, cc.C.TRACER), state)
    loss = .375 * .1 * .02588
    close(rec["density_removal"][:, 0, 0], .5 * loss)
    close(rec["den_floor_removal"][:, 0, 0], -.5 * loss)
    close(rec["dc_removal"][:, 0, 0], -loss)
    close(rec["m_input"][:, 0, 0], .375 - loss)


@pytest.mark.parametrize("sign", [-1., 1.])
def test_saturation_is_a_signed_projection(sign):
    state = uniform()
    state.Mf.fill(.25 * .99 * sign)
    state.N.fill(float(sign > 0))
    state.c.fill(float(sign < 0))
    after, rec = observe(closed(replace(PASSIVE, eta_w=1.)), state)
    raw = sign * (.99 + .1 * np.tanh(1.))
    close(rec["preclip"], raw)
    close(rec["clip"], sign - raw)
    close(rec["mask"], 0.)
    close(after.mem(), sign)


def test_zero_is_invariant_with_nonzero_experience_when_writing_is_off():
    state = cc.seed_world(SEED)
    engine = cc.build(replace(cc.MEM_INTACT, eta_w=0.))
    for _ in range(5):
        state, rec = observe(engine, state)
        assert np.any(rec["psi"])
        for key in ("incoming", "outgoing", "copy", "removal", "m_transport", "m_input",
                    "write", "forget", "template", "diffuse", "floor", "preclip", "clip",
                    "mask", "m_final"):
            assert not np.any(rec[key]), key
        assert not np.any(state.Mf)


def test_permuting_origin_labels_cannot_change_physics_or_memory_ledger():
    a = cc.seed_world(SEED)
    b = a.copy()
    b.C[:4] = a.C[:4][::-1]
    engine = cc.build(cc.MEM_INTACT)
    for _ in range(5):
        a, rec_a = observe(engine, a)
        b, rec_b = observe(engine, b)
        assert not np.array_equal(a.C, b.C)
        for key in ("rho", "U", "V", "c", "N", "uptake", "Mf"):
            assert getattr(a, key).tobytes() == getattr(b, key).tobytes()
        assert rec_a.keys() == rec_b.keys()
        for key in rec_a:
            assert rec_a[key].tobytes() == rec_b[key].tobytes(), key


def test_error_falls_due_only_to_loss_in_reference():
    state = uniform()
    state.Mf.fill(.25 * .5)
    engine = closed(replace(cc.MEM_INTACT, eta_w=0.))
    intact, ref = observe(engine, state)
    state.Mf.fill(0.)
    damaged, erased = observe(engine, state)
    close(ref["forget"][:, 0, 0], -.5 * np.array([.035, .0006]))
    for key in ("transport", "template", "diffuse", "write", "mask", "clip"):
        close(ref[key], 0.)
        close(erased[key], 0.)
    assert not np.any(damaged.Mf)
    assert np.all((intact.mem() - damaged.mem())**2 < .5**2)


def test_common_writing_can_replace_opposite_inputs():
    # Constructed limit dt*eta_d=1, no growth, no residual contrast.
    engine = closed(replace(cc.MEM_INTACT, eta_d1=10., eta_d2=10.))
    written = .0015 * np.tanh(1.)
    for sign in (-1., 1.):
        state = uniform()
        state.Mf.fill(.25 * sign * .5)
        after, rec = observe(engine, state)
        close(rec["forget"], -sign * .5)
        close(rec["write"], written)
        close(after.mem(), written)
