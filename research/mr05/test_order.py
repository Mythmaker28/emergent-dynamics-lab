from math import isclose

import pytest

from research.mr01.design import schedule as previous
from .order import HISTORIES, contrasts, run, schedule


def test_equal_doses_both_sides_and_exact_tails():
    for h in HISTORIES:
        seq = schedule(h)
        assert len(seq) == 44
        assert seq[32:] == previous("LR")[32:]
        assert sorted(seq) == sorted(previous("LR"))
        for side in (0, 1):
            assert isclose(sum(x[side] for x in seq), .54)
    a, b, c, d = map(schedule, HISTORIES)
    assert a[:16] == b[:16] != c[:16] == d[:16]
    assert a[16:] == c[16:] != b[16:] == d[16:]
    assert a[15] != c[15] and b[15] != d[15]


def test_last_side_only_and_no_support():
    r = contrasts([3, -3, 3, -3], 6)
    assert r["E"] == 0 and not r["prefix_pass"] and r["geometric_pass"] is None
    assert contrasts([3, -1, 1, -3], 9, False)["prefix_pass"] is None


def read(history, weights):
    return sum((1 if h == "R" else -1)*w for h, w in zip(history, weights, strict=True))


@pytest.mark.parametrize("decay", [.18, .5, .82])
def test_exponential_recency_remembers_prefix(decay):
    def response(history):
        acc = 0.
        for h in history:
            acc = acc*decay + (1 if h == "R" else -1)
        return acc
    r = contrasts([response(h) for h in HISTORIES], response("LLRR")-response("RRLL"))
    assert r["prefix_pass"] and r["geometric_pass"]
    assert abs(r["J"]) < 1e-14 and r["relative_error"] < 1e-13


def test_non_geometric_linear_memory_can_fail_without_interaction():
    weights = [1, 2, 8, 11]
    r = contrasts([read(h, weights) for h in HISTORIES], 2*read("LLRR", weights))
    assert r["prefix_pass"] and not r["geometric_pass"] and r["J"] == 0


def test_prefix_cannot_pass_by_averaging_opposite_effects():
    r = contrasts([7, -4, 3, -3], None)
    assert r["E"] > 0 and r["E2"] < 0 and not r["prefix_pass"]


def test_no_overwrite(tmp_path):
    with pytest.raises(FileExistsError):
        run(tmp_path, True)
