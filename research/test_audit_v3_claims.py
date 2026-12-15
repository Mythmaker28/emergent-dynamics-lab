from pathlib import Path
import shutil

from research.audit_v3_claims import ROOT, audit


def test_current_v3_claims_and_figures_pass():
    result = audit(ROOT)
    assert result["status"] == "PASS"
    assert result["claim_count"] == 29
    assert result["figure_count"] == 7
    assert all(claim["pass"] for claim in result["claims"])


def test_missing_manuscript_number_is_detected(tmp_path: Path):
    for relative in (
        "paper/memory-restoration-v3/manuscript",
        "paper/memory-restoration-v3/figures",
        "results/memory-restoration-01",
        "results/memory-restoration-02",
        "results/memory-restoration-03",
        "results/memory-restoration-04",
        "results/memory-restoration-05",
        "results/memory-restoration-06",
    ):
        shutil.copytree(ROOT / relative, tmp_path / relative)
    paired = tmp_path / "paper/memory-restoration-v3/manuscript/paired.tex"
    paired.write_text(paired.read_text().replace("14 of 24", "15 of 24"), encoding="utf-8")
    result = audit(tmp_path)
    assert result["status"] == "FAIL"
    failed = {claim["id"] for claim in result["claims"] if not claim["pass"]}
    assert failed == {"mr06_accuracy_passes"}


def test_missing_signed_error_structure_is_detected(tmp_path: Path):
    for relative in (
        "paper/memory-restoration-v3/manuscript",
        "paper/memory-restoration-v3/figures",
        "results/memory-restoration-01",
        "results/memory-restoration-02",
        "results/memory-restoration-03",
        "results/memory-restoration-04",
        "results/memory-restoration-05",
        "results/memory-restoration-06",
    ):
        shutil.copytree(ROOT / relative, tmp_path / relative)
    paired = tmp_path / "paper/memory-restoration-v3/manuscript/paired.tex"
    paired.write_text(
        paired.read_text().replace(
            "all 12 earlier-comparison signed errors were positive",
            "the earlier-comparison errors had mixed signs",
        ),
        encoding="utf-8",
    )
    result = audit(tmp_path)
    assert result["status"] == "FAIL"
    failed = {claim["id"] for claim in result["claims"] if not claim["pass"]}
    assert failed == {"mr06_early_signed_positive"}
