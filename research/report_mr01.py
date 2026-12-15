"""Recompute signed margins from raw 3x3 patterns, without the MR01 signal function."""
import csv
import gzip
import json
from pathlib import Path
import numpy as np

DATA = Path(__file__).resolve().parents[1] / "results/memory-restoration-01/paired-01"


def measurements():
    for path in sorted(DATA.glob("73*.json")):
        result = json.loads(path.read_bytes())
        for mode, stats in result["modes"].items():
            data = json.loads(gzip.decompress((DATA / f"{path.stem}-{mode}.json.gz").read_bytes()))
            for t in range(17):
                for k in (0, 1):
                    def read(h, arm):
                        row = data[h][t][arm]
                        m = np.array(row["m"][k]).reshape(3, 3)
                        score = float(m[:, 2].mean() - m[:, 0].mean())
                        np.testing.assert_allclose(score, row["score"][k], rtol=1e-10, atol=1e-12)
                        return score
                    aa, ab = read("LR", "local"), read("LR", "cross")
                    ba, bb = read("RL", "cross"), read("RL", "local")
                    intact = read("LR", "intact") - read("RL", "intact")
                    blank = read("LR", "global") - read("RL", "global")
                    d = (aa + ba - ab - bb)/2
                    b = (aa + ab - ba - bb)/2
                    measures = dict(intact=intact, local=aa-bb, donor=d, background=b,
                                    donor_LR=aa-ab, donor_RL=ba-bb,
                                    interaction=aa-ab-ba+bb, local_minus_global=aa-bb-blank)
                    measures["global"] = blank
                    if t == 16:
                        for name, value in measures.items():
                            np.testing.assert_allclose(value, stats["final"][k][name],
                                                       rtol=1e-10, atol=1e-12)
                    yield dict(seed=result["seed"], writing=mode, step=t, channel=k+1,
                               support_losses=len(stats["support_losses"]),
                               pre=stats["pre"][k], aa=aa, ab=ab, ba=ba, bb=bb, **measures)


if __name__ == "__main__":
    rows = list(measurements())
    with (DATA / "contrasts.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(len(rows), "verified rows")
