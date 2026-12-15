"""Passive C1c observer. The only state returned to the caller is native step() output."""
import sys

import numpy as np

from .source import cc

EPS = 1e-12
INTENSIVE = ("write", "forget", "template", "diffuse", "clip", "mask")
STAGES = ("transport", "growth", "input")
EXTENSIVE = ("transport", "copy", "removal")
CONCENTRATION = tuple("dc_" + k for k in EXTENSIVE) + INTENSIVE


def _capture(engine, state):
    """Read live locals *before* specified lines of the hash-pinned sc_mcm/engine.py.

    No recompiled physics, parameter patch, optimizer or instrumented fork.
    Fail closed if Python cannot expose all the expected transitions.
    """
    code = cc.MultiChannelMemoryEngine.step.__code__
    if engine.step.__func__.__code__ is not code or sys.gettrace() is not None:
        raise RuntimeError("MR00 needs the native step and a free thread trace hook")
    taps = {}
    channels = []

    def sample(frame, event, arg):
        if event != "line":
            return sample
        line = frame.f_lineno
        if line not in (56, 77, 80, 86, 105, 111, 115):
            return sample
        v = frame.f_locals
        if line == 56 and "gm" in v:  # loop back, after each face
            axis = {-2: "y", -1: "x"}[v["axis"]]
            taps["face_" + axis] = v["gm"].copy()
            taps["flux_" + axis] = v["fl"].copy()
            taps["m_start"] = v["fM"].copy()
        elif line == 80:
            for name in ("U", "V", "g"):
                taps[name + "_before_uptake_clip"] = v[name].copy()
        elif line in (77, 86, 105):
            stage = {77: "transport", 86: "growth", 105: "input"}[line]
            for key in ("Mf", "rho"):
                taps[key + "_" + stage] = v[key].copy()
            if line == 77:
                taps["m_transport"] = v["m"].copy()
            elif line == 86:
                taps["uptake"] = v["g"].copy()
                taps["N_spent"] = v["N"].copy()
            else:
                taps["m_input"] = v["m"].copy()
                taps["alive"] = v["alive"].copy()
                taps["psi"] = v["Psi"].copy()
        elif line == 111:
            channels.append((v["k"], v["dmk"].copy(), v["mk"].copy()))
        elif line == 115:
            taps["m_final"] = v["newm"].copy()
        return sample

    def trace(frame, event, arg):
        return sample if frame.f_code is code else None

    try:
        sys.settrace(trace)
        after = engine.step(state)
    finally:
        sys.settrace(None)
    if [v[0] for v in channels] != [0, 1]:
        raise RuntimeError("incomplete native memory trace")
    taps["rate"] = np.stack([v[1] for v in channels])
    taps["preclip"] = np.stack([v[2] for v in channels])
    return after, taps


def _parts(engine, state, r):
    """Analysis only. Signed memory amounts follow the direction of MATERIAL."""
    mp, dt = engine.mem, engine.spec.dt
    incoming = np.zeros_like(state.Mf)
    outgoing = np.zeros_like(state.Mf)
    for name, axis in (("y", -2), ("x", -1)):
        j, face = r["flux_" + name], r["face_" + name]
        pos, neg = np.where(j > 0, face, 0.), np.where(j < 0, face, 0.)
        incoming += dt * (np.roll(pos, 1, axis) - neg)
        outgoing += dt * (pos - np.roll(neg, 1, axis))

    m, rho = r["m_input"], r["rho_input"]
    nb = sum(np.roll(m, shift, axis) for axis in (-2, -1) for shift in (-1, 1))
    w = dt * r["alive"]
    clipped = np.clip(r["preclip"], -1., 1.)
    p = {
        "incoming": incoming, "outgoing": outgoing, "transport": incoming - outgoing,
        "copy": r["uptake"] * r["m_transport"],
        "uptake_clip": r["uptake"] - r["g_before_uptake_clip"],
        "copy_clip": (r["uptake"] - r["g_before_uptake_clip"]) * r["m_transport"],
        "removal": -dt * engine.spec.k * r["Mf_growth"],
        "floor": (rho - np.maximum(rho, EPS)) * m,
        "write": np.broadcast_to(w * mp.eta_w * r["psi"], m.shape).copy(),
        "forget": -w * np.asarray(mp.eta_d)[:, None, None] * m,
        "template": w * mp.eta_t * (nb / 4 - m),
        "diffuse": w * mp.D_m * (nb - 4 * m),
        "clip": clipped - r["preclip"], "mask": clipped * (r["alive"] - 1.),
    }

    # Change of quotient: Δ(M/s) = [ΔM - m_old Δrho - m_old Δ(s-rho)] / s_new.
    # This identity also holds for empty cells. m_growth is diagnostic only.
    old, rho0 = r["m_start"], state.rho
    for stage, term in zip(STAGES, EXTENSIVE):
        rho1 = r["rho_" + stage]
        s0, s1 = np.maximum(rho0, EPS), np.maximum(rho1, EPS)
        p["amount_" + term] = p[term] / s1
        p["density_" + term] = old * (rho0 - rho1) / s1
        p["den_floor_" + term] = old * ((s0 - rho0) - (s1 - rho1)) / s1
        p["dc_" + term] = sum(p[k + term] for k in ("amount_", "density_", "den_floor_"))
        old, rho0 = r["Mf_" + stage] / s1, rho1
    return p


