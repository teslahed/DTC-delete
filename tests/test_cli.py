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


REF_NAMES = ("stage1-DPF-EGR-4159-YK10KMXremap.bin",
             "SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin",
             "stage1--YK10KMXorig.bin")


@pytest.fixture(autouse=True)
def protect_reference_bins():
    """Snapshot the three bin/ reference bins; restore any that a run
    touches. Hardcoded and loud on missing files — the safety net must not
    depend on the code it protects."""
    bins = [ROOT / "bin" / name for name in REF_NAMES]
    assert all(b.exists() for b in bins), "reference bins missing from bin/"
    before = {b: b.read_bytes() for b in bins}
    yield
    for b, data in before.items():
        if b.read_bytes() != data:
            b.write_bytes(data)  # recovery write; file was already clobbered
            pytest.fail(f"{b.name} was modified during a test run — restored")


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


def test_refuses_reference_bins_with_force(tmp_path: Path):
    """The bin/ move left BASELINES pointing at root paths that no longer
    exist, so --force (which skips the existing-file guard) could write over
    a reference bin. Pin the baseline guard on the real files."""
    bin_path = make_bin(tmp_path / "in.bin")
    ref = ROOT / "bin" / "stage1-DPF-EGR-4159-YK10KMXremap.bin"
    before = ref.read_bytes()
    result = run(str(bin_path), str(ref), "4159", "--force")
    assert result.returncode == 2
    assert "baseline" in result.stderr.lower()
    assert ref.read_bytes() == before


def test_rejects_invalid_code_arguments(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    result = run(str(bin_path), str(tmp_path / "out.bin"), "12")
    assert result.returncode == 2
    assert "4-hex" in result.stderr


def test_list_flag_is_gone(tmp_path: Path):
    """Whole-list mode was cut (surgical few-codes tool only): --list is now
    just an invalid code argument."""
    bin_path = make_bin(tmp_path / "in.bin")
    lst = tmp_path / "codes.txt"
    lst.write_text("4159\n")
    result = run(str(bin_path), str(tmp_path / "out.bin"), "--list", str(lst))
    assert result.returncode == 2
    assert "Invalid code" in result.stderr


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


def test_unwritable_output_exits_2(tmp_path: Path):
    """Bugcheck #1: output into a missing directory must exit 2 with a clean
    message, not an unhandled FileNotFoundError traceback (rc=1)."""
    bin_path = make_bin(tmp_path / "in.bin")
    out = tmp_path / "no_such_dir" / "out.bin"
    result = run(str(bin_path), str(out), "4159")
    assert result.returncode == 2
    assert "Traceback" not in result.stderr
    assert "Cannot write output" in result.stderr


def test_refuses_main_zeroed_dense_only_input(tmp_path: Path):
    """Bugcheck #3: the open gate must match the GUI's looks_like_edc16 —
    dense codes with a zeroed main region are not a valid EDC16 dump."""
    inp = tmp_path / "dense_only.bin"
    data = bytearray(850_000)
    data[CODE_LO:CODE_LO + 2] = bytes((0x41, 0x59))
    data[STAT_LO] = 0x06                            # main region left zeroed
    inp.write_bytes(bytes(data))
    result = run(str(inp), str(tmp_path / "out.bin"), "4159")
    assert result.returncode == 2
    assert "no codes in the DTC regions" in result.stderr


def test_status_flag_shows_code_state(tmp_path):
    """--status reports current state without modifying."""
    bin_path = make_bin(tmp_path / "in.bin")  # 4159 enabled, 0402 enabled
    out = tmp_path / "out.bin"
    # dense enabled
    result = run(str(bin_path), "--status", "4159")
    assert result.returncode == 0
    assert "DENSE" in result.stdout and "enabled" in result.stdout
    # main enabled
    result = run(str(bin_path), "--status", "0402")
    assert "MAIN" in result.stdout and "enabled" in result.stdout
    # not present
    result = run(str(bin_path), "--status", "1234")
    assert "SKIP" in result.stdout or "not present" in result.stdout
    # no output file created
    assert not out.exists()


def test_list_codes_flag_shows_all(tmp_path):
    """--list-codes prints all codes in the file with their state."""
    bin_path = make_bin(tmp_path / "in.bin")  # 4159 (dense), 0402 (main)
    result = run(str(bin_path), "--list-codes")
    assert result.returncode == 0
    assert "DENSE" in result.stdout
    assert "MAIN" in result.stdout
    assert "4159" in result.stdout
    assert "0402" in result.stdout
    # Should not write any output file
    out = tmp_path / "out.bin"
    assert not out.exists()