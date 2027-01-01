# DTC-delete Improvements Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Implement 15 improvements across CLI UX, patch mode, GUI usability, testing, architecture, CI, and packaging — all derived from the bug audit.

**Architecture:** Incremental, TDD per feature. Each task is a self-contained slice: test → implement → verify → commit. No task depends on another's *behaviour* (only shared imports), so they can be done in any order. The largest refactor (extract `core.py`) is last.

**Tech Stack:** Python 3.10+, stdlib only (tkinter, csv, json, re, hashlib, datetime, subprocess). Tests: pytest. CI: GitHub Actions.

**Spec:** Derived from the audit in the conversation; no external spec file.

## Global Constraints

- Never modify `stock.bin` or the three reference bins in `bin/`.
- Throwaway probes go in `/tmp/opencode/` and are deleted after use.
- Always `--dry-run` before real runs; byte-diff output against input.
- Checksums are NEVER recomputed — banner must stay visible.
- `dtc_gui.py` never writes input files; save guard refuses input path and `stock.bin`.
- GUI core stays testable headless (importable without display).
- `dtc_delete.py`'s `delete()` signature/return must stay unchanged (GUI imports it).
- Dry-run writes nothing; existing save guards reused.
- All tests must pass (115 currently).
- `stock.bin` md5 anchor: `fee058eda980db535138662c1b489cc7` (read-only).

## Review Focus

1. **Patch apply with mixed already-applied/mismatch entries** — user must see a clear summary and nothing is written on mismatch.
2. **GUI multi-select with mixed enabled/disabled rows** — Disable must skip already-disabled, Enable must skip already-enabled; status message must reflect actual changes.
3. **CLI `--status` on codes not present in the file** — must report SKIP/NOOP consistently with `delete()`.
4. **Column sorting on name column with empty names** — empty strings must sort consistently (bottom or top, not crash).
5. **CI on a fresh clone** — must install nothing beyond stdlib, run `pytest -q`, and pass.

---

### Task 1: CLI `--status` flag (read-only code state)

**Files:**
- Modify: `dtc_delete.py`
- Test: `tests/test_cli.py`

**Interfaces:**
- Consumes: `scan()`, `delete(data, code, dry=True)` from same module
- Produces: new `--status` flag in `main()`, no output file written

- [ ] **Step 1: Write the failing test**

```python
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
```

- [ ] **Step 2: Run test to verify it fails**
- [ ] **Step 3: Implement `--status` in `dtc_delete.py`** — parse flag before file args, reuse `delete(..., dry=True)` logic, print per-code state, exit 0, write nothing.
- [ ] **Step 4: Run test to verify it passes**
- [ ] **Step 5: Commit**

---

### Task 2: GUI multi-select Disable/Enable

**Files:**
- Modify: `dtc_gui.py` (methods `disable`, `enable`)
- Test: `tests/test_gui_wiring.py`

**Interfaces:**
- Consumes: `toggle_main`, `toggle_dense`, `main_row_tags`, `dense_row_tags`, `self.rows`, `self.work`, `self.undo`
- Produces: `disable()`/`enable()` iterate `tree.selection()` instead of single item

- [ ] **Step 1: Write the failing test**

```python
def test_multi_select_disable_enables_all(app, tmp_path):
    a, gui, root = app
    a._load(str(ROOT / "stock.bin"))
    # select 3 dense rows
    for i in range(3):
        a.dense_tree.selection_add(str(i))
    a.active = "dense"
    a.disable()
    # all 3 should be disabled (pink tags)
    for i in range(3):
        assert "d" in a.dense_tree.item(str(i), "tags")[0]  # d0 or d1
    assert "3" in a.status_var.get()  # count in status

def test_multi_select_enable_restores_all(app):
    # ... select multiple disabled rows, enable, verify all restored to green bands
```

- [ ] **Step 2: Run test to verify it fails**
- [ ] **Step 3: Modify `disable()` and `enable()`** — loop over `self.main_tree.selection()` or `self.dense_tree.selection()`, aggregate counts, update status var.
- [ ] **Step 4: Run test to verify it passes**
- [ ] **Step 5: Commit**

---

### Task 3: GUI column sorting

**Files:**
- Modify: `dtc_gui.py` (`_make_table` and tree setup)
- Test: `tests/test_gui_wiring.py`

**Interfaces:**
- Consumes: `ttk.Treeview.heading` command callback
- Produces: clickable column headers that toggle asc/desc, stable sort on name (empty last)

- [ ] **Step 1: Write the failing test**

```python
def test_column_sort_click_toggles_order(app):
    a, gui, root = app
    a._load(str(ROOT / "stock.bin"))
    # click "code" header twice -> order toggles
    # click "name" header -> empty names at bottom
```

