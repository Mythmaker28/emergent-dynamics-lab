"""Build the standalone review archive after compiling the paper. No publication."""
from pathlib import Path
import hashlib
import json
import sys
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PAPER = ROOT / "paper/causal-persistence-ownership-01"


def files():
    yield HERE / "RELEASE.md"
    yield HERE / "references.bib"
    for p in sorted((HERE/"figures").glob("*.png")):
        yield p
    for name in ("main.tex", "paired.tex", "table.py", "values.tex"):
        yield HERE / "manuscript" / name
    yield HERE / "package.py"
    yield ROOT / "docs/experiments/MEMORY_RESTORATION_00_PROTOCOL.md"
    yield PAPER / "INPUT_MANIFEST.json"
    yield PAPER / "SUPPLEMENT.md"
    for rec in json.loads((PAPER/"INPUT_MANIFEST.json").read_bytes())["files"]:
        src = rec["source_path"]
        if src.startswith("edlab/") or src == "experiments/individuation/causal_confirm.py":
            p = PAPER / rec["path"]
            if hashlib.sha256(p.read_bytes()).hexdigest() != rec["sha256"]:
                raise ValueError(p)
            yield p
    for part in ("mr00", "mr01", "mr02", "mr03"):
        for p in sorted((ROOT/"research"/part).iterdir()):
            if p.suffix in (".py", ".md", ".json"):
                yield p
        for p in sorted((ROOT / ("results/memory-restoration-"+part[-2:])).rglob("*")):
            if p.is_file() and p.suffix in (".gz", ".md", ".png", ".json", ".csv"):
                yield p
    for p in sorted((ROOT/"research").glob("*.py")):
        if "mr0" in p.name:
            yield p


def build(path):
    entries = {p.relative_to(ROOT).as_posix():p.read_bytes() for p in files()}
    entries["README.md"] = (HERE / "RELEASE.md").read_bytes()
    entries["Lepesteur-V3-review.pdf"] = (HERE / "manuscript/main.pdf").read_bytes()
    entries["SHA256SUMS"] = "".join(hashlib.sha256(raw).hexdigest()+"  "+name+"\n"
                                     for name, raw in sorted(entries.items())).encode()
    with zipfile.ZipFile(path, "x") as z:
        for name, raw in sorted(entries.items()):
            z.writestr(zipfile.ZipInfo(name), raw, compress_type=zipfile.ZIP_DEFLATED)
    print(len(entries), path.stat().st_size, hashlib.sha256(path.read_bytes()).hexdigest())


if __name__ == "__main__":
    build(Path(sys.argv[1]))
