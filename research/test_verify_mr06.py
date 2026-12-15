from decimal import Decimal as D

import pytest

from research.verify_mr06 import H6, audit


def edge(value):
    return [[D(0), D(0), value]*3, [D(0), D(0), value]*3]


def fixture():
    data = {}
    for history in H6:
        data[history] = {}
        for mode in ("on", "off"):
            data[history][mode] = []
            for lag in range(17):
                value = D(0) if mode == "off" or lag == 0 else D(".1")
                data[history][mode].append({
                    "global": {"occupied": 9, "m": edge(value)},
                    "intact": {"occupied": 9, "m": edge(D(".2"))},
                })
    return data


def test_reader_rejects_support_loss(monkeypatch):
    data = fixture()
    data[H6[1]]["on"][4]["intact"]["occupied"] = 8
    with pytest.raises(ValueError, match="support"):
        audit(data, 1)


def test_reader_rejects_hidden_blank(monkeypatch):
    data = fixture()
    data[H6[2]]["off"][9]["global"]["m"][1][4] = D("1e-30")
    with pytest.raises(ValueError, match="blank"):
        audit(data, 1)


def test_reader_rejects_bad_shape(monkeypatch):
    data = fixture()
    data[H6[0]]["on"][7]["global"]["m"][0].pop()
    with pytest.raises(ValueError, match="shape"):
        audit(data, 1)
