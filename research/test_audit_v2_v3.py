from research.audit_v2_v3 import (
    DEFAULT_V2,
    FORBIDDEN_REGRESSIONS,
    REQUIRED_HISTORICAL_ANCHORS,
    REQUIRED_NUMBERS,
    V2_TEX_SHA256,
    audit,
    canonical,
    check_anchors,
)

from pathlib import Path


def complete_text():
    anchors = " ".join(REQUIRED_HISTORICAL_ANCHORS.values())
    numbers = " ".join(value for group in REQUIRED_NUMBERS.values() for value in group)
    return anchors + " " + numbers


def test_complete_fixture_passes():
    text = complete_text()
    result = check_anchors(text, text)
    assert all(x["v2"] and x["v3"] for x in result["anchors"].values())
    assert all(all(x.values()) for x in result["numbers"].values())
    assert not any(result["forbidden"].values())


def test_missing_historical_anchor_is_detected():
    text = complete_text()
    missing = canonical(REQUIRED_HISTORICAL_ANCHORS["selection_independence"])
    result = check_anchors(text, canonical(text).replace(missing, ""))
    assert not result["anchors"]["selection_independence"]["v3"]


def test_corrupt_number_is_detected():
    text = complete_text()
    result = check_anchors(text, text.replace("0.3954", "0.3955"))
    assert not result["numbers"]["predictive_skill"]["0.3954"]


def test_weakened_selection_language_is_detected():
    text = complete_text() + " " + FORBIDDEN_REGRESSIONS["selection_risk_minimized"]
    result = check_anchors(complete_text(), text)
    assert result["forbidden"]["selection_risk_minimized"]


def test_exact_deposited_v2_source_and_current_v3_pass():
    v3 = DEFAULT_V2.parents[2] / "manuscript/main.tex"
    result = audit(DEFAULT_V2, v3)
    assert result["status"] == "PASS"
    assert result["v2_source_sha256"] == V2_TEX_SHA256


def test_changed_deposited_source_fails_hash_gate(tmp_path: Path):
    changed = tmp_path / DEFAULT_V2.name
    changed.write_bytes(DEFAULT_V2.read_bytes() + b"\n")
    v3 = DEFAULT_V2.parents[2] / "manuscript/main.tex"
    result = audit(changed, v3)
    assert result["status"] == "FAIL"
    assert result["v2_source_sha256"] != V2_TEX_SHA256
