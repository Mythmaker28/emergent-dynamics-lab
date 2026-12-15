"""X2 · independent recomputation of the frozen MR04 endpoint from raw 3x3 patches (Claude).

Does not import research/mr04 or research/mr0*. Reads results/memory-restoration-04/<seed>.json.gz
(format [mode][LR|RL][t][intact|global]["m"] = 2 x 9 concentrations), takes the window coordinates
from the MR03 world summary (same fixed peak-centred window, declared in the MR04 manifest), and computes

  D(arm, mode, t, k) = readout(LR) - readout(RL)
  I = intact_on - intact_off - global_on + global_off
  q = |I| / min(|intact_off|, |global_on|)   at t = 16, frozen pass if q <= 0.01 in all 8 cases.

Also checks that MR04 global paths equal the MR03 'base' arm patches at every step (same erased paths).
Usage from the repository root (data commit):  python research/xcheck/x2_mr04.py
"""
import gzip
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from x2_mr03 import columns, readout

R4 = Path("results/memory-restoration-04/paired-01")
R3 = Path("results/memory-restoration-03/paired-01")
SEEDS = (73125103, 73125104, 73125105, 73125106)
U = 1e6


def main():
    rep = {"cases": [], "global_equals_mr03_base": True, "support_all_9": True}
    for seed in SEEDS:
        cols = columns(json.loads((R3 / f"{seed}.json").read_text())["coords"])
        d = json.loads(gzip.decompress((R4 / f"{seed}.json.gz").read_bytes()))
        m3 = json.loads(gzip.decompress((R3 / f"{seed}-on.json.gz").read_bytes()))
        for t in range(17):
            for h in ("LR", "RL"):
                if d["on"][h][t]["global"]["m"] != m3["base"][t][h]["m"]:
                    rep["global_equals_mr03_base"] = False
                for mode in ("on", "off"):
                    for arm in ("intact", "global"):
                        occ = d[mode][h][t][arm].get("occupied", 9)
                        rep["support_all_9"] &= occ == 9

        def D(mode, arm, t, k):
            return readout(d[mode]["LR"][t][arm]["m"][k], cols) - readout(d[mode]["RL"][t][arm]["m"][k], cols)

        for k, ch in enumerate(("fast", "slow")):
            series = []
            for t in range(17):
                io, ix, go, gx = D("on", "intact", t, k), D("off", "intact", t, k), D("on", "global", t, k), D("off", "global", t, k)
                I = io - ix - go + gx
                den = min(abs(ix), abs(go))
                series.append(dict(t=t, I=I, q=abs(I) / den if den > 1e-12 else None))
            io, ix, go, gx = (D(*a, 16, k) for a in (("on", "intact"), ("off", "intact"), ("on", "global"), ("off", "global")))
            pre = D("on", "intact", 0, k)
            rep["cases"].append(dict(seed=seed, channel=ch, pre=pre * U, intact_on=io * U, intact_off=ix * U,
                                     global_on=go * U, global_off=gx * U, I=series[16]["I"] * U, q=series[16]["q"],
                                     pass_frozen=series[16]["q"] is not None and series[16]["q"] <= 0.01,
                                     q_max_t1_16=max(s["q"] for s in series[1:] if s["q"] is not None),
                                     I_sign_t16=(series[16]["I"] > 0) - (series[16]["I"] < 0)))
    rep["all_pass"] = all(c["pass_frozen"] for c in rep["cases"])
    rep["q_range_t16"] = [min(c["q"] for c in rep["cases"]), max(c["q"] for c in rep["cases"])]
    print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
