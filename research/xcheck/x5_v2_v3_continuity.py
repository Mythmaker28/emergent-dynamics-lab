"""X5 · independent V2 -> V3 continuity reader (Claude).

Does not use research/audit_v2_v3.py or its anchor list. Instead it checks EVERYTHING of two kinds:

1. every numeric token of the deposited V2 TeX (after light LaTeX normalisation) must occur in V3;
2. every V2 sentence carrying a limitation/negation marker must survive in V3, verbatim after
   normalisation, or else is reported with its best fuzzy match (difflib ratio) for manual review.

V3 = main.tex + paired.tex + values.tex (the files \\input by the manuscript).
Usage from the repository root:  python research/xcheck/x5_v2_v3_continuity.py
"""
import difflib
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

V2 = Path("paper/memory-restoration-v3/provenance/v2-deposited/PERSISTENCE_WITHOUT_EVIDENCE_OF_LOCAL_OWNERSHIP_V2.tex")
V3 = [Path("paper/memory-restoration-v3/manuscript") / n for n in ("main.tex", "paired.tex", "values.tex")]
MARKERS = re.compile(r"\b(not|no|cannot|neither|nor|only|conditional|limit\w*|caveat\w*|fail\w*|unless|"
                     r"unknown|uncertain\w*|does not|did not|is not|are not|without|exploratory|post hoc|"
                     r"preregist\w*|assum\w*|selected|selection)\b", re.I)


def norm(tex):
    tex = re.sub(r"(?<!\\)%.*", "", tex)                 # comments
    tex = re.sub(r"\\(cite|ref|label|eqref)\{[^}]*\}", "", tex)
    tex = re.sub(r"\\(emph|textit|textbf|mathrm|text|textsc)\{([^}]*)\}", r"\2", tex)
    tex = tex.replace("~", " ").replace("\\allowbreak", "").replace("\\,", "").replace("{,}", ",").replace("--", "-").replace("\\%", "%")
    tex = re.sub(r"\\times\s*10\^\{?(-?\d+)\}?", r"e\1", tex)
    tex = re.sub(r"[{}$]", "", tex)
    return re.sub(r"\s+", " ", tex).strip()


def numbers(text):
    toks = re.findall(r"(?<![\w.])-?\d[\d,]*(?:\.\d+)?(?:e-?\d+)?", text)
    return Counter(t.rstrip(",") for t in toks)


def value(t):
    try:
        return float(t.replace(",", ""))
    except ValueError:
        return None


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\\])", text) if len(s.split()) >= 6]


def main():
    raw2 = V2.read_text(encoding="utf-8")
    v2 = norm(raw2.split("\\begin{document}", 1)[-1])
    v3 = norm(" ".join(p.read_text(encoding="utf-8").split("\\begin{document}", 1)[-1] for p in V3))
    rep = {"v2_sha256": hashlib.sha256(V2.read_bytes()).hexdigest(),
           "v3_sha256": {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in V3}}

    n2, n3 = numbers(v2), numbers(v3)
    trivial = {str(i) for i in range(0, 13)}
    v3_values = {value(t) for t in n3}
    missing_numbers = sorted(t for t in n2 if t not in n3 and t not in trivial and value(t) not in v3_values)
    rep["numbers"] = dict(v2_distinct=len(n2), missing_in_v3=missing_numbers)

    s3 = sentences(v3)
    s3_set = set(s3)
    lim = [s for s in sentences(v2) if MARKERS.search(s)]
    kept, changed = 0, []
    for s in lim:
        if s in s3_set or s in v3:
            kept += 1
            continue
        best = max(s3, key=lambda t: difflib.SequenceMatcher(None, s, t).ratio())
        changed.append(dict(ratio=round(difflib.SequenceMatcher(None, s, best).ratio(), 3), v2=s, best_v3=best))
    changed.sort(key=lambda x: x["ratio"])
    rep["limitation_sentences"] = dict(v2_total=len(lim), verbatim_in_v3=kept, not_verbatim=len(changed))
    rep["changed"] = changed
    # canonical commit prefixes cited by V2 and whether V3 still cites them
    v2c = sorted(set(re.findall(r"\\code\{?([0-9a-f]{8})[0-9a-f]*", raw2)))
    v3raw = " ".join(p.read_text(encoding="utf-8") for p in V3)
    rep["v2_commits"] = {c: (c in v3raw) for c in v2c}
    print(json.dumps(rep, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    sys.exit(main())
