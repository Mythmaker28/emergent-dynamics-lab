"""State-only operation and accounting for paired C1c continuations."""
from dataclasses import replace
import numpy as np

from research.mr00.checkpoint import validate
from research.mr00.comparison import same_state
from research.mr00.ledger import check
from research.mr00.source import cc
from research.mr01.design import signal
from research.write_sources_mr01 import secant


def equalize(a, b, *, active):
    """Both sham and treatment compute the midpoint on the whole torus once."""
    if type(active) is not bool or a.step != b.step:
        raise ValueError("unmatched intervention")
    engine = cc.build(cc.MEM_INTACT)
    for s in (a, b):
        validate(engine, s)
        if np.any(s.Mf):
            raise ValueError("expected global memory erasure")
    midpoint = (a.N + b.N) * .5
    output = []
    for s in (a, b):
        new = s.copy()
        new.N[:] = np.where(active, midpoint, s.N)
        same_state(s, replace(new, N=s.N))
        validate(engine, new)
        output.append(new)
    left, right = output
    if active and left.N.tobytes() != right.N.tobytes():
        raise ValueError("different midpoint arrays")
    check("nutrient conservation per location", left.N + right.N, a.N + b.N)
    return left, right


def intervention_record(before, after):
    a, b = before
    left, right = after
    return dict(
        initial_N_difference_max=float(abs(a.N-b.N).max()),
        final_N_difference_max=float(abs(left.N-right.N).max()),
        initial_totals=[float(s.N.sum()) for s in before],
        final_totals=[float(s.N.sum()) for s in after],
        sum_error_max=float(abs((left.N+right.N)-(a.N+b.N)).max()),
        moved_L1=[float(abs(t.N-s.N).sum()) for s,t in zip(before, after)])


def nutrient_budget(before, after, spec):
    """Post-step paired N gap from the entering gap and differential uptake."""
    dn = before[0].N - before[1].N
    dg = after[0].uptake - after[1].uptake
    spent = dn - dg
    lap = sum(np.roll(spent, d, ax) - spent for ax in (0, 1) for d in (-1, 1))
    predicted = (1 - spec.dt * spec.F) * spent + spec.dt * spec.D_N * lap
    return check("paired N update", predicted, after[0].N - after[1].N)


def rms(x):
    return float(np.sqrt(np.mean(x*x)))


def components(before, after, coords, engine, direct):
    """Account for signed LR−RL writing. Local uptake cancels at unit gains."""
    if engine.mem.k_exp != 1. or engine.mem.k_up != 1.:
        raise ValueError("unexpected writer gains")
    vectors = []
    for s, t in zip(before, after):
        live = t.rho > 1e-4
        if not live[coords].all():
            return None
        avg = float(t.uptake[live].mean())
        vectors.append(np.stack((s.N[coords], -s.c[coords], np.full(9, -avg))))
    a, b = vectors
    za, zb = a.sum(axis=0), b.sum(axis=0)
    w = engine.spec.dt * engine.mem.eta_w
    delta = w * secant(za, zb) * (a-b)
    check("cell writer", delta.sum(axis=0), w * (np.tanh(za) - np.tanh(zb)))
    terms = delta[:, 2::3].mean(axis=1) - delta[:, ::3].mean(axis=1)
    check("paired writer", np.repeat(terms.sum(), 2), direct)
    return dict(zip(("N", "attractant", "mean_uptake"), terms.tolist()))


def contrasts(frames, after, coords):
    """Retain spatial differences in addition to the signed central readout."""
    a, b = after
    patch = (a.mem() - b.mem())[:, coords[0], coords[1]]
    margin = np.subtract(frames[0]["score"], frames[1]["score"])
    check("paired patch", signal(patch), margin)
    return dict(delta=margin.tolist(), patch_rms=[rms(k) for k in patch],
                grid_rms=[rms(k) for k in a.mem()-b.mem()],
                nutrient_rms=rms(a.N-b.N), nutrient_patch_rms=rms(a.N[coords]-b.N[coords]),
                attractant_patch_rms=rms(a.c[coords]-b.c[coords]),
                uptake_patch_rms=rms(a.uptake[coords]-b.uptake[coords]),
                support=[x["occupied"] for x in frames])
