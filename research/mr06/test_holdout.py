from math import isclose

import pytest

from .holdout import HISTORIES, prediction, run, schedule


def test_schedules_are_balanced_and_have_declared_common_tails():
    for history in HISTORIES:
        seq = schedule(history)
        assert len(seq) == 60
        assert sum(x[0] for x in seq) == pytest.approx(.78)
        assert sum(x[1] for x in seq) == pytest.approx(.78)
    a, b, d = HISTORIES
    assert schedule(a)[24:] == schedule(b)[24:]
    assert schedule(b)[16:] == schedule(d)[16:]
    assert schedule(a)[-12:] == schedule(d)[-12:]


def response(history, rate, scale):
    state = 0.
    for side in history:
        state = rate*state + (1 if side == "R" else -1)
    return state*scale


def test_prediction_is_forward_model_not_reused_summary():
    late = 4.
    rates = (.25, .75)
    early = late*(rates[0]**2+rates[1]**2)/2
    baseline = late*((1+rates[0])**2+(1+rates[1])**2)/2
    p = prediction(early, late, baseline)
    assert p["rates"] == pytest.approx(rates)
    scale = [late/(4*(1-r)) for r in rates]
    values = {h: sum(response(h, r, s) for r, s in zip(rates, scale, strict=True))
              for h in HISTORIES}
    assert p["middle"] == pytest.approx(values["LLRRLR"]-values["LRLRLR"])
    assert p["early"] == pytest.approx(values["LRLRLR"]-values["RLLRLR"])


def test_prediction_rejects_nonpositive_late_response():
    with pytest.raises(ValueError, match="late"):
        prediction(.1, 0., 1.)


def test_no_overwrite(tmp_path):
    with pytest.raises(FileExistsError):
        run(tmp_path, True)