- [ ] **Step 2: Run test to verify it fails**
- [ ] **Step 3: Add `_sort_column(tree, col, descending)` helper and bind to headings** — use `tree.get_children()` to reorder items via `tree.move()`.
- [ ] **Step 4: Run test to verify it passes**
- [ ] **Step 5: Commit**

---

### Task 4: GUI filter by state (All / Enabled / Disabled radio buttons)

**Files:**
- Modify: `dtc_gui.py` (toolbar area, `_fill` method)
- Test: `tests/test_gui_wiring.py`

**Interfaces:**
- Consumes: `self.rows`, `self.work`, `self._fill`
- Produces: 3 radio buttons above search, `_fill` respects filter

- [ ] **Step 1: Write the failing test**

```python
def test_state_filter_enabled_only(app):
    a, gui, root = app
    a._load(str(ROOT / "stock.bin"))
    a.state_filter.set("enabled")
    a._fill("")
    # only rows with non-zero status (dense) / non-zero code (main) visible
```

- [ ] **Step 2: Run test to verify it fails**
- [ ] **Step 3: Add `state_filter` StringVar, radio buttons in toolbar, filter in `_fill`**
- [ ] **Step 4: Run test to verify it passes**
- [ ] **Step 5: Commit**

---

### Task 5: GUI export filtered view as CSV

**Files:**
- Modify: `dtc_gui.py` (button + handler)
- Test: `tests/test_gui_wiring.py`

**Interfaces:**
- Consumes: `format_table_csv`, `self.rows`, current filter/search state
- Produces: "Export CSV" button → file dialog → CSV written

- [ ] **Step 1: Write the failing test**

```python
def test_export_csv_writes_filtered_rows(app, tmp_path, monkeypatch):
    a, gui, root = app
    a._load(str(ROOT / "stock.bin"))
    monkeypatch.setattr(gui.filedialog, "asksaveasfilename", lambda **k: str(tmp_path / "out.csv"))
    a._export_csv()
    # file exists, has header + data rows matching current view
```

- [ ] **Step 2: Run test to verify it fails**
- [ ] **Step 3: Add `_export_csv` method and toolbar button** — iterate visible tree items, collect values, call `format_table_csv`.
- [ ] **Step 4: Run test to verify it passes**
- [ ] **Step 5: Commit**

---

### Task 6: CLI patch mode — JSON output option

**Files:**
- Modify: `dtc_delete.py` (`format_patch` → `format_patch_json`, `--json` flag)
- Test: `tests/test_patch.py`

**Interfaces:**
- Consumes: same change data as `format_patch`
- Produces: JSON string with version, source_md5, changes array

- [ ] **Step 1: Write the failing test**

```python
def test_emit_patch_json_outputs_valid_json(tmp_path):
    bin_path = make_bin(tmp_path / "in.bin")
    result = run(str(bin_path), str(tmp_path / "out.bin"), "4159", "--emit-patch", str(tmp_path / "p.patch"), "--json", "--dry-run")
    assert result.returncode == 0
    import json
    data = json.loads(result.stdout)
    assert data["version"] == 1
    assert "source_md5" in data
    assert isinstance(data["changes"], list)
```

- [ ] **Step 2: Run test to verify it fails**
- [ ] **Step 3: Add `format_patch_json` and `--json` flag** — when set, print JSON to stdout instead of text patch (or write to file if `--emit-patch` given).
- [ ] **Step 4: Run test to verify it passes**
- [ ] **Step 5: Commit**

---

### Task 7: Patch apply — summary counts for already-applied/mismatch

**Files:**
- Modify: `dtc_delete.py` (apply-patch block)
- Test: `tests/test_patch.py`

**Interfaces:**
- Consumes: `entries` from `parse_patch`, `data` bytearray
- Produces: printed summary `Applied N, already-applied M, mismatch K` before exit

- [ ] **Step 1: Write the failing test**

```python
def test_apply_patch_reports_already_applied_count(tmp_path, capsys):
    # create patch with 1 change, apply twice -> second run shows 0 applied, 1 already-applied
```

- [ ] **Step 2: Run test to verify it fails**
- [ ] **Step 3: Track `already` count, print summary before exit (success or mismatch abort)**
- [ ] **Step 4: Run test to verify it passes**
- [ ] **Step 5: Commit**

---

### Task 8: `dense_cluster_dtc_list.txt` count assertion at startup

**Files:**
- Modify: `dtc_gui.py` (`_dense_list_codes` or module load)
- Test: `tests/test_gui_core.py`

**Interfaces:**
- Consumes: `DENSE_LIST` path
- Produces: assertion/validation that len == 934, else clear error

