"""CLI tests for dtc_delete.py guards, validation and dedupe (audit A1, A3-A5).

Run the real CLI via subprocess against a synthetic 850 KB dump with known
geometry, plus the real stock.bin for the baseline-refusal check.
"""

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
CLI = ROOT / "dtc_delete.py"
STAT_HI = 0xCE85C
MAIN_LO = 0xCD740
CODE_LO = 0xCDE72
STAT_LO = 0xCE742


@pytest.fixture(autouse=True)
def protect_stock():
    """The RED run of test_refuses_baseline_targets — before the CLI guard
    existed — executed the deletion and overwrote the real stock.bin with the
    synthetic fixture (2026-12-25 14:03). Never again: snapshot the baseline
    and restore it if any test run touches it."""
    stock = ROOT / "stock.bin"
    before = stock.read_bytes()
    yield
    if stock.read_bytes() != before:
        stock.write_bytes(before)  # recovery write; file was already clobbered
        pytest.fail("stock.bin was modified during a test run — restored")


def make_bin(path: Path) -> Path:
    """Synthetic dump: main code 0402 at MAIN_LO, dense 4159 at CODE_LO with
    a nonzero status byte."""
    data = bytearray(850_000)
    data[MAIN_LO:MAIN_LO + 2] = bytes((0x04, 0x02))
    data[CODE_LO:CODE_LO + 2] = bytes((0x41, 0x59))
    data[STAT_LO] = 0x06
    path.write_bytes(bytes(data))
    return path


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(CLI), *args],
                          capture_output=True, text=True)


def test_refuses_to_overwrite_the_input(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    before = bin_path.read_bytes()
    result = run(str(bin_path), str(bin_path), "4159")
    assert result.returncode == 2
    assert "input" in (result.stderr + result.stdout).lower()
    assert bin_path.read_bytes() == before


def test_refuses_baseline_targets(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    stock = ROOT / "stock.bin"
    before = stock.read_bytes()
    result = run(str(bin_path), str(stock), "4159")
    assert result.returncode == 2
    assert stock.read_bytes() == before


def test_rejects_invalid_code_arguments(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    result = run(str(bin_path), str(tmp_path / "out.bin"), "12")
    assert result.returncode == 2
    assert "4-hex" in result.stderr


def test_missing_list_argument_is_friendly(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    result = run(str(bin_path), str(tmp_path / "out.bin"), "--list")
    assert result.returncode == 2
    assert "--list" in result.stderr


def test_refuses_short_input(tmp_path: Path):
    """Review #2: a short file must be refused before scan() touches u16
    (today: raw IndexError traceback)."""
    inp = tmp_path / "short.bin"
    inp.write_bytes(b"\x00" * 100)
    result = run(str(inp), str(tmp_path / "out.bin"), "4159")
    assert result.returncode == 2
    assert "smaller than the DTC regions" in result.stderr


def test_refuses_non_edc_input(tmp_path: Path):
    """Review #2: right size but empty DTC regions -> meaningless output
    must be refused, not processed silently."""
    inp = tmp_path / "empty.bin"
    inp.write_bytes(b"\x00" * (STAT_HI + 1))
    result = run(str(inp), str(tmp_path / "out.bin"), "4159")
    assert result.returncode == 2
    assert "no codes in the DTC regions" in result.stderr


def test_missing_list_file_exits_2(tmp_path: Path):
    """Review #4: --list on a missing file must exit 2 with a message,
    not an unhandled FileNotFoundError traceback."""
    bin_path = make_bin(tmp_path / "in.bin")
    result = run(str(bin_path), str(tmp_path / "out.bin"),
                 "--list", str(tmp_path / "nope.txt"))
    assert result.returncode == 2
    assert "Cannot read list file" in result.stderr


def test_refuses_existing_output(tmp_path: Path):
    """Nit 17: an existing output file must not be silently overwritten."""
    bin_path = make_bin(tmp_path / "in.bin")
    out = tmp_path / "out.bin"
    out.write_bytes(b"existing")
    result = run(str(bin_path), str(out), "4159")
    assert result.returncode == 2
    assert "Refusing to overwrite existing file" in result.stderr
    assert out.read_bytes() == b"existing"


def test_force_overwrites_output(tmp_path: Path):
    """--force is the deliberate escape hatch for re-running a delete."""
    bin_path = make_bin(tmp_path / "in.bin")
    out = tmp_path / "out.bin"
    out.write_bytes(b"existing")
    result = run(str(bin_path), str(out), "4159", "--force")
    assert result.returncode == 0
    assert out.read_bytes() != b"existing"


def test_already_disabled_dense_is_noop(tmp_path: Path):
    """Review #3: deleting an already-hidden dense code must report NOOP
    and not count as a delete (GUI toggle_dense returns False for the same
    case — the two tools must agree)."""
    bin_path = make_bin(tmp_path / "in.bin")      # 4159 status 0x06
    out1 = tmp_path / "out1.bin"
    r1 = run(str(bin_path), str(out1), "4159")
    assert r1.returncode == 0
    assert "DENSE" in r1.stdout
    assert "1 deleted" in r1.stdout
    out2 = tmp_path / "out2.bin"
    r2 = run(str(out1), str(out2), "4159")        # re-run on the output
    assert r2.returncode == 0
    assert "NOOP" in r2.stdout
    assert "already 0x00" in r2.stdout
    assert "0 deleted" in r2.stdout
    # dry run on the already-hidden code: nothing "would delete"
    r3 = run(str(out1), str(tmp_path / "out3.bin"), "4159", "--dry-run")
    assert r3.returncode == 0
    assert "NOOP" in r3.stdout
    assert "0 would delete" in r3.stdout


def test_deletes_and_dedupes(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    out = tmp_path / "out.bin"
    result = run(str(bin_path), str(out), "4159", "4159")
    assert result.returncode == 0
    assert "DUP" in result.stdout
    data = out.read_bytes()
    assert data[STAT_LO] == 0                      # status cleared once
    assert data[CODE_LO:CODE_LO + 2] == bytes((0x41, 0x59))  # code intact