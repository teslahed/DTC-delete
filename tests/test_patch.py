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
    # No orphan output: the failed patch write rolls the output back.
    assert not out.exists()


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


# --- Task 3: parse rejections & guard hardening -----------------------------

VALID_PATCH = "# DTC-delete patch v1\n0CE742 06 00\n0CD740 04 00\n0CD741 02 00\n"


def write_patch(tmp_path: Path, text: str) -> Path:
    p = tmp_path / "hand.patch"
    p.write_text(text)
    return p


@pytest.mark.parametrize("body, needle", [
    ("0CE742 06 00\n", "v1"),                    # missing version header
    ("# DTC-delete patch v1\n0CE742 06\n", "malformed"),   # short line
    ("# DTC-delete patch v1\n0CE742 0G 00\n", "malformed"),  # bad hex
    ("# DTC-delete patch v1\n0CE742 06 06\n", "old == new"),
    ("# DTC-delete patch v1\n0CE742 06 00\n0CE742 05 00\n", "duplicate"),
    ("# DTC-delete patch v2\n0CE742 06 00\n", "version"),
    ("0CE742 06 00\n# DTC-delete patch v1\n", "header"),   # header not first
])
def test_apply_patch_rejects_bad_format(tmp_path: Path, body: str, needle: str):
    bin_path = make_bin(tmp_path / "in.bin")
    patch = write_patch(tmp_path, body)
    out = tmp_path / "out.bin"
    r = run("--apply-patch", str(patch), str(bin_path), str(out))
    assert r.returncode == 2
    assert needle in r.stderr.lower()
    assert not out.exists()