def check(name, value, reference):
    value, reference = np.asarray(value), np.asarray(reference)
    if value.shape != reference.shape or value.dtype != reference.dtype:
        raise ValueError(f"{name}: shape or dtype mismatch")
    error = value.astype(float, copy=False) - reference
    bad = ~np.isfinite(error) | (np.abs(error) > 1e-12 + 1e-10 * np.abs(reference))
    if bad.any():
        raise ValueError(f"{name}: failure at {np.argwhere(bad)[0].tolist()}")
    return error


def _residuals(engine, st, after, r):
    """Reconstruct native boundaries cellwise. Never cancel across cells or channels."""
    sp, mp, dt = engine.spec, engine.mem, engine.spec.dt
    errors = {}

    def test(name, x, ref):
        errors["err_" + name] = check(name, x, ref)

    test("division_start", st.mem(), r["m_start"])
    drho, dm = np.zeros_like(st.rho), np.zeros_like(st.Mf)
    for name, axis in (("y", -2), ("x", -1)):
        j = engine._face_flux(st.rho, st.c, axis)
        test("flux_" + name, j, r["flux_" + name])
        face = j * np.where(j > 0, st.mem(), np.roll(st.mem(), -1, axis))
        test("face_" + name, face, r["face_" + name])
        drho += np.roll(j, 1, axis) - j
        dm += np.roll(face, 1, axis) - face
    test("divergence", r["transport"], dt * dm)
    test("rho_transport", st.rho + dt * drho, r["rho_transport"])
    rt = r["rho_transport"]
    u, v = (r[name + "_before_uptake_clip"] / np.maximum(rt, EPS) for name in ("U", "V"))
    sigma = (u - v) / (u + v + EPS)
    raw = dt * sp.g0 * rt * st.N * np.maximum(0., 1 - rt / sp.rho_max)
    raw *= (1 + sp.beta * sigma) * (1 + mp.lam_plus * np.tanh(r["m_transport"].sum(axis=0)))
    test("uptake_rate", raw, r["g_before_uptake_clip"])
    test("uptake_projection", np.clip(raw, 0., np.maximum(st.N, 0.)), r["uptake"])
    test("uptake_clip", raw + r["uptake_clip"], after.uptake)
    test("copy_clip", raw * r["m_transport"] + r["copy_clip"], r["copy"])
    test("uptake", r["uptake"], after.uptake)
    test("nutrient", st.N - after.uptake, r["N_spent"])
    test("rho_growth", r["rho_transport"] + after.uptake, r["rho_growth"])
    test("rho_removal", (1 - dt * sp.k) * r["rho_growth"], r["rho_input"])
    test("rho_end", r["rho_input"], after.rho)
    test("cohorts", after.C.sum(axis=0), after.rho)
    # Periodic transport conserves total matter before uptake and removal.
    test("mass", np.sum(r["rho_transport"]), np.sum(st.rho))
    test("memory_flux", r["transport"].sum(axis=(1, 2)), np.zeros(2))

    prev, m = st.Mf, st.mem()
    for stage, term in zip(STAGES, EXTENSIVE):
        native = r["Mf_" + stage]
        test(term, prev + r[term], native)
        divided = native / np.maximum(r["rho_" + stage], EPS)
        if stage != "growth":
            test("division_" + stage, divided, r["m_" + stage])
        test("dc_" + term, m + r["dc_" + term], divided)
        prev, m = native, divided

    live = after.rho > 1e-4
    test("alive", live, r["alive"])
    avg = after.uptake[live].mean() if live.any() else 0.
    test("signal", np.tanh(mp.k_exp * (st.N - after.uptake - st.c)
                           + mp.k_up * (after.uptake - avg)), r["psi"])
    lap = sum(np.roll(m, j, i) - m for i in (-2, -1) for j in (1, -1))
    test("rate", mp.eta_w * r["psi"] - np.array(mp.eta_d)[:, None, None] * m
         + (mp.D_m + mp.eta_t / 4) * lap, r["rate"])
    test("alive_rate", sum(r[k] for k in INTENSIVE[:4]), dt * live * r["rate"])
    test("add", m + sum(r[k] for k in INTENSIVE[:4]), r["preclip"])
    test("clip", r["preclip"] + r["clip"], np.clip(r["preclip"], -1., 1.))
    test("mask", r["preclip"] + r["clip"] + r["mask"], r["m_final"])
    test("floor", prev + r["floor"], after.rho * m)
    test("projection", after.rho * r["m_final"], after.Mf)
    test("concentration", st.mem() + sum(r[k] for k in CONCENTRATION), after.mem())
    test("extensive", st.Mf + sum(r[k] for k in EXTENSIVE) + r["floor"]
         + after.rho * sum(r[k] for k in INTENSIVE), after.Mf)
    return errors


def observe(engine, state):
    after, r = _capture(engine, state)
    r.update(_parts(engine, state, r))
    r.update(_residuals(engine, state, after, r))
    return after, r


def verify(engine, state, after, record):
    """Check a serialized record against fresh native observations, including zero terms."""
    expected, ref = observe(engine, state)
    fields = list(record)
    if len(set(fields)) != len(fields) or set(fields) != set(ref):
        raise ValueError("missing, duplicate or unexpected ledger field")
    if after.step != expected.step:
        raise ValueError("wrong clock")
    for k in vars(expected).keys() - {"step"}:
        check(k, getattr(after, k), getattr(expected, k))
    for k, value in ref.items():
        check(k, record[k], value)
    _residuals(engine, state, after, record)
