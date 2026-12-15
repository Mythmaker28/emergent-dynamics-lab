"""Fail-closed integrity audit for the Version 3 review candidate.

This gate validates identifiers, authorship, provenance hashes and the declared
licensing blocker.  It does not contact Zenodo and cannot publish anything.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "paper/memory-restoration-v3"
V2_SOURCE = PAPER / "provenance/v2-deposited/PERSISTENCE_WITHOUT_EVIDENCE_OF_LOCAL_OWNERSHIP_V2.tex"
V2_LICENSE = PAPER / "provenance/v2-deposited/LICENSE_OR_LICENSE_MAP.md"
EXPECTED_V2_SOURCE = "1ef9e8be51eac3908ad2025bafa7cda466441c443c3d5ddb2c52f487cc5ff148"
EXPECTED_V2_LICENSE = "fabd746f2a6ae111626d8427183016fdba2e4d33ca6c42f7c6b70578adb36c78"
ALLOWED_ZENODO_DOIS = {
    "10.5281/zenodo.21948773",  # deposited Version 2
    "10.5281/zenodo.21403458",  # Version 1
    "10.5281/zenodo.21403457",  # concept record
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from _strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from _strings(item)


def metadata_checks(metadata: dict) -> dict[str, bool]:
    doi_tokens = set()
    for text in _strings(metadata):
        doi_tokens.update(re.findall(r"10\.5281/zenodo\.\d+", text))
    creators = metadata.get("creators", [])
    description = metadata.get("description", "")
    upload_names = [item.get("filename") for item in metadata.get("files_to_upload", [])]
    return {
        "candidate_not_published": metadata.get("deposit_status") == "AUTHOR_REVIEW_CANDIDATE_NOT_PUBLISHED",
        "deposit_not_authorized": metadata.get("deposit_authorized") is False,
        "publication_date_unset": metadata.get("publication_date") is None,
        "version_is_3": metadata.get("version") == "3.0",
        "language_is_english": metadata.get("language") == "eng",
        "author_and_orcid": len(creators) == 1 and creators[0].get("name") == "Lepesteur, Tommy" and creators[0].get("orcid") == "0009-0009-0577-9563",
        "v2_relation_exact": metadata.get("previous_version_doi") == "10.5281/zenodo.21948773",
        "v1_identifier_exact": metadata.get("version_1_doi") == "10.5281/zenodo.21403458",
        "concept_identifier_exact": metadata.get("concept_doi_for_reference_only") == "10.5281/zenodo.21403457",
        "no_unrecognized_zenodo_doi": doi_tokens == ALLOWED_ZENODO_DOIS,
        "code_license_blocker_declared": metadata.get("license_review_status") == "BLOCKED_FOR_CODE_REUSE_TERMS",
        "historical_denominator_preserved": "21 of 50" in description,
        "mr03_strata_preserved": "two previously examined and four new worlds" in description,
        "mr03_range_preserved": "0.0131-0.0501%" in description,
        "mr06_denominators_preserved": "24 held-out schedule contrasts" in description and "only 14" in description,
        "mr06_signed_structure_preserved": "all 12 earlier-comparison signed errors were positive" in description,
        "upload_names_stable": upload_names == [
            "Lepesteur_Causal_Persistence_V3.pdf",
            "Lepesteur_Causal_Persistence_V3_Source_Data.zip",
        ],
    }


def audit(root: Path = ROOT) -> dict:
    paper = root / "paper/memory-restoration-v3"
    metadata = json.loads((paper / "ZENODO_METADATA.json").read_text(encoding="utf-8"))
    continuity = json.loads((paper / "V2_TO_V3_AUDIT.json").read_text(encoding="utf-8"))
    claims = json.loads((paper / "CLAIM_AUDIT.json").read_text(encoding="utf-8"))
    manuscript = (paper / "manuscript/main.tex").read_text(encoding="utf-8")
    release = (paper / "RELEASE.md").read_text(encoding="utf-8")
    license_map = (paper / "LICENSE_OR_LICENSE_MAP.md").read_text(encoding="utf-8")
    package = (paper / "package.py").read_text(encoding="utf-8")
    checks = metadata_checks(metadata)
    checks.update({
        "v2_source_exact": sha256(paper / V2_SOURCE.relative_to(PAPER)) == EXPECTED_V2_SOURCE,
        "v2_license_map_exact": sha256(paper / V2_LICENSE.relative_to(PAPER)) == EXPECTED_V2_LICENSE,
        "continuity_audit_passes": continuity.get("status") == "PASS" and continuity.get("v2_source_sha256") == EXPECTED_V2_SOURCE,
        "claim_audit_passes": claims.get("status") == "PASS" and claims.get("claim_count") == 29,
        "single_v3_main_tex": len(list(paper.rglob("main.tex"))) == 1,
        "manuscript_claim_count_current": "independently recalculates 29" in manuscript,
        "manuscript_v2_doi_exact": "10.5281/zenodo.21948773" in manuscript,
        "manuscript_cc_by": "% Licence: CC BY 4.0" in manuscript,
        "manuscript_declares_code_license_limit": "Those terms must be\nresolved before public deposit" in manuscript,
        "manuscript_discloses_independent_review_scope": "recalculated MR01--MR06 endpoints" in manuscript and "using separately\nwritten readers" in manuscript,
        "release_does_not_hide_license_blocker": "reuse terms for bundled later code remain unresolved" in release,
        "license_map_names_absent_root_license": "no root `LICENSE`, `COPYING` or `CITATION.cff` exists" in license_map,
        "standalone_package_includes_provenance": 'HERE / "provenance/v2-deposited"' in package,
        "standalone_package_includes_metadata": 'HERE / "ZENODO_METADATA.json"' in package,
        "standalone_package_includes_license_map": 'HERE / "LICENSE_OR_LICENSE_MAP.md"' in package,
        "standalone_pdf_name_stable": 'FINAL_PDF = "Lepesteur_Causal_Persistence_V3.pdf"' in package and "Lepesteur-V3-review.pdf" not in package,
        "standalone_package_includes_archive_audit": 'ROOT / "research/audit_v3_archive.py"' in package,
    })
    blockers = [
        "CODE_REUSE_LICENSE_UNRESOLVED",
        "AUTHOR_DEPOSIT_APPROVAL_NOT_RECORDED",
    ]
    return {
        "schema": "EDL-V3-RELEASE-INTEGRITY-AUDIT-v1",
        "status": "PASS_WITH_DECLARED_BLOCKERS" if all(checks.values()) else "FAIL",
        "checks": checks,
        "blockers": blockers,
        "allowed_zenodo_dois": sorted(ALLOWED_ZENODO_DOIS),
        "v2_source_sha256": sha256(paper / V2_SOURCE.relative_to(PAPER)),
        "v2_license_map_sha256": sha256(paper / V2_LICENSE.relative_to(PAPER)),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--write", type=Path)
    args = parser.parse_args(argv)
    result = audit(args.root.resolve())
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.write:
        args.write.write_text(payload, encoding="utf-8")
    else:
        print(payload, end="")
    return 0 if result["status"] == "PASS_WITH_DECLARED_BLOCKERS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