def test_apply_patch_rejects_offset_beyond_bin(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    patch = write_patch(tmp_path, "# DTC-delete patch v1\nFFF000 00 FF\n")
    out = tmp_path / "out.bin"
    r = run("--apply-patch", str(patch), str(bin_path), str(out))
    assert r.returncode == 2
    assert "beyond end of bin" in r.stderr
    assert not out.exists()


def test_apply_patch_ignores_comment_tokens(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    patch = write_patch(tmp_path,
                        "# DTC-delete patch v1\n0CE742 06 00  # zz zz zz\n")
    out = tmp_path / "out.bin"
    r = run("--apply-patch", str(patch), str(bin_path), str(out))
    assert r.returncode == 0, r.stderr
    data = bytearray(out.read_bytes())
    assert data[STAT_LO] == 0x00


def test_apply_patch_refuses_baseline_and_existing_outputs(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    patch = write_patch(tmp_path, VALID_PATCH)
    stock = ROOT / "stock.bin"
    before = stock.read_bytes()
    r = run("--apply-patch", str(patch), str(bin_path), str(stock))
    assert r.returncode == 2
    assert "baseline" in r.stderr.lower()
    assert stock.read_bytes() == before
    # Existing output without --force refused; with --force it proceeds.
    out = tmp_path / "out.bin"
    out.write_bytes(b"x")
    r = run("--apply-patch", str(patch), str(bin_path), str(out))
    assert r.returncode == 2
    assert out.read_bytes() == b"x"
    r = run("--apply-patch", str(patch), str(bin_path), str(out), "--force")
    assert r.returncode == 0, r.stderr
    assert bytearray(out.read_bytes())[STAT_LO] == 0x00


def test_apply_patch_geometry_gate(tmp_path: Path):
    empty = tmp_path / "empty.bin"
    empty.write_bytes(bytes(850_000))
    patch = write_patch(tmp_path, VALID_PATCH)
    out = tmp_path / "out.bin"
    r = run("--apply-patch", str(patch), str(empty), str(out))
    assert r.returncode == 2
    assert "not a valid edc16" in (r.stderr + r.stdout).lower()


def test_apply_patch_empty_patch_copies_input(tmp_path: Path):
    """Header-only patch: zero changes, output is a copy of the input."""
    bin_path = make_bin(tmp_path / "in.bin")
    patch = write_patch(tmp_path, "# DTC-delete patch v1\n")
    out = tmp_path / "out.bin"
    r = run("--apply-patch", str(patch), str(bin_path), str(out))
    assert r.returncode == 0, r.stderr
    assert "0 applied, 0 already-applied" in r.stdout
    assert out.read_bytes() == bin_path.read_bytes()


def test_apply_patch_dry_run_mismatch_aborts(tmp_path: Path):
    """Dry run still surfaces mismatches (exit 2) and writes nothing."""
    bin_path = make_bin(tmp_path / "in.bin")
    data = bytearray(bin_path.read_bytes())
    data[STAT_LO] = 0x07
    fresh = tmp_path / "fresh.bin"
    fresh.write_bytes(bytes(data))
    patch = write_patch(tmp_path, VALID_PATCH)
    out = tmp_path / "out.bin"
    r = run("--apply-patch", str(patch), str(fresh), str(out), "--dry-run")
    assert r.returncode == 2
    assert "0CE742" in r.stderr
    assert not out.exists()


def test_apply_patch_rejects_codes_and_emit(tmp_path: Path):
    bin_path = make_bin(tmp_path / "in.bin")
    patch = write_patch(tmp_path, VALID_PATCH)
    out = tmp_path / "out.bin"
    r = run("--apply-patch", str(patch), str(bin_path), str(out), "4159")
    assert r.returncode == 2
    assert "cannot be combined" in r.stderr.lower()
    r = run("--apply-patch", str(patch), str(bin_path), str(out),
            "--emit-patch", str(tmp_path / "q.patch"))
    assert r.returncode == 2
    assert "cannot be combined" in r.stderr.lower()
    assert not out.exists()


def test_emit_patch_json_outputs_valid_json(tmp_path):
    """--json flag emits valid JSON patch to stdout (with --dry-run)."""
    bin_path = make_bin(tmp_path / "in.bin")
    result = run(str(bin_path), str(tmp_path / "out.bin"), "4159", 
                 "--emit-patch", str(tmp_path / "p.patch"), "--json", "--dry-run")
    assert result.returncode == 0
    import json
    data = json.loads(result.stdout)
    assert data["version"] == 1
    assert "source_md5" in data
    assert isinstance(data["changes"], list)
    assert len(data["changes"]) == 1  # one change for 4159
    change = data["changes"][0]
    assert "offset" in change
    assert "old" in change
    assert "new" in change
    assert "comment" in change


def test_apply_patch_reports_already_applied_count(tmp_path):
    """Applying a patch twice shows summary: 0 applied, 1 already-applied."""
    bin_path = make_bin(tmp_path / "in.bin")
    out1 = tmp_path / "out1.bin"
    patch = tmp_path / "p.patch"
    # First apply: creates the patch
    r1 = run(str(bin_path), str(out1), "4159", "--emit-patch", str(patch))
    assert r1.returncode == 0
    # Second apply: should report already-applied
    out2 = tmp_path / "out2.bin"
    r2 = run("--apply-patch", str(patch), str(out1), str(out2))
    assert r2.returncode == 0
    # Check output contains summary
    assert "already-applied" in r2.stdout.lower()
    assert "1" in r2.stdout  # count


def test_apply_patch_reports_mismatch_count(tmp_path):
    """Applying a patch with mismatched bytes aborts and reports mismatch count."""
    bin_path = make_bin(tmp_path / "in.bin")
    out1 = tmp_path / "out1.bin"
    patch = tmp_path / "p.patch"
    r1 = run(str(bin_path), str(out1), "4159", "--emit-patch", str(patch))
    assert r1.returncode == 0
    # Read the generated patch to find the actual offset, then corrupt it
    patch_text = patch.read_text()
    # Find the change line and modify the old byte
    lines = patch_text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("0C") and " 06 00" in line:
            # Change old byte from 06 to 07
            lines[i] = line.replace(" 06 00", " 07 00")
            break
    patch.write_text("\n".join(lines) + "\n")
    # Apply to FRESH input (not out1 which already has the change)
    fresh = make_bin(tmp_path / "fresh.bin")
    out2 = tmp_path / "out2.bin"
    r2 = run("--apply-patch", str(patch), str(fresh), str(out2))
    assert r2.returncode == 2
    assert "mismatch" in r2.stderr.lower()
    assert not out2.exists()  # nothing written on mismatch


def test_emit_patch_dry_run_shows_change_count(tmp_path):
    """--emit-patch --dry-run shows change count in patch header."""
    bin_path = make_bin(tmp_path / "in.bin")
    result = run(str(bin_path), str(tmp_path / "out.bin"), "4159", 
                 "--emit-patch", str(tmp_path / "p.patch"), "--dry-run")
    assert result.returncode == 0
    assert "1 changes" in result.stdout or "1 changes" in result.stderr