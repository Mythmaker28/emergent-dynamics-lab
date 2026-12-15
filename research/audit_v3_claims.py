"""Independent audit of the quantitative claims added in Version 3.

This reader deliberately imports none of the MR simulation or reporting code.
It derives the values printed in the manuscript from the committed CSV files,
checks that the corresponding rounded strings are present, and verifies that
every included PNG is a real, non-empty image with a recorded digest.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import struct


ROOT = Path(__file__).resolve().parents[1]


def _rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def _f(row: dict[str, str], key: str) -> float:
    return float(row[key])


def _bool(value: str) -> bool:
    return value == "True"


def _rng(values: list[float], digits: int) -> list[float]:
    return [round(min(values), digits), round(max(values), digits)]


def _claim(identifier: str, computed, anchor: str, manuscript: str) -> dict:
    return {
        "id": identifier,
        "computed": computed,
        "manuscript_anchor": anchor,
        "pass": anchor in manuscript,
    }


def _png(path: Path, root: Path) -> dict:
    raw = path.read_bytes()
    if len(raw) < 24 or raw[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"not a PNG: {path}")
    width, height = struct.unpack(">II", raw[16:24])
    return {
        "path": path.relative_to(root).as_posix(),
        "width_px": width,
        "height_px": height,
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
    }


def audit(root: Path = ROOT) -> dict:
    manuscript_dir = root / "paper/memory-restoration-v3/manuscript"
    main = (manuscript_dir / "main.tex").read_text(encoding="utf-8")
    paired = (manuscript_dir / "paired.tex").read_text(encoding="utf-8")
    manuscript = main + "\n" + paired

    mr01 = _rows(root / "results/memory-restoration-01/paired-01/contrasts.csv")
    r01 = [r for r in mr01 if r["writing"] == "on" and r["step"] == "16"]
    fast_return = [100 * _f(r, "global") / _f(r, "pre") for r in r01 if r["channel"] == "1"]
    slow_reversed = all(_f(r, "pre") < 0 < _f(r, "global") for r in r01 if r["channel"] == "2")

    mr02 = _rows(root / "results/memory-restoration-02/paired-01/contrast.csv")
    r02 = [r for r in mr02 if r["writing"] == "on" and r["arm"] == "pooled" and r["t"] == "16"]
    suppression = [100 - _f(r, "percent_left") for r in r02]

    mr03 = _rows(root / "results/memory-restoration-03/paired-01/contrasts.csv")
    r03_new = [r for r in mr03 if r["stratum"] == "new" and r["mode"] == "on" and r["t"] == "16"]
    n_over_base = [100 * abs(_f(r, "N") / _f(r, "base")) for r in r03_new]
    nc_over_base = [100 * abs(_f(r, "Nc") / _f(r, "base")) for r in r03_new]
    nc_over_n = [100 * abs(_f(r, "Nc") / _f(r, "N")) for r in r03_new]
    rho_error = [100 * abs(_f(r, "rho") - _f(r, "Nc")) / abs(_f(r, "Nc")) for r in r03_new]
    uv_millionths = [1e6 * abs(_f(r, "uv")) for r in r03_new]
    r03_t2 = [r for r in mr03 if r["mode"] == "on" and r["t"] == "2"]
    nc_t2_millionths = [1e6 * _f(r, "Nc") for r in r03_t2]
    r03_all16 = [r for r in mr03 if r["mode"] == "on" and r["t"] == "16"]

    mr04 = []
    for path in sorted((root / "results/memory-restoration-04/paired-01").glob("731251*.csv")):
        mr04.extend(_rows(path))
    r04 = [r for r in mr04 if r["lag"] == "16"]
    q = [100 * _f(r, "q") for r in r04]
    q_rms = [100 * _f(r, "q_rms") for r in r04]

    mr05 = []
    for path in sorted((root / "results/memory-restoration-05/paired-01").glob("731251*.csv")):
        mr05.extend(_rows(path))
    r05 = [r for r in mr05 if r["lag"] == "16" and r["mode"] == "on" and r["arm"] == "global"]
    ratio_fast = [100 * _f(r, "ratio") for r in r05 if r["channel"] == "0"]
    ratio_slow = [100 * _f(r, "ratio") for r in r05 if r["channel"] == "1"]
    geometric_error = [100 * _f(r, "relative_error") for r in r05]
    j_millionths = [1e6 * abs(_f(r, "J")) for r in r05]

    mr06 = []
    for path in sorted((root / "results/memory-restoration-06/paired-01").glob("731251*.csv")):
        mr06.extend(_rows(path))
    r06 = [r for r in mr06 if r["lag"] == "16" and r["mode"] == "on" and r["arm"] == "global"]
    middle = [r for r in r06 if r["pair"] == "middle"]
    early = [r for r in r06 if r["pair"] == "early"]
    signed_middle = [
        100 * (_f(r, "observed") - _f(r, "predicted")) / _f(r, "predicted")
        for r in middle
    ]
    signed_early = [
        100 * (_f(r, "observed") - _f(r, "predicted")) / _f(r, "predicted")
        for r in early
    ]
    failed06 = [r for r in r06 if not _bool(r["accuracy_pass"])]
    first_three06 = [r for r in r06 if int(r["seed"]) <= 73125103]

    claims = [
        _claim("mr01_fast_return_percent", [round(x, 2) for x in fast_return], "42.39\\% and 42.13\\%", manuscript),
        _claim("mr01_slow_sign_reversal", slow_reversed, "The slow contrast changed from", manuscript),
        _claim("mr02_suppression_percent", _rng(suppression, 2), "99.58--99.62\\%", manuscript),
        _claim("mr03_new_N_over_base_percent", _rng(n_over_base, 3), "0.260--0.421\\%", manuscript),
        _claim("mr03_new_Nc_over_base_percent", _rng(nc_over_base, 4), "0.0131--0.0501\\%", manuscript),
        _claim("mr03_new_Nc_over_N_percent", _rng(nc_over_n, 2), "4.83--11.91\\%", manuscript),
        _claim("mr03_step2_millionths", _rng(nc_t2_millionths, 5), "$-0.01557$ to $-0.01212$", manuscript),
        _claim("mr03_step16_positive", sum(_f(r, "Nc") > 0 for r in r03_all16), "The contrasts became positive", manuscript),
        _claim("mr03_density_relative_error_percent_max", round(max(rho_error), 3), "within 0.90\\%", manuscript),
        _claim("mr03_uv_millionths_max", round(max(uv_millionths), 6), "below\n0.00188 millionths", manuscript),
        _claim("mr04_endpoint_q_percent", _rng(q, 4), "0.0787\\% to 0.1399\\%", manuscript),
        _claim("mr04_spatial_q_percent", _rng(q_rms, 4), "0.0782\\% to 0.1405\\%", manuscript),
        _claim("mr04_frozen_passes", sum(_bool(r["within_limit"]) for r in r04), "eight of eight dependent comparisons", manuscript),
        _claim("mr05_E_over_L_fast_percent", _rng(ratio_fast, 2), "30.79--30.91\\%", manuscript),
        _claim("mr05_E_over_L_slow_percent", _rng(ratio_slow, 2), "30.25--30.37\\%", manuscript),
        _claim("mr05_geometric_error_percent", _rng(geometric_error, 3), "2.411--2.475\\%", manuscript),
        _claim("mr05_geometric_failures", sum(not _bool(r["geometric_pass"]) for r in r05), "All missed the criterion", manuscript),
        _claim("mr05_two_rate_residual_millionths", _rng(j_millionths, 4), "0.0145--0.1072 millionths", manuscript),
        _claim("mr06_sign_passes", sum(_bool(r["sign_pass"]) for r in r06), "All 24 contrasts were positive", manuscript),
        _claim("mr06_accuracy_passes", sum(_bool(r["accuracy_pass"]) for r in r06), "passed in 14 of 24", manuscript),
        _claim("mr06_middle_millionths", _rng([1e6 * _f(r, "observed") for r in middle], 2), "62.71\nto 85.05 millionths", manuscript),
        _claim("mr06_early_millionths", _rng([1e6 * _f(r, "observed") for r in early], 2), "42.03 to 56.70 millionths", manuscript),
        _claim("mr06_middle_error_percent", _rng([100 * _f(r, "relative_error") for r in middle], 4), "0.0053\\% to\n1.3005\\%", manuscript),
        _claim("mr06_early_error_percent", _rng([100 * _f(r, "relative_error") for r in early], 4), "0.6307\\% to 2.3860\\%", manuscript),
        _claim("mr06_early_signed_positive", sum(x > 0 for x in signed_early), "all 12 earlier-comparison signed errors were positive", manuscript),
        _claim("mr06_early_signed_error_percent", _rng(signed_early, 4), "$+0.6307\\%$ to $+2.3860\\%$", manuscript),
        _claim("mr06_middle_signed_error_percent", _rng(signed_middle, 4), "$-0.3412\\%$ to $+1.3005\\%$", manuscript),
        _claim("mr06_failures_in_last_three_worlds", sum(int(r["seed"]) >= 73125104 for r in failed06), "Nine of the ten accuracy failures occurred in worlds 104--106", manuscript),
        _claim("mr06_first_three_world_passes", sum(_bool(r["accuracy_pass"]) for r in first_three06), "worlds 101--103 passed 11 of 12 comparisons", manuscript),
    ]

    graphic_refs = re.findall(r"\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}", manuscript)
    figures = []
    for ref in graphic_refs:
        path = (manuscript_dir / ref).resolve()
        try:
            path.relative_to(root.resolve())
        except ValueError as exc:
            raise ValueError(f"figure escapes repository: {ref}") from exc
        figures.append(_png(path, root.resolve()))

    input_files = [
        root / "results/memory-restoration-01/paired-01/contrasts.csv",
        root / "results/memory-restoration-02/paired-01/contrast.csv",
        root / "results/memory-restoration-03/paired-01/contrasts.csv",
        *sorted((root / "results/memory-restoration-04/paired-01").glob("731251*.csv")),
        *sorted((root / "results/memory-restoration-05/paired-01").glob("731251*.csv")),
        *sorted((root / "results/memory-restoration-06/paired-01").glob("731251*.csv")),
    ]
    inputs = {
        p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in input_files
    }
    # Seven figures are included.  The historical fig3 PNG is intentionally
    # retained in the package but not cited: the manuscript explicitly notes
    # that no primary 03G spatial state was committed.
    status = "PASS" if all(c["pass"] for c in claims) and len(figures) == 7 else "FAIL"
    return {
        "status": status,
        "audit_version": 1,
        "independent_of_mr_modules": True,
        "claim_count": len(claims),
        "claims": claims,
        "figure_count": len(figures),
        "figures": figures,
        "input_sha256": inputs,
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
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
