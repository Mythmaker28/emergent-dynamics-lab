"""Mutation and identity checks for the independent archive reader."""
from decimal import Decimal as D
from io import StringIO
from unittest import TestCase
from unittest.mock import Mock, patch

from research import verify_mr03_patterns as v


class ReaderTests(TestCase):
    def test_signed_orientation_without_stored_scores(self):
        # A single right-column site in LR at 0.3 gives +0.1.
        # A single left-column site in RL at 0.4 subtracts a negative score.
        row = dict(LR=dict(rho=[1]*9, m=[[0,0,D(".3")]+[0]*6, [0]*9]),
                   RL=dict(rho=[1]*9, m=[[D(".4")]+[0]*8, [0]*9]),
                   metrics=dict(patch_rms=[D(".5")/3, 0]))
        self.assertEqual(v.read(row, 0, False, False), D(".7")/3)
        row["LR"], row["RL"] = row["RL"], row["LR"]
        self.assertEqual(v.read(row, 0, False, False), -D(".7")/3)
        with self.assertRaisesRegex(ValueError, "nonzero blank"):
            v.read(row, 0, True, False)
        with self.assertRaisesRegex(ValueError, "nonzero null"):
            v.read(row, 0, False, True)

    def test_reject_centre_change_and_missing_support(self):
        row = v.load_series(73125103, "on")["Nc"][16]
        row["LR"]["m"][0][4] += D(".001")
        with self.assertRaisesRegex(ValueError, "patch RMS"):
            v.read(row, 0, False, False)
        row["LR"]["rho"][4] = D(".0001")
        with self.assertRaisesRegex(ValueError, "support loss"):
            v.read(row, 0, False, False)

    def test_ledger_corruption(self):
        series = v.load_series(73125103, "on")["Nc"]
        terms = series[2]["LR"]["terms"]
        terms["write"][0] += D("1e-8")
        with self.assertRaisesRegex(ValueError, "integrated ledger"):
            v.balance(series, 0, 16)
        del terms["write"]
        with self.assertRaisesRegex(ValueError, "operation inventory"):
            v.balance(series, 0, 16)

    def test_denominator_guard(self):
        self.assertIsNone(v.ratio(D(0), v.TIE))
        self.assertIsNone(v.ratio(D(1), -v.TIE))
        self.assertEqual(v.ratio(v.TIE, -2*v.TIE), D("-.5"))

    def test_wrong_table_rounding(self):
        lines = v.TABLE.read_text().splitlines()
        cells = lines[0].split("&")
        cells[5] = str(D(cells[5])+D(".0001"))
        lines[0] = "&".join(cells)
        with patch.object(v, "TABLE") as table:
            table.read_text.return_value = "\n".join(lines)
            # Intercept just the table, retaining the actual inventory read.
            with self.assertRaisesRegex(ValueError, "table line 1"):
                v.audit()

    def test_incomplete_or_duplicated_csv(self):
        header, first = (v.DATA/"contrasts.csv").read_text().splitlines()[:2]
        records = {(73125101, "on", "fast", 0): dict.fromkeys(v.ARMS, D(0))}
        for rows, reason in (([header], "incomplete"), ([header, first, first], "duplicate")):
            path = Mock()
            path.open.return_value = StringIO("\n".join(rows))
            with self.assertRaisesRegex(ValueError, reason):
                v.verify_csv(path, records)
