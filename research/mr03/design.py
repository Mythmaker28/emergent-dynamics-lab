"""Conservative, simultaneous fork operations. No dynamics or labels are added."""
from dataclasses import replace
import numpy as np

from research.mr00.checkpoint import FIELDS, validate
from research.mr00.comparison import same_state
from research.mr00.ledger import check
from research.mr00.source import cc

ARMS = ("base", "N", "c", "Nc", "rho", "uv", "null")
PAIRED = ("rho", "uv", "null")


def fork(pair, arm):
    """rho leaves density mismatched, uv leaves composition mismatched."""
    a, b = pair
    if a.step != b.step or arm not in (*ARMS, "sham"):
        raise ValueError("unmatched clock or unknown arm")
    eng = cc.build(cc.MEM_INTACT)
    for s in pair:
        validate(eng, s)
        if np.any(s.Mf) or np.any(s.rho <= 1e-12):
            raise ValueError("expected global erasure and positive density above floor")
    left, right = a.copy(), b.copy()
    touched = set()
    for field in ("N", "c"):
        common = (getattr(a, field) + getattr(b, field)) * .5
        use = arm in PAIRED or arm in (field, "Nc")
        if use:
            touched.add(field)
        for old, new in zip(pair, (left, right)):
            getattr(new, field)[:] = np.where(use, common, getattr(old, field))

    if arm in PAIRED:
        total = a.rho + b.rho
        if arm in ("uv", "null"):
            touched.update(("rho", "C"))
            # Passive cohorts partition the now common density.
            left.rho[:] = right.rho[:] = total * .5
            left.C[:] = right.C[:] = (a.C + b.C) * .5
        for field in ("U", "V"):
            touched.add(field)
            x, y = getattr(a, field), getattr(b, field)
            if arm == "rho":
                # Pair-weighted common concentrations at fixed individual density.
                q = (x + y) / total
                l, r = a.rho * q, b.rho * q
                check("common concentration", l / a.rho, r / b.rho)
            elif arm == "uv":
                # Move half the density gap at the denser site's composition.
                # This attenuates the internal gap, but preserves both paired totals.
                d = (a.rho - b.rho) * .5
                transfer = d * np.where(d > 0., x / a.rho, y / b.rho)
                l, r = x - transfer, y + transfer
                check("attenuated gap", (l-r) / left.rho,
                      (x/a.rho - y/b.rho) * np.minimum(a.rho, b.rho) / left.rho)
            else:
                l = r = (x+y) * .5
            getattr(left, field)[:] = l
            getattr(right, field)[:] = r

    for old, new in zip(pair, (left, right)):
        validate(eng, new)
        same_state(old, replace(new, **{k: getattr(old, k) for k in touched}))
    for k in FIELDS:
        check("pair sum " + k, getattr(left, k) + getattr(right, k), getattr(a, k) + getattr(b, k))
    return left, right
