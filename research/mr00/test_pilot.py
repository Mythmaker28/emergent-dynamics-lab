import json

import numpy as np
import pytest

from .audit import audit
from .checkpoint import MEM_OFF
from .comparison import intervene
from .ledger import observe
from .pilot import DEV, RAW, code, environment, run
from .source import cc


def fixture():
    return dict(code=code(), environment=environment(), seeds=[DEV], warmup=9,
                horizon=1, seconds=60, max_bytes=80_000_000)


def test_archive_replay_and_refuse_overwrite(tmp_path):
    plan = fixture()
    run(plan, tmp_path / "test")
    path = tmp_path / "test"
    assert audit(path, path / RAW, plan)["verified_transitions"] == 4
    with pytest.raises(FileExistsError):
        run(plan, path)
    summary = path / f"{DEV}.json"
    record = json.loads(summary.read_bytes())
    record["checkpoint_sha256"] = "0"*64
    summary.write_text(json.dumps(record))
    with pytest.raises(ValueError):
        audit(path, path / RAW, plan)


def test_storage_stop_preserves_inventory(tmp_path):
    plan = fixture()
    plan.update(max_bytes=4096, seeds=[DEV, DEV + 1])
    path = tmp_path / "test"
    with pytest.raises(RuntimeError, match="storage"):
        run(plan, path)
    rows = json.loads((path / "inventory.json").read_text())
    assert rows[str(DEV)].startswith("STOP") and rows[str(DEV + 1)] == "pending"


def test_global_erase_after_writing():
    e = cc.build(cc.MEM_INTACT)
    s = cc.seed_world(DEV)
    for _ in range(4):
        s = e.step(s)
    assert np.all(s.Mf)
    s = intervene(s, np.ones_like(s.rho, dtype=bool), 1)
    for _ in range(4):
        s, log = observe(cc.build(MEM_OFF), s)
        assert not np.any(s.Mf)
        for k in ("rate", "preclip", "m_transport", "Mf_growth", "Mf_input", "m_final"):
            assert not np.any(log[k])
