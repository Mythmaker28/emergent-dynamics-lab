"""Attractant accounting in the pinned C1c model for paired histories."""
import numpy as np

from research.mr00.ledger import check
from research.mr00.source import cc


def _lap(field):
    """Four neighbours on the torus, independently of the native roll helper."""
    v = np.pad(field, 1, mode="wrap")
    return ((v[:-2, 1:-1] - field) + (v[2:, 1:-1] - field)
            + (v[1:-1, :-2] - field) + (v[1:-1, 2:] - field))


def c_budget(before, after, spec):
    """Validate each update and return the sitewise LR minus RL residual.

    C1c production combines the *entering* density with the *final* memory.
    The two MR03 writing modes share the same feedback coefficient. Native
    dead sites carry zero final memory and therefore zero modulation.
    """
    if len(before) != 2 or len(after) != 2 or before[0].step != before[1].step:
        raise ValueError("unmatched attractant histories")
    production = []
    for x, y in zip(before, after):
        if y.step != x.step + 1:
            raise ValueError("attractant clock")
        difference = np.divide(y.Mf[0] - y.Mf[1], y.rho,
                               where=y.rho > 1e-4, out=np.zeros_like(y.rho))
        source = spec.s * x.rho * (1. + cc.MEM_INTACT.lam_minus * np.tanh(difference))
        production.append(source)
        pred = x.c + spec.dt * (source - spec.delta * x.c + spec.D_c * _lap(x.c))
        check("attractant update", pred, y.c)

    left, right = before
    dc = left.c - right.c
    measured = after[0].c - after[1].c
    predicted = ((1. - spec.dt * spec.delta) * dc + spec.dt * spec.D_c * _lap(dc)
                 + spec.dt * (production[0] - production[1]))
    if (not dc.any() and not left.Mf.any() and not right.Mf.any()):
        # With both channels blank entering, the first two outputs coincide.
        # This stronger identity needs neither uptake nor the observed memory.
        check("density to attractant", spec.dt * spec.s * (left.rho - right.rho), measured)
    return check("paired attractant", predicted, measured)
