from shutil import copytree

import pytest

from research.report_mr05 import REFERENCE, report


def test_reconstruct_all_six_pairs():
    assert len(list(report())) == 12


@pytest.mark.parametrize("filename", ["73125101.csv", "73125106.json.gz", "inventory.json"])
def test_corrupt_observations(tmp_path, filename):
    work = tmp_path/"paired"
    copytree(REFERENCE, work)
    p = work/filename
    if filename.endswith(".csv"):
        lines = p.read_text().splitlines()
        fields = lines[7].split(",")
        fields[5] = "0.025"
        lines[7] = ",".join(fields)
        p.write_text("\n".join(lines)+"\n")
    elif filename.endswith(".gz"):
        p.write_bytes(p.read_bytes()[:-15])
    else:
        p.write_text(p.read_text().replace('"complete"', '"pending"', 1))
    with pytest.raises((ValueError, EOFError)):
        list(report(work))


def test_two_rates_reconstruct_known_pair():
    from research.report_mr05 import two_rates
    # r = 1/4 and 3/4, each providing 1/2 of the late response.
    assert two_rates(5/16, 1, 37/16) == (.25, .75)
    with pytest.raises(ValueError, match="variance"):
        two_rates(.25, 1, 3)
