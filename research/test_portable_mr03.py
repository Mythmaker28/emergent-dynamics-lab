"""Independent stress cases for CRLF, CPU diagnostics and zlib packaging."""
from copy import deepcopy
import gzip
import json
import pytest

from research import portable_mr03 as p


def test_restore_only_exact_manifest_bytes():
    src = b"def f():\n    return 17\n"
    wanted = p.digest(src)
    win = src.replace(b"\n", b"\r\n")
    assert p.canonical(win, wanted, "engine.py") == src
    assert p.canonical(src, wanted, "engine.py") == src
    for bad in (win.replace(b"17", b"18"), win.replace(b"\r\n", b"\n", 1), win+b"x"):
        with pytest.raises(ValueError):
            p.canonical(bad, wanted, "engine.py")
    with pytest.raises(ValueError):
        p.canonical(win, wanted, "engine.npz.gz")


def test_originals_preserved_and_no_overwrite(tmp_path):
    before = (p.ROOT/p.INDEX).read_bytes()
    target = tmp_path/"staged"
    p.prepare(target)
    assert (target/p.INDEX).read_bytes() == before
    for key, wanted in json.loads(before)["sha256"].items():
        assert p.digest((target/key).read_bytes()) == wanted
    with pytest.raises(FileExistsError):
        p.prepare(target)
    assert before == (p.ROOT/p.INDEX).read_bytes()


def test_runtime_patch_is_explicit_and_never_relaxes_other_fields():
    ref = {"python": "3.12.16", "numpy": "2.3.5"}
    actual = dict(ref, python="3.12.3")
    with pytest.raises(ValueError):
        p.runtime_guard(actual, ref, False)
    p.runtime_guard(actual, ref, True)
    for wrong in (dict(actual, python="3.13.1"), dict(actual, numpy="2.3.4")):
        with pytest.raises(ValueError):
            p.runtime_guard(wrong, ref, True)
    assert actual["python"] == "3.12.3"


def reference():
    file = p.ROOT/"results/memory-restoration-03/paired-01/73125101-on.json.gz"
    return file.read_bytes()


def test_real_series_recompressed_same_payload():
    a = reference()
    b = gzip.compress(gzip.decompress(a), compresslevel=1, mtime=37)
    assert p.digest(a) != p.digest(b)
    report = p.diagnostics()
    p.compare_payload("mr03", "on", a, b, report)
    assert report["recompressed"] == report["payloads_identical"] == 1
    assert report["changed"] == 0


def test_small_writer_difference_recorded_not_ignored():
    a = reference()
    data = json.loads(gzip.decompress(a))
    data["Nc"][1]["metrics"]["writer"]["N"] += 5.3e-23
    stats = p.diagnostics()
    p.compare_payload("mr03", "on", a, gzip.compress(p.serialize(data)), stats)
    assert stats["changed"] == 1 and stats["max_abs"] == 5.3e-23
    assert not stats["payloads_identical"]


@pytest.mark.parametrize("bad", ("writer", "missing", "extra", "type", "NaN",
                                  "score", "cell", "operation", "state", "ledger", "off"))
def test_fail_closed(bad):
    original = json.loads(gzip.decompress(reference()))
    data = deepcopy(original)
    row = data["Nc"][1]
    diag = row["metrics"]["writer"]
    if bad == "writer":
        diag["N"] += 1.01e-12
    if bad == "missing":
        del diag["attractant"]
    if bad == "extra":
        diag["rho"] = 0.
    if bad == "type":
        diag["N"] = False
    if bad == "NaN":
        diag["N"] = float("nan")
    if bad == "score":
        row["metrics"]["delta"][0] += 1e-18
    if bad == "cell":
        row["LR"]["m"][0][4] += 1e-17
    if bad == "operation":
        row["LR"]["terms"]["write"][0] += 1e-17
    if bad == "state":
        row["RL"]["npz"] = "0"*64
    if bad == "ledger":
        row["LR"]["ledger_sha256"] = "0"*64
    if bad == "off":
        diag["N"] += 5e-23
    with pytest.raises(ValueError):
        p.compare_series("mr03", "off" if bad=="off" else "on", original, data, p.diagnostics())
