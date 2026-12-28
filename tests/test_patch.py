"""Patch-file mode tests for dtc_delete.py (--emit-patch / --apply-patch).

Run the real CLI via subprocess against the same synthetic 850 KB fixture as
test_cli.py (main 0402 at MAIN_LO, dense 4159 at CODE_LO, status 0x06 at
STAT_LO), plus stock.bin for the round-trip anchor. Baselines are only ever
read, never written (protect fixtures restore anything touched).
"""

import hashlib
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
    """Same net as test_cli.py: stock.bin is a baseline, never written."""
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


# --- Task 1: --emit-patch ---------------------------------------------------

def test_emit_patch_writes_expected_lines(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    patch = tmp_path / "p.patch"
    out = tmp_path / "out.bin"
    result = run(str(bin_path), str(out), "4159", "0402",
                 "--emit-patch", str(patch))
    assert result.returncode == 0, result.stderr
    text = patch.read_text()
    assert "# DTC-delete patch v1" in text
    md5 = hashlib.md5(bin_path.read_bytes()).hexdigest()
    assert f"md5 {md5}" in text
    assert "# 3 changes" in text
    assert "0CE742 06 00" in text          # dense status clear
    assert "4159 dense status-clear" in text
    assert "0CD740 04 00" in text          # main zero, byte 1
    assert "0CD741 02 00" in text          # main zero, byte 2
    assert "0402 main zero" in text
    # The output bin matches the fixture with both deletions applied.
    expected = bytearray(bin_path.read_bytes())
    expected[STAT_LO] = 0x00
    expected[MAIN_LO] = expected[MAIN_LO + 1] = 0x00
    assert out.read_bytes() == bytes(expected)


def test_emit_patch_dry_run_writes_nothing(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    patch = tmp_path / "p.patch"
    out = tmp_path / "out.bin"
    result = run(str(bin_path), str(out), "4159", "0402",
                 "--emit-patch", str(patch), "--dry-run")
    assert result.returncode == 0, result.stderr
    assert not patch.exists()
    assert not out.exists()
    assert "0CE742 06 00" in result.stdout
    assert "not written" in result.stdout


def test_emit_patch_refuses_existing_path(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    patch = tmp_path / "p.patch"
    patch.write_text("old content\n")
    out = tmp_path / "out.bin"
    result = run(str(bin_path), str(out), "4159", "--emit-patch", str(patch))
    assert result.returncode == 2
    assert "patch" in result.stderr.lower()
    assert patch.read_text() == "old content\n"
    assert not out.exists()
    # --force overwrites both.
    result = run(str(bin_path), str(out), "4159", "--emit-patch", str(patch),
                 "--force")
    assert result.returncode == 0, result.stderr
    assert "# DTC-delete patch v1" in patch.read_text()


def test_emit_patch_unwritable_path_exits_2(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    out = tmp_path / "out.bin"
    result = run(str(bin_path), str(out), "4159",
                 "--emit-patch", str(tmp_path / "no-dir" / "p.patch"))
    assert result.returncode == 2
    assert "Cannot write patch" in result.stderr


def test_emit_patch_needs_argument(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    result = run(str(bin_path), str(tmp_path / "out.bin"), "4159",
                 "--emit-patch")
    assert result.returncode == 2
    assert "--emit-patch" in result.stderr


# --- Task 2: --apply-patch --------------------------------------------------

def test_apply_patch_reproduces_direct_run(tmp_path: Path):
    """Round-trip anchor: a patch emitted from stock.bin, applied to stock,
    reproduces the direct CLI run byte-for-byte."""
    stock = ROOT / "stock.bin"
    patch, direct = tmp_path / "p.patch", tmp_path / "direct.bin"
    r = run(str(stock), str(direct), "4159", "0402",
            "--emit-patch", str(patch))
    assert r.returncode == 0, r.stderr
    applied = tmp_path / "applied.bin"
    r = run("--apply-patch", str(patch), str(stock), str(applied))
    assert r.returncode == 0, r.stderr
    assert applied.read_bytes() == direct.read_bytes()


def test_apply_patch_already_applied(tmp_path: Path):
    """Applying an emitted patch to the already-edited bin: every line is
    ALREADY-APPLIED, output is still written and equals its input."""
    bin_path = make_bin(tmp_path / "in.bin")
    # Keep a second main code so the edited copy still passes the geometry
    # gate (zeroing 0402 would otherwise empty the synthetic main region).
    data = bytearray(bin_path.read_bytes())
    data[MAIN_LO + 20:MAIN_LO + 22] = bytes((0x12, 0x34))
    bin_path.write_bytes(bytes(data))
    patch, out1 = tmp_path / "p.patch", tmp_path / "out1.bin"
    r = run(str(bin_path), str(out1), "4159", "0402",
            "--emit-patch", str(patch))
    assert r.returncode == 0, r.stderr
    out2 = tmp_path / "out2.bin"
    r = run("--apply-patch", str(patch), str(out1), str(out2))
    assert r.returncode == 0, r.stderr
    assert "ALREADY-APPLIED" in r.stdout
    assert "0 applied, 3 already-applied" in r.stdout
    assert out2.read_bytes() == out1.read_bytes()


def test_apply_patch_mismatch_aborts_and_writes_nothing(tmp_path: Path):
    """Two divergent bytes -> exit 2, both offsets listed, no output file."""
    bin_path = make_bin(tmp_path / "in.bin")
    patch = tmp_path / "p.patch"
    r = run(str(bin_path), str(tmp_path / "out1.bin"), "4159", "0402",
            "--emit-patch", str(patch))
    assert r.returncode == 0, r.stderr
    fresh = tmp_path / "fresh.bin"
    data = bytearray(bin_path.read_bytes())
    data[STAT_LO] = 0x07          # was 0x06
    data[MAIN_LO] = 0x05          # was 0x04
    fresh.write_bytes(bytes(data))
    out = tmp_path / "out.bin"
    r = run("--apply-patch", str(patch), str(fresh), str(out))
    assert r.returncode == 2
    assert "0CE742" in r.stderr and "0CD740" in r.stderr
    assert not out.exists()


def test_apply_patch_dry_run_writes_nothing(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    patch = tmp_path / "p.patch"
    r = run(str(bin_path), str(tmp_path / "out1.bin"), "4159", "0402",
            "--emit-patch", str(patch))
    assert r.returncode == 0, r.stderr
    out = tmp_path / "out.bin"
    r = run("--apply-patch", str(patch), str(bin_path), str(out), "--dry-run")
    assert r.returncode == 0, r.stderr
    assert not out.exists()
    assert "0CE742" in r.stdout