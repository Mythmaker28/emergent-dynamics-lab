import hashlib
import importlib.util
from pathlib import Path
import zipfile

from research.audit_v3_archive import audit
from research.audit_v3_release import PAPER


def _package_module():
    spec = importlib.util.spec_from_file_location("v3_package", PAPER / "package.py")
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_current_package_is_valid_and_deterministic(tmp_path: Path):
    package = _package_module()
    first, second = tmp_path / "first.zip", tmp_path / "second.zip"
    package.build(first)
    package.build(second)
    assert hashlib.sha256(first.read_bytes()).digest() == hashlib.sha256(second.read_bytes()).digest()
    result = audit(first)
    assert result["status"] == "PASS"
    assert all(result["checks"].values())


def test_package_can_reuse_pdf_from_extracted_archive(tmp_path: Path):
    package = _package_module()
    package.HERE = tmp_path / "paper/memory-restoration-v3"
    package.ROOT = tmp_path
    expected = b"%PDF-1.7\nstandalone\n"
    (tmp_path / package.FINAL_PDF).write_bytes(expected)
    assert package.manuscript_pdf_path().read_bytes() == expected


def test_path_traversal_is_rejected(tmp_path: Path):
    path = tmp_path / "unsafe.zip"
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("../escape.txt", b"bad")
        archive.writestr("SHA256SUMS", b"")
    result = audit(path)
    assert result["status"] == "FAIL"
    assert not result["checks"]["safe_relative_paths"]


def test_corrupt_manifest_hash_is_rejected(tmp_path: Path):
    path = tmp_path / "corrupt.zip"
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("payload.txt", b"payload")
        archive.writestr("SHA256SUMS", b"0" * 64 + b"  payload.txt\n")
    result = audit(path)
    assert result["status"] == "FAIL"
    assert not result["checks"]["manifest_hashes_match"]
