import numpy as np
import pytest

from .interaction import readout, rows, run, ORDER


def patterns(values):
    out = np.zeros((4, 9))
    out[:, 2::3] = np.asarray(values)[:, None]
    return out


@pytest.mark.parametrize("residual, expected", [(0, True), (1, True), (-1, True), (-2, False)])
def test_compensation(residual, expected):
    v = readout(patterns([residual, -100, 100, 0]), True)
    assert v["within_limit"] is expected
    assert v["q"] == abs(residual)/100


def test_centre_cannot_be_seen_in_contrast():
    p = patterns([3, 1, 2, 0])
    p[0, 4] = 3
    r = readout(p, True)
    assert r["q"] == 0 and r["rms"] == 1
    assert r["q_rms"] == pytest.approx(3**.5)


def test_smaller_scale_and_tie():
    assert readout(patterns([103, 2, 100, 0]), True)["q"] == .5
    assert readout(patterns([1, 0, 1, 0]), True)["within_limit"] is None


def test_loss_persists_and_zero_is_checked_per_history():
    data = {m: {h: [{}, {}] for h in ("LR", "RL")} for m in ("on", "off")}
    for (m, arm), pat in zip(ORDER, patterns([3, 1, 2, 0])):
        for h in ("LR", "RL"):
            for t in (0, 1):
                p = pat if h == "LR" else np.zeros(9)
                data[m][h][t][arm] = dict(m=[p, p], occupied=9)
    data["on"]["LR"][0]["global"]["occupied"] = 8
    assert all(v["within_limit"] is None for v in rows(1, data, 1))
    for h in ("LR", "RL"):
        data["off"][h][1]["global"]["m"][0][4] = .125
    with pytest.raises(ValueError, match="global off"):
        list(rows(1, data, 1))


def test_no_overwrite(tmp_path):
    with pytest.raises(FileExistsError):
        run(tmp_path, True)
