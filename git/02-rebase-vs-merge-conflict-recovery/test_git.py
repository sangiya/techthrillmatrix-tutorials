import subprocess
from pathlib import Path

DEMO = Path(__file__).with_name("demo.sh")
OUT = subprocess.run(["bash", str(DEMO)], text=True,
                     capture_output=True, check=True).stdout


def test_merge_has_two_parents():
    lines = OUT.splitlines()
    line = [x for x in lines if "parents:" in x][0]
    # the word, and two parents
    assert len(line.split()) == 3


def test_rebase_is_one_line():
    log = OUT.split("--- go back")[1].split("Updating")[0]
    assert "|" not in log                # no second lane
    assert log.index("Add coffee") < log.index("Add hours")


def test_conflict_and_reflog():
    assert "<<<<<<< HEAD" in OUT
    assert OUT.strip().endswith("Tea 4")
