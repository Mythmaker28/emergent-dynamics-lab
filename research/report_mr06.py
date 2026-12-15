"""Verify every MR06 row and endpoint against an independent Decimal reader."""
import csv
import gzip
import json

from research.mr00.pilot import sha
from research.mr06.holdout import HERE, REFERENCE, WORLDS, rows
from research.verify_mr06 import audit


def require(ok, label):
    if not ok:
        raise ValueError(label)


def near(value, reference):
    if reference is None:
        return value is None
    return abs(float(value)-float(reference)) <= 1e-12+1e-10*abs(float(reference))


def report(path=REFERENCE):
    inventory = json.loads((path/"inventory.json").read_bytes())
    require(set(inventory) == set(map(str, WORLDS)), "inventory")
    require(sha((HERE/"manifest.json").read_bytes()) ==
            json.loads((path/"timing.json").read_bytes())["plan_sha256"], "manifest")
    for seed in WORLDS:
        raw = gzip.decompress((path/f"{seed}.json.gz").read_bytes())
        item = inventory[str(seed)]
        require(item["status"] == "complete" and item["payload_sha256"] == sha(raw), "payload")
        data = json.loads(raw)
        expected = list(rows(seed, data, 16, json.loads((HERE/"manifest.json").read_bytes())["fits"]))
        with (path/f"{seed}.csv").open() as stream:
            actual = list(csv.DictReader(stream))
        require(len(actual) == len(expected) == 272, "rows")
        for observed, reference in zip(actual, expected, strict=True):
            require(observed.keys() == reference.keys(), "columns")
            for key, value in reference.items():
                require(near(observed[key], value) if isinstance(value, float) else
                        observed[key] == ("" if value is None else str(value)), key)
        decimal = audit(json.loads(raw, parse_float=__import__("decimal").Decimal), seed)
        endpoint = [r for r in expected if r["lag"] == 16 and
                    r["mode"] == "on" and r["arm"] == "global"]
        for a, b in zip(decimal, endpoint, strict=True):
            for key in ("observed", "predicted", "relative_error"):
                require(near(a[key], b[key]), "decimal "+key)
            require(a["sign_pass"] == b["sign_pass"] and
                    a["accuracy_pass"] == b["accuracy_pass"], "decimal verdict")
        require(item["support"] and item["endpoints"] == [
            {k: r[k] for k in ("channel", "pair", "sign_pass", "accuracy_pass")}
            for r in endpoint], "stored verdict")
        yield from endpoint


if __name__ == "__main__":
    data = list(report())
    print("seed channel pair observed predicted relative_error_pct sign accuracy")
    for row in data:
        print(row["seed"], row["channel"], row["pair"],
              round(row["observed"]*1e6, 6), round(row["predicted"]*1e6, 6),
              round(row["relative_error"]*100, 6), row["sign_pass"], row["accuracy_pass"])
