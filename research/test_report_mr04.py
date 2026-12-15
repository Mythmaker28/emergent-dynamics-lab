from shutil import copytree

import pytest

from research.report_mr04 import REFERENCE, read


def test_rebuild():
    assert len(read()) == 4*17*2


@pytest.mark.parametrize("filename", ["73125103.csv", "73125106.json.gz", "inventory.json"])
def test_corrupt_observations(tmp_path, filename):
    work = tmp_path/"paired"
    copytree(REFERENCE, work)
    p = work/filename
    if filename.endswith(".csv"):
        lines = p.read_text().splitlines()
        fields = lines[7].split(",")
        fields[4] = "0.025"
        lines[7] = ",".join(fields)
        p.write_text("\n".join(lines)+"\n")
    elif filename.endswith(".gz"):
        p.write_bytes(p.read_bytes()[:-15])
    else:
        p.write_text(p.read_text().replace('"complete"', '"pending"', 1))
    with pytest.raises((ValueError, EOFError)):
        read(work)
