"""Constructed history maps for the independent MR05 reader."""
from decimal import Decimal as D
from unittest import TestCase

from research.verify_mr05 import audit, effects, score


def fixture():
    data = {}
    for h, x in {"LRLR": ".5", "LRRL": ".3", "RLLR": ".1", "RLRL": ".2"}.items():
        data[h] = {}
        for mode in ("on", "off"):
            rows = []
            for t in range(17):
                v = D(x) if mode == "on" and t == 16 else D(0)
                rows.append(dict(intact=dict(occupied=9, m=[[0]*9, [0]*9]),
                                 **{"global": dict(occupied=9, m=[[0,0,v]*3, [v,0,0]*3])}))
            data[h][mode] = rows
    return data


class ReaderTests(TestCase):
    def test_channel_orientation_and_factorial(self):
        a,b = audit(fixture(), 100)
        self.assertEqual((a["E1"], a["E2"], a["E"], a["L"], a["J"], a["E_over_L"]),
                         (D(".4"),D(".1"),D(".25"),D(".05"),D(".3"),5))
        self.assertEqual(b["E"], D("-.25"))
        self.assertEqual(b["E_over_L"], 5)

    def test_spatial_weights(self):
        self.assertEqual(score([0,1,D(".9"), 0,-1,0, D(".3"),1,0]), D(".2"))

    def test_cancellation_and_no_late_difference(self):
        r = effects(dict(LRLR=1, LRRL=-1, RLLR=-1, RLRL=1))
        self.assertEqual((r["E"], r["L"], r["J"]), (0,0,4))
        self.assertIsNone(r["E_over_L"])

    def test_loss_before_endpoint(self):
        d = fixture()
        d["LRRL"]["off"][2]["intact"]["occupied"] = 8
        with self.assertRaisesRegex(ValueError, "support loss"):
            audit(d, 1)

    def test_exact_blank_controls(self):
        for mode,t in (("on",0), ("off",10)):
            d = fixture()
            d["RLRL"][mode][t]["global"]["m"][1][4] = D("1e-30")
            with self.assertRaisesRegex(ValueError, "nonzero blank"):
                audit(d, 1)

    def test_lost_frame(self):
        d = fixture()
        d["RLLR"]["off"].pop()
        with self.assertRaisesRegex(ValueError, "horizon"):
            audit(d, 1)
