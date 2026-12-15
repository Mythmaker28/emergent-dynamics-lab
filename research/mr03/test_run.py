import gzip
import json

import pytest

from research.mr00.pilot import DEV
from . import pilot, audit


def test_replay_corruption_and_refusal(tmp_path, monkeypatch):
    eng = pilot.cc.build(pilot.cc.MEM_INTACT)
    a = pilot.cc.seed_world(DEV)
    for _ in range(4):
        a = eng.step(a)
    from .test_design import fixture
    pair = fixture()
    for s in pair:
        s.step = 844
    monkeypatch.setattr(pilot, "start", lambda *args: (pilot.dumps(eng, a, DEV), pilot.coordinates(a), pair))
    monkeypatch.setattr(audit, "start", pilot.start)
    plan = dict(pilot.benchmark(), steps=1)
    path = tmp_path / "run"
    pilot.run(plan, path)
    audit.audit(path, plan)
    with pytest.raises(FileExistsError):
        pilot.run(plan, path)
    f = path/f"{DEV}-on.json.gz"
    data = json.loads(gzip.decompress(f.read_bytes()))
    data["Nc"][1]["LR"]["terms"]["write"][0] += 1e-8
    with pytest.raises(ValueError, match="cumulative"):
        audit.verify(data, "on", 1)
    f.write_bytes(gzip.compress(b"{}"))
    with pytest.raises(ValueError, match="series digest"):
        audit.audit(path, plan)


def test_cap(tmp_path):
    p = tmp_path / "cap"
    with pytest.raises(RuntimeError, match="storage"):
        pilot.run(dict(pilot.benchmark(), max_bytes=1024), p)
    assert "STOP" in (p / "inventory.json").read_text()
