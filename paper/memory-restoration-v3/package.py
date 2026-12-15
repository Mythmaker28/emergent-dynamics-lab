"""Build the standalone review archive after compiling the paper. No publication."""
from pathlib import Path
import hashlib
import json
import sys
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PAPER = ROOT / "paper/causal-persistence-ownership-01"
FINAL_PDF = "Lepesteur_Causal_Persistence_V3.pdf"


def manuscript_pdf_path():
    """Use a fresh build when present, otherwise the PDF shipped in an extraction."""
    candidates = (HERE / "manuscript/main.pdf", ROOT / FINAL_PDF)
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(f"manuscript PDF not found in: {', '.join(map(str, candidates))}")


def files():
    yield HERE / "RELEASE.md"
    yield HERE / "LICENSE_OR_LICENSE_MAP.md"
    yield HERE / "ZENODO_METADATA.json"
    yield HERE / "V2_TO_V3_AUDIT.json"
    yield HERE / "CLAIM_AUDIT.json"
    yield HERE / "RELEASE_AUDIT.json"
    yield HERE / "references.bib"
    for p in sorted((HERE/"figures").glob("*.png")):
        yield p
    for name in ("main.tex", "paired.tex", "table.py", "values.tex"):
        yield HERE / "manuscript" / name
    yield HERE / "package.py"
    for p in sorted((HERE / "provenance/v2-deposited").iterdir()):
        if p.is_file():
            yield p
    yield ROOT / "research/audit_v2_v3.py"
    yield ROOT / "research/test_audit_v2_v3.py"
    yield ROOT / "research/audit_v3_claims.py"
    yield ROOT / "research/test_audit_v3_claims.py"
    yield ROOT / "research/audit_v3_release.py"
    yield ROOT / "research/test_audit_v3_release.py"
    yield ROOT / "research/audit_v3_archive.py"
    yield ROOT / "research/test_audit_v3_archive.py"
    yield ROOT / "research/portable_mr03.json"
    yield ROOT / "docs/experiments/MEMORY_RESTORATION_00_PROTOCOL.md"
    yield PAPER / "INPUT_MANIFEST.json"
    yield PAPER / "SUPPLEMENT.md"
    for rec in json.loads((PAPER/"INPUT_MANIFEST.json").read_bytes())["files"]:
        src = rec["source_path"]
        if src.startswith("edlab/") or src == "experiments/individuation/causal_confirm.py":
            p = PAPER / rec["path"]
            yield p
    for part in ("mr00", "mr01", "mr02", "mr03", "mr04", "mr05", "mr06"):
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
    sys.path.insert(0, str(ROOT/"research"))
    from portable_mr03 import inputs
    canonical, _ = inputs()
    entries = {}
    for p in files():
        name = p.relative_to(ROOT).as_posix()
        entries[name] = canonical[name] if name in canonical else p.read_bytes()
    if not set(canonical).issubset(entries):
        raise ValueError("review package missing pinned inputs")
    entries["README.md"] = (HERE / "RELEASE.md").read_bytes()
    entries[FINAL_PDF] = manuscript_pdf_path().read_bytes()
    entries["SHA256SUMS"] = "".join(hashlib.sha256(raw).hexdigest()+"  "+name+"\n"
                                     for name, raw in sorted(entries.items())).encode()
    with zipfile.ZipFile(path, "x") as z:
        for name, raw in sorted(entries.items()):
            z.writestr(zipfile.ZipInfo(name), raw, compress_type=zipfile.ZIP_DEFLATED)
    print(len(entries), path.stat().st_size, hashlib.sha256(path.read_bytes()).hexdigest())


if __name__ == "__main__":
    build(Path(sys.argv[1]))
