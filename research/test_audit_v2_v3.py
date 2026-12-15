from research.audit_v2_v3 import (
    FORBIDDEN_REGRESSIONS,
    REQUIRED_HISTORICAL_ANCHORS,
    REQUIRED_NUMBERS,
    canonical,
    check_anchors,
)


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
