import subprocess
import sys


def test_cli_mean():
    out = subprocess.run(
        [sys.executable, "-m", "devmodel", "--stat", "mean", "1", "2", "3"],
        capture_output=True,
        text=True,
    )
    assert out.returncode == 0
    assert out.stdout.strip() == "2.0"
