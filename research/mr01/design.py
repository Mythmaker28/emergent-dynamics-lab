"""MR01. Controlled schedule differences, one-shot interventions, no modified step."""
import numpy as np

from research.mr00.source import cc
from research.mr00.checkpoint import FIELDS, validate
from research.mr00.comparison import intervene, same_state
from research.mr00.ledger import check

DOSE = .03
PHASE, COMMON, REST = 16, 4, 8
HORIZON = 16
ARMS = ("intact", "sham", "local", "global", "cross")
LABELS = ("LR", "RL")


def coordinates(state):
    """Row-major 3x3 offsets *relative* to the peak, including toroidal seams."""
    y, x = np.unravel_index(state.rho.argmax(), state.rho.shape)
    dy, dx = np.mgrid[-1:2, -1:2]
    return (y + dy.ravel()) % state.rho.shape[0], (x + dx.ravel()) % state.rho.shape[1]


def signal(values):
    """Frozen reader. Input contains only the nine values per channel."""
    if values.shape != (2, 9) or not np.isfinite(values).all():
        raise ValueError("two finite nine-cell patches required")
    return (values[:, 2::3] - values[:, ::3]).mean(axis=1)


def schedule(label):
    if label not in LABELS:
        raise ValueError("unknown drive")
    first = (DOSE, 0.) if label == "LR" else (0., DOSE)
    return ([first] * PHASE + [first[::-1]] * PHASE
            + [(DOSE/2, DOSE/2)] * COMMON + [(0., 0.)] * REST)


def drive(base, label, coords):
    """Common last bilateral pulse and washout. The imposed dose is not uptake."""
    s = base.copy()
    engine = cc.build(cc.MEM_INTACT)
    y, x = coords
    for left, right in schedule(label):
        s.N[y[::3], x[::3]] += left
        s.N[y[2::3], x[2::3]] += right
        s = engine.step(s)
        validate(engine, s)
    return s


def external(background, donor, cells):
    """Artificial sufficiency control, holding all non-memory fields fixed.

    Preserve donor concentrations outside R on recipient density. Never use
    density floors or silently project concentrations in this intervention.
    """
    if background.step != donor.step or cells.dtype != bool or cells.shape != donor.rho.shape:
        raise ValueError("unmatched clocks or mask")
    if min(background.rho.min(), donor.rho.min()) <= 1e-12:
        raise ValueError("floor: concentration transfer unavailable")
    s = background.copy()
    s.Mf[:, ~cells] = donor.mem()[:, ~cells] * background.rho[~cells]
    s.Mf[:, cells] = 0.
    validate(cc.build(cc.MEM_INTACT), s)
    check("exterior concentration", s.mem()[:, ~cells], donor.mem()[:, ~cells])
    if np.any(s.Mf[:, cells]):
        raise ValueError("leak into erased region")
    for k in set(FIELDS) - {"Mf"}:
        if getattr(s, k).tobytes() != getattr(background, k).tobytes():
            raise ValueError("recipient changed")
    return s


def branches(s, other, cells):
    local = intervene(s, cells, 1)
    # Canonical positive zero prevents a sign bit from carrying the schedule.
    local.Mf[:, cells] = 0.
    blank = s.copy()
    blank.Mf.fill(0.)
    arms = dict(intact=s, sham=intervene(s, cells, 0), local=local,
                cross=external(s, other, cells))
    arms["global"] = blank
    same_state(arms["intact"], arms["sham"])
    check("self projection", external(s, s, cells).Mf, local.Mf)
    for k, v in arms.items():
        if k not in ("intact", "sham") and np.any(v.Mf[:, cells]):
            raise ValueError("nonzero intervention")
    return arms


def split(aa, ab, ba, bb):
    """Rows are physical backgrounds, columns are exterior concentration donors."""
    donor_a, donor_b = aa - ab, ba - bb
    bg_a, bg_b = aa - ba, ab - bb
    d = .5 * (donor_a + donor_b)
    b = .5 * (bg_a + bg_b)
    check("diagonal identity", d + b, aa - bb)
    return dict(local=aa-bb, donor=d, background=b, donor_LR=donor_a, donor_RL=donor_b,
                background_LR=bg_a, background_RL=bg_b, interaction=donor_a-donor_b)


def contrasts(scores, k):
    """Join labels only after signal() was applied to every patch."""
    def pair(arm):
        return [float(scores[label][arm][k]) for label in LABELS]
    aa, bb = pair("local")
    ab, ba = pair("cross")
    values = split(aa, ab, ba, bb)
    for name in ("global", "intact"):
        left, right = pair(name)
        values[name] = left - right
    values["local_minus_global"] = values["local"] - values["global"]
    return values
