"""Constructed examples for the MR04 reader. No simulation or frozen observations."""
from decimal import Decimal as D
from unittest import TestCase

from research.verify_mr04 import audit, endpoints


def edge(x):
    return [D(0), D(0), D(x)] * 3


def fixture():
    data = {}
    for mode in ("on", "off"):
        data[mode] = {}
        for h in ("LR", "RL"):
            rows = []
            for t in range(17):
                sign = 1 if h == "LR" else -1
                intact = D("0.5") if not t else D("0.301" if mode == "on" else "0.1")
                glob = D("0.2") if mode == "on" and t else D(0)
                rows.append({a: dict(occupied=9, m=[edge(sign*x), edge(-sign*x)])
                             for a,x in (("intact", intact), ("global", glob))})
            data[mode][h] = rows
    return data


class ReaderTests(TestCase):
    def test_signed_pair_and_inclusive_boundary(self):
        a,b = audit(fixture(), 1)
        self.assertEqual(a["I"], D(".002"))
        self.assertEqual(b["I"], -D(".002"))
        self.assertEqual(a["q"], D(".01"))
        self.assertTrue(a["q_le_1pct"])
        self.assertEqual(b["global_on_over_pre"], D(".4"))

    def test_center_invisible_to_contrast(self):
        d = fixture()
        d["on"]["LR"][16]["intact"]["m"][0][4] += D(".4")
        a,_ = audit(d, 1)
        self.assertTrue(a["q_le_1pct"])
        self.assertGreater(a["q_rms"], 1)

    def test_smallest_absolute_scale_and_nonzero_global_off_sign(self):
        a = endpoints(edge("-.1"), edge(".1"), edge("-.2"), edge(".3"), edge("-.01"))
        self.assertEqual(a["q"], D(".05"))
        self.assertEqual(a["I"], D("-.01"))
        self.assertFalse(a["q_le_1pct"])
        self.assertEqual(a["global_on_over_pre"], -3)

    def test_guard_zero_denominators(self):
        a = endpoints(*[edge(0) for _ in range(5)])
        for k in ("q", "q_rms", "q_le_1pct", "global_on_over_pre"):
            self.assertIsNone(a[k])

    def test_support_loss_at_earlier_step(self):
        d = fixture()
        d["on"]["RL"][3]["intact"]["occupied"] = 8
        with self.assertRaisesRegex(ValueError, "support loss"):
            audit(d, 1)

    def test_nonzero_global_off_fails_even_for_center(self):
        d = fixture()
        d["off"]["LR"][8]["global"]["m"][1][4] = D("1e-25")
        with self.assertRaisesRegex(ValueError, "nonzero blank"):
            audit(d, 1)
