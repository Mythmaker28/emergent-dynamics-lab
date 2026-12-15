import copy
import json

from research.audit_v3_release import PAPER, audit, metadata_checks


def test_current_release_integrity_passes_with_declared_blockers():
    result = audit()
    assert result["status"] == "PASS_WITH_DECLARED_BLOCKERS"
    assert result["blockers"] == [
        "CODE_REUSE_LICENSE_UNRESOLVED",
        "AUTHOR_DEPOSIT_APPROVAL_NOT_RECORDED",
    ]
    assert all(result["checks"].values())


def test_invented_v3_doi_is_rejected():
    metadata = json.loads((PAPER / "ZENODO_METADATA.json").read_text())
    changed = copy.deepcopy(metadata)
    changed["asserted_v3_doi"] = "10.5281/zenodo.99999999"
    assert not metadata_checks(changed)["no_unrecognized_zenodo_doi"]


def test_premature_deposit_authorization_is_rejected():
    metadata = json.loads((PAPER / "ZENODO_METADATA.json").read_text())
    metadata["deposit_authorized"] = True
    assert not metadata_checks(metadata)["deposit_not_authorized"]
