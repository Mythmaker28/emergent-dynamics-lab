"""Fixed-site contrasts. Accounts describe realized paths, not causal mediation."""

import numpy as np

from .checkpoint import FIELDS, MEM_OFF, loads, validate
from .ledger import CONCENTRATION, check, observe
from .source import cc


def region(state):
    """Toroidal 3x3 centered on pre-intervention maximum density, row-major ties."""
    cells = np.zeros_like(state.rho, dtype=bool)
    y, x = np.unravel_index(state.rho.argmax(), cells.shape)
    cells[np.ix_((y + np.arange(-1, 2)) % cells.shape[0],
                 (x + np.arange(-1, 2)) % cells.shape[1])] = True
    return cells


def intervene(state, cells, damage):
    if cells.dtype != bool or cells.shape != state.rho.shape or not cells.any():
        raise ValueError("invalid region")
    if damage not in (0, 1):
        raise ValueError("binary damage required")
    result = state.copy()
    result.Mf[:, cells] *= 1. - damage
    return result


def same_arrays(a, b):
    if a.keys() != b.keys():
        raise ValueError("different field inventory")
    for k in a:
        x, y = a[k], b[k]
        if x.shape != y.shape or x.dtype != y.dtype or x.tobytes() != y.tobytes():
            raise ValueError("byte mismatch: " + k)


def same_state(a, b):
    if a.step != b.step:
        raise ValueError("clock mismatch")
    same_arrays({k: getattr(a, k) for k in FIELDS}, {k: getattr(b, k) for k in FIELDS})


def triplet(blob, original, cells, writing, horizon):
    """Yield the intact/damaged paths after checking sham and unobserved controls."""
    engines, states = {}, {}
    for branch in ("intact", "sham", "damaged"):
        engine, state, _ = loads(blob)
        same_state(original, state)
        engines[branch] = engine if writing else cc.build(MEM_OFF)
        states[branch] = state if branch == "intact" else intervene(state, cells, int(branch == "damaged"))
    same_state(states["intact"], states["sham"])
    plain = {"intact": original, "damaged": states["damaged"].copy()}
    reference = cc.build(cc.MEM_INTACT if writing else MEM_OFF)
    yield 0, states["intact"], states["damaged"], None, None
    for step in range(1, horizon + 1):
        logs = {}
        for branch, engine in engines.items():
            state, logs[branch] = observe(engine, states[branch])
            validate(engine, state)
            states[branch] = state
            if branch in plain:
                plain[branch] = reference.step(plain[branch])
                same_state(plain[branch], state)
        same_state(states["intact"], states["sham"])
        same_arrays(logs["intact"], logs["sham"])
        yield step, states["intact"], states["damaged"], logs["intact"], logs["damaged"]


def measure(original, intact, damaged, cells, k, writing):
    a, b = intact.mem()[k], damaged.mem()[k]
    target, x, y = original.mem()[k, cells], a[cells], b[cells]
    ra, rb = intact.rho[cells], damaged.rho[cells]
    reason = []
    if any((v <= 1e-4).any() for v in (original.rho[cells], ra, rb)):
        reason.append("support_loss")
    if np.max(abs(x)) <= 1e-12 or np.max(abs(target)) <= 1e-12:
        reason.append("absent_reference")
    if np.std(x) <= 1e-12 or np.std(target) <= 1e-12:
        reason.append("no_spatial_contrast")
    return dict(
        region_mse=float(np.mean((x-y)**2)), domain_mse=float(np.mean((a-b)**2)),
        bias=float(np.mean(y-x)), centered_mse=float(np.var(y-x)),
        ref_rms=float(np.mean(x*x)**.5), damaged_rms=float(np.mean(y*y)**.5),
        ref_sd=float(np.std(x)), damaged_sd=float(np.std(y)),
        ref_mass=float(ra.sum()), damaged_mass=float(rb.sum()),
        ref_alive=int((ra > 1e-4).sum()), damaged_alive=int((rb > 1e-4).sum()),
        ref_pattern=x.tolist(), damaged_pattern=y.tolist(),
        unavailable=reason, writing=writing,
    )


def boundary(record, cells, k, dt):
    """Signed amounts carried across the cut, excluding both internal directions."""
    ins, outs = 0., 0.
    for name, axis in (("y", 0), ("x", 1)):
        j = record["flux_" + name]
        q = record["face_" + name][k]
        other = np.roll(cells, -1, axis)
        donor = np.where(j > 0, cells, other)
        crossing = dt * np.sign(j) * q * (cells != other)
        ins += crossing[~donor].sum()
        outs += crossing[donor].sum()
    check("region flux", ins - outs, record["transport"][k, cells].sum())
    return float(ins), float(outs)


def account(original, cells, k, records, frames):
    """Use a fixed linear projection to separate a returning field from a fading reference.

    Sum of per-term projections reconstructs the damaged endpoint along the
    pre-damage vector. A second account uses the mean-subtracted vector.
    """
    base = original.mem()[k, cells]
    flags = sorted({x for f in frames for x in f["unavailable"]})
    if flags:
        return {"status": "uninterpretable", "reasons": flags}
    result = {}
    for name, axis in (("amplitude", base), ("contrast", base - base.mean())):
        weights = axis / (axis @ axis)
        if name == "contrast":
            weights = weights - weights.mean()
        branches = {}
        for branch in ("ref", "damaged"):
            parts = {term: float(weights @ records[branch][term][k, cells])
                     for term in CONCENTRATION}
            start = weights @ frames[0][branch + "_pattern"]
            end = weights @ frames[-1][branch + "_pattern"]
            residual = check("projection", start + sum(parts.values()), end)
            branches[branch] = dict(start=float(start), end=float(end), parts=parts,
                                    residual=float(residual))
        result[name] = branches
    # Deliberately never infer recovery of history from convergence.
    if frames[-1]["damaged_rms"] <= 1e-12:
        status = "empty_damage_site"
    elif frames[-1]["writing"]:
        status = "writing_enabled"
    else:
        status = "redistribution_only"
    return dict(status=status, **result)
