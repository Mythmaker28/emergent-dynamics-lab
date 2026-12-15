"""Structural and cryptographic audit of a standalone Version 3 ZIP."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile


EXPECTED_PDF = "Lepesteur_Causal_Persistence_V3.pdf"
EXPECTED_V2_SHA256 = "1ef9e8be51eac3908ad2025bafa7cda466441c443c3d5ddb2c52f487cc5ff148"
V2_PATH = "paper/memory-restoration-v3/provenance/v2-deposited/PERSISTENCE_WITHOUT_EVIDENCE_OF_LOCAL_OWNERSHIP_V2.tex"
REQUIRED = {
    "README.md",
    "SHA256SUMS",
    EXPECTED_PDF,
    V2_PATH,
    "paper/memory-restoration-v3/LICENSE_OR_LICENSE_MAP.md",
    "paper/memory-restoration-v3/ZENODO_METADATA.json",
    "paper/memory-restoration-v3/RELEASE_AUDIT.json",
    "paper/memory-restoration-v3/manuscript/main.tex",
    "research/audit_v2_v3.py",
    "research/audit_v3_claims.py",
    "research/audit_v3_release.py",
    "research/audit_v3_archive.py",
}
FORBIDDEN_PARTS = {".git", ".runtime", "__pycache__", ".pytest_cache"}
FORBIDDEN_SUFFIXES = {".pyc", ".pyo", ".log", ".aux", ".blg", ".out"}


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _safe(name: str) -> bool:
    path = PurePosixPath(name)
    return bool(name) and not name.startswith(("/", "\\")) and "\\" not in name and ".." not in path.parts


def _manifest(raw: bytes) -> dict[str, str]:
    entries = {}
    for line in raw.decode("utf-8").splitlines():
        digest, name = line.split("  ", 1)
        if name in entries:
            raise ValueError(f"duplicate manifest path: {name}")
        entries[name] = digest
    return entries


def audit(path: Path) -> dict:
    raw_zip = path.read_bytes()
    with zipfile.ZipFile(path) as archive:
        infos = archive.infolist()
        names = [info.filename for info in infos]
        duplicates = sorted({name for name in names if names.count(name) > 1})
        payload = {name: archive.read(name) for name in names if name not in duplicates}
        manifest_error = None
        try:
            manifest = _manifest(payload.get("SHA256SUMS", b""))
        except (UnicodeDecodeError, ValueError) as exc:
            manifest, manifest_error = {}, str(exc)
        content_names = set(names) - {"SHA256SUMS"}
        bad_hashes = sorted(
            name for name in content_names
            if manifest.get(name) != sha256(payload[name])
        ) if not duplicates else sorted(content_names)
        unsafe = sorted(name for name in names if not _safe(name))
        forbidden = sorted(
            name for name in names
            if FORBIDDEN_PARTS.intersection(PurePosixPath(name).parts)
            or PurePosixPath(name).suffix in FORBIDDEN_SUFFIXES
        )
        checks = {
            "unique_member_names": not duplicates,
            "sorted_member_order": names == sorted(names),
            "safe_relative_paths": not unsafe,
            "no_cache_or_build_debris": not forbidden,
            "fixed_zip_timestamps": all(info.date_time == (1980, 1, 1, 0, 0, 0) for info in infos),
            "deflated_members": all(info.compress_type == zipfile.ZIP_DEFLATED for info in infos),
            "required_members": REQUIRED.issubset(names),
            "manifest_parses": manifest_error is None,
            "manifest_is_exhaustive": set(manifest) == content_names,
            "manifest_hashes_match": not bad_hashes,
            "pdf_header_valid": payload.get(EXPECTED_PDF, b"")[:5] == b"%PDF-",
            "deposited_v2_source_exact": sha256(payload.get(V2_PATH, b"")) == EXPECTED_V2_SHA256,
            "no_review_named_member": all("review" not in PurePosixPath(name).name.lower() for name in names),
            "uncompressed_size_below_250_mb": sum(info.file_size for info in infos) < 250_000_000,
        }
        return {
            "schema": "EDL-V3-ARCHIVE-AUDIT-v1",
            "status": "PASS" if all(checks.values()) else "FAIL",
            "archive": path.name,
            "archive_bytes": len(raw_zip),
            "archive_sha256": sha256(raw_zip),
            "member_count": len(infos),
            "manifest_entry_count": len(manifest),
            "uncompressed_bytes": sum(info.file_size for info in infos),
            "checks": checks,
            "duplicates": duplicates,
            "unsafe_paths": unsafe,
            "forbidden_members": forbidden,
            "bad_hashes": bad_hashes,
            "manifest_error": manifest_error,
        }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", type=Path)
    parser.add_argument("--write", type=Path)
    args = parser.parse_args(argv)
    result = audit(args.archive.resolve())
    output = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.write:
        args.write.write_text(output, encoding="utf-8")
    else:
        print(output, end="")
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
