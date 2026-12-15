"""Post hoc MR01 accounting of the direct writer on undisturbed archived paths."""
import argparse
import csv
import gzip
import io
import json
from pathlib import Path
import zipfile

import numpy as np

from research.mr00.ledger import check
from research.mr00.pilot import sha
from research.mr00.source import cc
from research.mr01.pilot import RAW, HERE

DATA = HERE.parents[1] / "results/memory-restoration-01/paired-01"


def secant(a, b):
    # (tanh(a)-tanh(b))/(a-b), including the derivative at coincident endpoints.
    d = a - b
    sinhc = np.divide(np.sinh(d), d, out=np.ones_like(d), where=d != 0)
    return sinhc / (np.cosh(a) * np.cosh(b))


def rows(archive):
    mp, dt = cc.MEM_INTACT, cc.C.SPEC.dt
    if not mp.k_exp == mp.k_up == 1.:
        raise ValueError("the cancellation is specific to these coefficients")
    for path in sorted(DATA.glob("73*.json")):
        result = json.loads(path.read_bytes())
        coords = np.array(result["coords"]).T
        y, x = coords
        obs = json.loads(gzip.decompress((DATA/f"{path.stem}-on.json.gz").read_bytes()))
        for arm in ("global", "local"):
            for t in range(1, 17):
                values = []
                for h in ("LR", "RL"):
                    def snapshot(i):
                        buf = archive.read(f"{path.stem}/on/{h}/{arm}/{i:03}.npz")
                        if sha(buf) != obs[h][i][arm]["npz"]:
                            raise ValueError("raw file checksum")
                        return np.load(io.BytesIO(buf), allow_pickle=False)
                    with snapshot(t-1) as before, snapshot(t) as after:
                        live = after["rho"] > 1e-4
                        if not live[y, x].all():
                            raise ValueError("support changed")
                        g = after["uptake"]
                        avg = float(g[live].mean())
                        n, c = before["N"][y, x], before["c"][y, x]
                        check("cancellation", n - c - avg,
                              n - g[y, x] - c + (g[y, x] - avg))
                        values.append(np.stack([n, -c, np.full_like(n, -avg)]))
                a, b = values
                za, zb = a.sum(axis=0), b.sum(axis=0)
                changes = dt * mp.eta_w * secant(za, zb) * (a-b)
                check("cell writer", changes.sum(axis=0),
                      dt * mp.eta_w * (np.tanh(za) - np.tanh(zb)))
                terms = changes[:, 2::3].mean(axis=1) - changes[:, ::3].mean(axis=1)
                pair = [np.array(obs[h][t][arm]["terms"]["write"]) for h in ("LR","RL")]
                check("observed signed writing", np.repeat(terms.sum(), 2), pair[0]-pair[1])
                yield dict(seed=int(path.stem), arm=arm, step=t, N=terms[0], c=terms[1],
                           mean_uptake=terms[2], write=pair[0][0]-pair[1][0])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help=RAW)
    args = parser.parse_args()
    with zipfile.ZipFile(args.archive) as z:
        records = list(rows(z))
    with (DATA/"write_sources.csv").open("w", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=records[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)
    print(len(records), "verified writer contrasts")
