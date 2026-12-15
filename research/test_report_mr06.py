from shutil import copytree

import pytest

from research.report_mr06 import REFERENCE, report


def test_reconstruct_all_endpoints():
    assert len(list(report())) == 24


@pytest.mark.parametrize("filename", ["73125101.csv", "73125106.json.gz", "inventory.json"])
def test_corrupt_observations(tmp_path, filename):
    work = tmp_path/"paired"
    copytree(REFERENCE, work)
    path = work/filename
    if filename.endswith(".csv"):
        lines = path.read_text().splitlines()
        fields = lines[7].split(",")
        fields[6] = "0.025"
        lines[7] = ",".join(fields)
        path.write_text("\n".join(lines)+"\n")
    elif filename.endswith(".gz"):
        path.write_bytes(path.read_bytes()[:-15])
    else:
        path.write_text(path.read_text().replace('"complete"', '"pending"', 1))
    with pytest.raises((ValueError, EOFError)):
        list(report(work))