- [ ] **Step 1: Write the failing test**

```python
def test_dense_list_has_934_entries():
    gui = load_gui()
    codes = gui._dense_list_codes()
    assert len(codes) == 934
```

- [ ] **Step 2: Run test to verify it fails** (will pass currently, but guards future corruption)
- [ ] **Step 3: Add assertion in `_dense_list_codes` or module-level check**
- [ ] **Step 4: Run test to verify it passes**
- [ ] **Step 5: Commit**

---

### Task 9: GitHub Actions CI workflow

**Files:**
- Create: `.github/workflows/ci.yml`
- Test: N/A (validated by push)

**Interfaces:**
- Consumes: `pytest`, Python 3.10+
- Produces: CI badge, automated test run on push/PR

- [ ] **Step 1: Create workflow file**

```yaml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: "3.10"}
      - run: python3 -m pytest -q
```

- [ ] **Step 2: Commit and push to trigger**
- [ ] **Step 3: Verify CI passes on GitHub**

---

### Task 10: Extract `core.py` shared primitives

**Files:**
- Create: `core.py`
- Modify: `dtc_delete.py`, `dtc_gui.py` (imports)
- Test: `tests/test_cli.py`, `tests/test_gui_core.py` (all must still pass)

**Interfaces:**
- Consumes: all shared functions (`scan`, `status_for`, `group_codes`, `delete`, `u16`, constants)
- Produces: `from core import ...` in both modules

- [ ] **Step 1: Move shared code to `core.py`** (constants, `u16`, `scan`, `status_for`, `group_codes`, `delete`, `CODE_RE`, `BASELINES`, `CHECKSUM_WARNING`)
- [ ] **Step 2: Update imports in `dtc_delete.py` and `dtc_gui.py`**
- [ ] **Step 3: Run full test suite**
- [ ] **Step 4: Commit**

---

### Task 11: `dtc_names.csv` build script (reproducible pipeline)

**Files:**
- Create: `tools/build_names.py`
- Test: N/A (manual verification)

**Interfaces:**
- Consumes: `../OBD data reader/dtc_notes.csv`, `../ECU map/MyPuppyD(v0.0.5)/user_messages/english.dtc`, `CodesErr.xml` (ISTA)
- Produces: `dtc_names.csv` with precedence: manual > ISTA > MyPuppyD

- [ ] **Step 1: Write script** reading the three sources, merging with documented precedence, writing CSV.
- [ ] **Step 2: Run and verify output matches current `dtc_names.csv` (789/998 named)**
- [ ] **Step 3: Commit**

---

### Task 12: Packaging — `pyproject.toml` with entry points

**Files:**
- Create: `pyproject.toml`
- Test: `pip install -e .` then `dtc-delete --help`, `dtc-gui --help`

**Interfaces:**
- Consumes: `dtc_delete:main`, `dtc_gui:main`
- Produces: installable package with console scripts

- [ ] **Step 1: Create `pyproject.toml`** with `[project]`, `[project.entry-points]`
- [ ] **Step 2: Test editable install**
- [ ] **Step 3: Commit**

---

### Task 13: CLI `--list-codes` diagnostic flag

**Files:**
- Modify: `dtc_delete.py`
- Test: `tests/test_cli.py`

**Interfaces:**
- Consumes: `scan()`, `build_main_rows`/`build_dense_rows` logic (or reuse from core)
- Produces: prints all codes with state, no output file

- [ ] **Step 1: Write the failing test**
- [ ] **Step 2: Implement** — similar to `--status` but loops all codes.
- [ ] **Step 3: Commit**

---

### Task 14: CLI patch dry-run summary counts

**Files:**
- Modify: `dtc_delete.py` (emit-patch dry-run block)
- Test: `tests/test_patch.py`

**Interfaces:**
- Consumes: simulated changes
- Produces: header line with change count in patch preview

- [ ] **Step 1: Write the failing test**
- [ ] **Step 2: Implement**
- [ ] **Step 3: Commit**

---

### Task 15: Keyboard shortcuts in GUI (Ctrl+D/E/Z)

**Files:**
- Modify: `dtc_gui.py` (bindings in `__init__`)
- Test: `tests/test_gui_wiring.py`

**Interfaces:**
- Consumes: `disable`, `enable`, `_undo_all`
- Produces: key bindings, documented in tooltip or status bar

- [ ] **Step 1: Write the failing test**
- [ ] **Step 2: Add `root.bind("<Control-d>", ...)` etc.**
- [ ] **Step 3: Commit**

---

Plan complete. Tasks 1-8 are high-priority quick wins; 9-15 are medium/low. Each task is independently testable and commitable.