"""X2 · independent recomputation of MR05 and of the frozen MR06 hold-out test (Claude).

No import of research/mr05, research/mr06 or research/mr0*. From raw 3x3 patches:

MR05: S(h) = right-column mean minus left-column mean of history h, global erasure, writing on, +16.
  a,b,c,d = S(LRLR), S(LRRL), S(RLLR), S(RLRL); E1=a-c, E2=b-d, E=(E1+E2)/2, L=((a-b)+(c-d))/2, J=E1-E2.
  B = MR03 'base' arm (LR minus RL, i.e. LLRR minus RRLL) at +16.
  One-rate check: B_hat = L(1+sqrt(E/L))^2.  Two-rate fit: v=E/L, u=(B/L-1-v)/2, r = u +- sqrt(v-u^2).
MR06: middle = S(LLRRLR)-S(LRLRLR), early = S(LRLRLR)-S(RLLRLR), predicted L(r1^3+r2^3)/2 and L(r1^4+r2^4)/2.
  Frozen pass per case: sign positive AND |obs-pred|/|pred| <= 1 %.  Also compares the rates/predictions
  stored in research/mr06/manifest.json (read only as reference values) with this recomputation.

Usage from the repository root:  python research/xcheck/x2_mr05_mr06.py
"""
import gzip
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from x2_mr03 import columns, readout

R3 = Path("results/memory-restoration-03/paired-01")
R5 = Path("results/memory-restoration-05/paired-01")
R6 = Path("results/memory-restoration-06/paired-01")
SEEDS = range(73125101, 73125107)
U = 1e6


def gz(p):
    return json.loads(gzip.decompress(p.read_bytes()))


def main():
    man6 = json.loads(Path("research/mr06/manifest.json").read_text())
    rep = {"mr05": [], "mr06": [], "support_all_9": True, "erased_off_zero": True}
    for seed in SEEDS:
        cols = columns(json.loads((R3 / f"{seed}.json").read_text())["coords"])
        d5, d6, d3 = gz(R5 / f"{seed}.json.gz"), gz(R6 / f"{seed}.json.gz"), gz(R3 / f"{seed}-on.json.gz")
        for d in (d5, d6):
            for h in d:
                for t in range(17):
                    for mode in ("on", "off"):
                        for arm in ("global", "intact"):
                            rep["support_all_9"] &= d[h][mode][t][arm]["occupied"] == 9
                    rep["erased_off_zero"] &= all(v == 0.0 for ch in d[h]["off"][t]["global"]["m"] for v in ch)

        def S(d, h, k, t=16):
            return readout(d[h]["on"][t]["global"]["m"][k], cols)

        for k, ch in enumerate(("fast", "slow")):
            a, b, c, dd = (S(d5, h, k) for h in ("LRLR", "LRRL", "RLLR", "RLRL"))
            E1, E2 = a - c, b - dd
            E, L, J = (E1 + E2) / 2, ((a - b) + (c - dd)) / 2, E1 - E2
            B = readout(d3["base"][16]["LR"]["m"][k], cols) - readout(d3["base"][16]["RL"]["m"][k], cols)
            v = E / L
            Bhat1 = L * (1 + math.sqrt(v)) ** 2
            u = (B / L - 1 - v) / 2
            disc = v - u * u
            r1, r2 = (u - math.sqrt(disc), u + math.sqrt(disc)) if disc >= 0 else (None, None)
            rep["mr05"].append(dict(seed=seed, ch=ch, E1=E1 * U, E2=E2 * U, E=E * U, L=L * U, J=J * U, B=B * U,
                                    E_over_L=v, onerate_relerr=(Bhat1 - B) / B, r1=r1, r2=r2,
                                    pred_E_lt_L=E1 > 1e-12 and E2 > 1e-12 and E < L))
            pm = L * (r1 ** 3 + r2 ** 3) / 2
            pe = L * (r1 ** 4 + r2 ** 4) / 2
            fz = man6["fits"][f"{seed}/{k}"]
            om = S(d6, "LLRRLR", k) - S(d6, "LRLRLR", k)
            oe = S(d6, "LRLRLR", k) - S(d6, "RLLRLR", k)
            for name, obs, pred, frozen in (("middle", om, pm, fz["middle"]), ("early", oe, pe, fz["early"])):
                rel = (obs - pred) / abs(pred)
                rep["mr06"].append(dict(seed=seed, ch=ch, pair=name, obs=obs * U, pred_recomputed=pred * U,
                                        pred_frozen=frozen * U, frozen_vs_recomputed_rel=(frozen - pred) / abs(pred),
                                        rates_frozen=fz["rates"], rates_recomputed=[r1, r2],
                                        signed_relerr_pct=100 * rel, pass_frozen=obs > 0 and abs(rel) <= 0.01))
    m5, m6 = rep["mr05"], rep["mr06"]
    rep["summary"] = dict(
        mr05_order_prediction_pass=sum(x["pred_E_lt_L"] for x in m5),
        mr05_onerate_relerr_pct=[100 * min(x["onerate_relerr"] for x in m5), 100 * max(x["onerate_relerr"] for x in m5)],
        mr05_E_over_L_pct={c: [100 * min(x["E_over_L"] for x in m5 if x["ch"] == c), 100 * max(x["E_over_L"] for x in m5 if x["ch"] == c)] for c in ("fast", "slow")},
        mr05_absJ=[min(abs(x["J"]) for x in m5), max(abs(x["J"]) for x in m5)],
        rates=[min(x["r1"] for x in m5), max(x["r1"] for x in m5), min(x["r2"] for x in m5), max(x["r2"] for x in m5)],
        mr06_sign_positive=sum(x["obs"] > 0 for x in m6),
        mr06_pass=sum(x["pass_frozen"] for x in m6), mr06_cases=len(m6),
        mr06_relerr_pct={p: [min(x["signed_relerr_pct"] for x in m6 if x["pair"] == p), max(x["signed_relerr_pct"] for x in m6 if x["pair"] == p)] for p in ("middle", "early")},
        mr06_abs_relerr_pct={p: [min(abs(x["signed_relerr_pct"]) for x in m6 if x["pair"] == p), max(abs(x["signed_relerr_pct"]) for x in m6 if x["pair"] == p)] for p in ("middle", "early")},
        frozen_predictions_match_recomputation_max_rel=max(abs(x["frozen_vs_recomputed_rel"]) for x in m6),
    )
    print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
