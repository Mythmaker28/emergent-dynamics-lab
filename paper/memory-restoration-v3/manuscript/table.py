"""Generate Table MR03 directly from the signed concentration differences."""
import csv
from pathlib import Path

here = Path(__file__).resolve().parent
reader = csv.DictReader((here.parents[2]/"results/memory-restoration-03/paired-01/contrasts.csv").read_text().splitlines())
rows = [r for r in reader if r["mode"] == "on" and r["t"]=="16"]
if len(rows)!=12 or any(row["support_ok"]!="True" for row in rows):
    raise ValueError("table assumes the completed supported inventory")
with (here/"values.tex").open("w") as f:
    for i, row in enumerate(rows):
        if i==4:
            print(r"\midrule", file=f)
        cells = [row['seed'][-3:] if i%2==0 else '', row['channel']]
        for k, digits in zip(('base','N','c','Nc','rho','uv'), (2,3,2,4,4,5)):
            cells.append(f"{float(row[k])*1e6:.{digits}f}")
        print(" & ".join(cells) + r" \\", file=f)
