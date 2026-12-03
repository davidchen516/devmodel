import subprocess
import sys

from devmodel import __version__


def test_cli_mean():
    out = subprocess.run(
        [sys.executable, "-m", "devmodel", "--stat", "mean", "1", "2", "3"],
        capture_output=True,
        text=True,
    )
    assert out.returncode == 0
    assert out.stdout.strip() == "2.0"


def test_cli_version():
    out = subprocess.run(
        [sys.executable, "-m", "devmodel", "--version"],
        capture_output=True,
        text=True,
    )
    assert out.returncode == 0
    assert out.stdout.strip() == f"devmodel {__version__}"
    assert out.stderr == ""


def test_cli_version_with_stat_and_values():
    out = subprocess.run(
        [
            sys.executable,
            "-m",
            "devmodel",
            "--stat",
            "median",
            "--version",
            "1",
            "2",
            "3",
        ],
        capture_output=True,
        text=True,
    )
    assert out.returncode == 0
    assert out.stdout.strip() == f"devmodel {__version__}"


def test_cli_median_unaffected():
    out = subprocess.run(
        [sys.executable, "-m", "devmodel", "--stat", "median", "1", "2", "3"],
        capture_output=True,
        text=True,
    )
    assert out.returncode == 0
    assert out.stdout.strip() == "2.0"


def test_cli_mode():
    out = subprocess.run(
        [sys.executable, "-m", "devmodel", "--stat", "mode", "1", "2", "2", "3"],
        capture_output=True,
        text=True,
    )
    assert out.returncode == 0
    assert out.stdout.strip() == "[2]"


def test_cli_mode_tie():
    out = subprocess.run(
        [sys.executable, "-m", "devmodel", "--stat", "mode", "1", "1", "2", "2"],
        capture_output=True,
        text=True,
    )
    assert out.returncode == 0
    assert out.stdout.strip() == "[1, 2]"


def test_cli_mode_single_value():
    out = subprocess.run(
        [sys.executable, "-m", "devmodel", "--stat", "mode", "5"],
        capture_output=True,
        text=True,
    )
    assert out.returncode == 0
    assert out.stdout.strip() == "[5]"


def test_cli_mode_fractional_values():
    out = subprocess.run(
        [sys.executable, "-m", "devmodel", "--stat", "mode", "1.5", "1.5", "2"],
        capture_output=True,
        text=True,
    )
    assert out.returncode == 0
    assert out.stdout.strip() == "[1.5]"


def test_cli_missing_values_still_errors():
    out = subprocess.run(
        [sys.executable, "-m", "devmodel"],
        capture_output=True,
        text=True,
    )
    assert out.returncode == 2
    assert "at least one value is required" in out.stderr
