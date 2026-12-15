"""Audit continuity between the deposited Zenodo V2 source and the V3 draft."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_V2 = ROOT / "paper/memory-restoration-v3/provenance/v2-deposited/PERSISTENCE_WITHOUT_EVIDENCE_OF_LOCAL_OWNERSHIP_V2.tex"
V2_TAR_MD5 = "8a547eb521cfa470590eaf484523bf75"
V2_TEX_SHA256 = "1ef9e8be51eac3908ad2025bafa7cda466441c443c3d5ddb2c52f487cc5ff148"

REQUIRED_HISTORICAL_ANCHORS = {
    "title_boundary": (
        "Without evidence of local ownership means that the preregistered "
        "criterion for exclusive target-local attribution was not met"
    ),
    "environmental_precedent": (
        "persistent chemical trails the droplet leaves in its environment"
    ),
    "selection_independence": "Selection independence is therefore not established",
    "conditional_estimand": (
        "The estimand is conditional on the 21 worlds in which three targets "
        "survived neutral turnover intact"
    ),
    "sufficiency_boundary": (
        "state survives turnover and remains causally active is not, by itself, "
        "sufficient evidence that the state is individually owned"
    ),
    "mapping_is_analytical": (
        "The mapping from the registered operators onto the availability cells "
        "is an analytical assignment recorded in the operator registry"
    ),
    "mapping_is_conditional": "everything below is conditional on it",
    "no_equivalence": "Intervals that cross zero are failures to demonstrate a difference",
    "raw_only_not_replication": "it is not an independent experimental replication",
    "preprint_status": "This manuscript has not been externally peer reviewed",
    "historical_commit_raw_only": "a8d6446fade6dbeb984e269fab27ddd5ebf75286",
    "historical_commit_figures": "d4a146a241588c0debd3a0cc6133bc6f6bb8824c",
    "historical_commit_confirm02": "830c2d006f5278295e965887f8ccedee34d47e67",
    "historical_commit_v41": "847d51ef78d0d55d30f05df275c4d9a7af0c558f",
    "historical_commit_identifiability": "a7d6adbb83dbd0f0219d21c0ba5af4fb57f2ef4c",
    "historical_provenance_registry": "V2_PROVENANCE_REGISTRY.json",
    "historical_numerical_reconciliation": "V2_NUMERICAL_RECONCILIATION.csv",
    "historical_scope_propagules": "propagules",
    "historical_scope_division": "endogenous division",
    "historical_scope_reconstruction": "organizational reconstruction",
}

REQUIRED_NUMBERS = {
    "predictive_skill": ("0.3954", "0.1753", "0.6156", "0.0010"),
    "causal_effect": ("0.1648", "0.1443", "0.1854"),
    "local_minus_environment": ("0.2072", "-0.0221", "0.4364"),
    "local_minus_body": ("0.1446", "-0.0226", "0.3118"),
    "turnover": ("0.2146", "709", "927"),
    "raw_recompute": ("9,972", "8.10times10^-15"),
}

FORBIDDEN_REGRESSIONS = {
    "selection_risk_minimized": "the risk of outcome-dependent selection is low",
    "unconditional_rank_claim": (
        "the current operator set cannot separate the four ownership models "
        "regardless of sample size"
    ),
}


def canonical(text: str) -> str:
    """Normalize TeX for prose and number checks without changing meaning."""
    text = re.sub(r"%.*", "", text)
    text = text.replace("\\allowbreak{}", "")
    text = text.replace("\\_", "_")
    text = text.replace("\\\\", " ")
    text = text.replace("\\,", "")
    text = re.sub(r"\\(?:emph|textbf|textit|code|ci)\{([^{}]*)\}", r"\1", text)
    text = text.replace("\\times", "times")
    text = text.replace("$", "")
    text = text.replace("{,}", ",")
    text = text.replace("{", "").replace("}", "")
    text = text.replace("``", "").replace("''", "")
    text = re.sub(r"\\[A-Za-z*]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def check_anchors(v2: str, v3: str) -> dict:
    a2, a3 = canonical(v2), canonical(v3)
    anchors = {}
    for name, anchor in REQUIRED_HISTORICAL_ANCHORS.items():
        wanted = canonical(anchor)
        anchors[name] = {"v2": wanted in a2, "v3": wanted in a3}
    numbers = {}
    for name, values in REQUIRED_NUMBERS.items():
        numbers[name] = {value: value in a3 for value in values}
    forbidden = {
        name: canonical(phrase) in a3 for name, phrase in FORBIDDEN_REGRESSIONS.items()
    }
    return {"anchors": anchors, "numbers": numbers, "forbidden": forbidden}


def audit(v2_path: Path, v3_path: Path) -> dict:
    v2_raw, v3_raw = v2_path.read_bytes(), v3_path.read_bytes()
    v2, v3 = v2_raw.decode(), v3_raw.decode()
    checks = check_anchors(v2, v3)
    anchors_ok = all(x["v2"] and x["v3"] for x in checks["anchors"].values())
    numbers_ok = all(all(values.values()) for values in checks["numbers"].values())
    forbidden_ok = not any(checks["forbidden"].values())
    v2_hash = hashlib.sha256(v2_raw).hexdigest()
    source_ok = v2_hash == V2_TEX_SHA256
    return {
        "schema": "EDL-V2-V3-CONTINUITY-AUDIT-v1",
        "official_v2_record": "https://doi.org/10.5281/zenodo.21948773",
        "official_v2_tar_md5": V2_TAR_MD5,
        "v2_source": v2_path.name,
        "v2_source_sha256": v2_hash,
        "v2_source_expected_sha256": V2_TEX_SHA256,
        "v3_source": str(v3_path),
        "v3_source_sha256": hashlib.sha256(v3_raw).hexdigest(),
        "checks": checks,
        "status": "PASS" if source_ok and anchors_ok and numbers_ok and forbidden_ok else "FAIL",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--v2", type=Path, default=DEFAULT_V2)
    parser.add_argument("--v3", type=Path, required=True)
    parser.add_argument("--write", type=Path)
    args = parser.parse_args()
    result = audit(args.v2, args.v3)
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.write:
        args.write.write_text(payload, encoding="utf-8")
    else:
        print(payload, end="")
    raise SystemExit(result["status"] != "PASS")


if __name__ == "__main__":
    main()
