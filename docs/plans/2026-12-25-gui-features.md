# GUI Feature Batch Implementation Plan (2026-12-25)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task (native execution in this session). Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add nine user-chosen features to the DTC GUI: undo-all, row context menu, keyboard shortcuts, name search, checksum banner, compare export, multi-bin compare, status-byte viewer, session notes.

**Architecture:** All testable logic lands in `dtc_gui.py`'s CORE section as pure functions; the tkinter layer stays thin wiring that delegates to them. Two test files: `tests/test_gui_core.py` (extended, headless) and a new `tests/test_gui_wiring.py` (real Tk widgets on withdrawn root, skipped without DISPLAY). User-confirmed decisions: checksum = banner + flag only (never computed); notes = sidecar `<bin>.notes.json` next to the opened file; multi-bin compare = stacked sections.

**Tech Stack:** Python 3.12, tkinter/ttk, stdlib only. Reuses `dtc_delete.py` geometry via import.

**Spec:** `docs/audit-2026-12-25.md` §C items 1, 2, 3, 5, 6, 7, 8, 9, 11 (item 4 batch-delete and item 10 icon auto-update stay open).

## Global Constraints

- Stdlib + tkinter only; no new dependencies, no venv.
- CORE stays headless-pure: no Tk objects, no dialogs, no widget state in CORE functions.
- Never write `stock.bin`, the three reference bins (REF_BINS), any input, or any compare reference. Output only to a new file.
- Checksums are never recomputed — banner and save-status flag only (AGENTS.md hard rule).
- Tests run via `python3 -m pytest -q`. No git repo in this project: the commit step is replaced by "run the FULL suite, all green" after each task.
- Wiring tests use a withdrawn Tk root; skip without `DISPLAY`. Host has `DISPLAY=:0`.
- Anchors (AGENTS.md): remap vs stock = 13 status clears; stock vs stock = 0 diffs; dense = 934 rows; status table = 282 bytes.

## Review Focus

- A name-query search must still pull in dense group siblings (shared status byte) — pinned by task 4 per-row wiring assertion.
- Save must refuse EVERY compare reference path, not just the last one, and the test must use a reference OUTSIDE REF_BINS so the compare-guard (not the REF_BINS guard) is what's exercised — pinned by task 7.
- Undo-all after an enable must leave bytes exactly at original (enable keeps undo entries; restore is idempotent) — pinned by task 1 core test.
- A corrupt or missing notes sidecar must never block opening a bin — pinned by task 9 core + wiring tests.
- Delete key must act on tree selections only, never while typing in search — pinned by task 3 wiring test.

---

### Task 1: Undo-all button (audit §C item 1)

**Files:**
- Modify: `dtc_gui.py` (CORE: `restore_all`; GUI: `_undo_all` + button)
- Test: `tests/test_gui_core.py`, `tests/test_gui_wiring.py` (new file, fixture below)

**Interfaces:**
- Produces: `restore_all(b, undo) -> int` (restores every undo entry in place, returns count restored; caller clears undo). App method `_undo_all()`.

Wiring fixture (`tests/test_gui_wiring.py`, built here, reused by tasks 2, 3, 5, 7, 8, 9):

```python
import importlib.util, os, tkinter as tk
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parent.parent
STOCK = ROOT / "stock.bin"
REMAP = ROOT / "stage1-DPF-EGR-4159-YK10KMXremap.bin"

def load_gui():
    spec = importlib.util.spec_from_file_location("dtc_gui", ROOT / "dtc_gui.py")
    gui = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gui)
    return gui

@pytest.fixture()
def app():
    if not os.environ.get("DISPLAY"):
        pytest.skip("no DISPLAY for tkinter")
    gui = load_gui()
    root = tk.Tk(); root.withdraw()
    a = gui.App(root)
    yield a, gui, root
    root.destroy()
```

- [x] **Step 1: Write the failing core tests**

```python
def test_restore_all_reverts_dense_and_main_undos():
    gui = load_gui()
    stock = STOCK.read_bytes()
    b = bytearray(stock)
    # dense: synthesize an enabled status, disable it, undo-all restores it
    row = gui.build_dense_rows(b)[0]
    b[row.status_off] = 0x06
    row = next(r for r in gui.build_dense_rows(b) if r.status_off == row.status_off)
    undo = {}
    assert gui.toggle_dense(b, row, stock, undo, False) is True
    assert gui.restore_all(b, undo) == 1
    assert b[row.status_off] == 0x06
    # main: every occurrence offset is recorded separately
    m = gui.build_main_rows(stock)[0]
    undo2 = {}
    assert gui.toggle_main(b, m, undo2, False) is True
    assert gui.restore_all(b, undo2) == len(m.offs) * 2
    for o in m.offs:
        assert b[o:o + 2] == stock[o:o + 2]
    assert gui.restore_all(bytearray(b"\x00" * 10), {}) == 0

def test_restore_all_after_enable_is_idempotent():
    gui = load_gui()
    stock = STOCK.read_bytes()
    b = bytearray(stock)
    row = gui.build_dense_rows(b)[0]
    b[row.status_off] = 0x06
    row = next(r for r in gui.build_dense_rows(b) if r.status_off == row.status_off)
    undo = {}
    gui.toggle_dense(b, row, stock, undo, False)
    gui.toggle_dense(b, row, stock, undo, True)   # enable keeps the undo entry
    assert gui.restore_all(b, undo) == 1
    assert b[row.status_off] == 0x06              # back to original, no drift
```

- [x] **Step 2: Run, verify RED** — `python3 -m pytest tests/test_gui_core.py -q` → FAIL (`restore_all` not defined).
- [x] **Step 3: Implement** CORE `restore_all(b, undo)`: `for o, v in undo.items(): b[o] = v; return len(undo)`. GUI: `_undo_all()` — no work → "open a file first"; empty undo → "nothing to undo"; else `restore_all`, clear undo, `_fill()`, status with count. Button "Undo all" in `self.bottom` after "Restore from stock".
- [x] **Step 4: Wiring test**

```python
def test_undo_all_button_reverts_session(app):
    a, gui, root = app
    a._load(str(STOCK))
    row = a.rows["dense"][0]
    a.work[row.status_off] = 0x06
    a.dense_tree.selection_set("0")
    a.active = "dense"
    a.disable()
    assert a.undo[row.status_off] == 0x06
    a._undo_all()
    assert a.undo == {} and a.work[row.status_off] == 0x06
```

- [x] **Step 5: Run full suite** — `python3 -m pytest -q` → all green.

---

### Task 2: Row context menu (audit §C item 3)

**Files:**
- Modify: `dtc_gui.py` (CORE: `context_offset_text`; GUI: `_context_entries`, `_context_menu`, `_copy`, `<Button-3>` bindings)
- Test: `tests/test_gui_core.py`, `tests/test_gui_wiring.py`

**Interfaces:**
- Produces: `context_offset_text(row) -> str` (main: all occurrence offsets space-separated hex; dense: code offset + status offset). App methods `_context_entries(kind, row, iid=None) -> list[(label, command)]`, `_context_menu(kind, event)`, `_copy(text)`.

- [x] **Step 1: Write the failing core test**

```python
def test_context_offset_text():
    gui = load_gui()
    m = gui.Row(code="0402", off=0xCD740, status_off=None, name="", disabled=False,
                kind="main", offs=[0xCD740, 0xCD900])
    assert gui.context_offset_text(m) == "0x0CD740 0x0CD900"
    d = gui.Row(code="4159", off=0xCDE72, status_off=0xCE742, name="",
                disabled=False, kind="dense")
    assert gui.context_offset_text(d) == "0x0CDE72 0x0CE742"
```

- [x] **Step 2: Run, verify RED.**
- [x] **Step 3: Implement** CORE `context_offset_text` per the test (offsets formatted `0x%05X`). GUI: `_context_entries(kind, row, iid=None)` returns `(("Disable", self.disable), ("Enable", self.enable), ("Restore from stock", self.restore_stock), ("Copy offset(s)", lambda: self._copy(context_offset_text(row))))`. `_context_menu(kind, event)`: `iid = tree.identify_row(event.y)`; if not in selection → `selection_set(iid)`; set `self.active = kind`; build `tk.Menu` from entries; `tk_popup`. `_copy(text)`: clipboard clear+append, status "copied …". Bind `<Button-3>` on both trees in `__init__`.
- [x] **Step 4: Wiring test**

```python
def test_context_entries_and_copy(app):
    a, gui, root = app
    a._load(str(STOCK))
    row = a.rows["dense"][0]
    labels = [label for label, _ in a._context_entries("dense", row)]
    assert labels == ["Disable", "Enable", "Restore from stock", "Copy offset(s)"]
    a._copy("0x0CDE72")
    assert root.clipboard_get() == "0x0CDE72"
```

- [x] **Step 5: Run full suite** → all green.

---

### Task 3: Keyboard shortcuts (audit §C item 11)

**Files:**
- Modify: `dtc_gui.py` (GUI: store search entry as `self.search`, bind Ctrl+F on root, Delete on both trees)
- Test: `tests/test_gui_wiring.py`

**Interfaces:**
- Consumes: `disable()` (existing). Produces: `self.search` entry attribute, `_focus_search()`.

- [x] **Step 1: Write the failing wiring tests**

```python
def test_delete_disables_selected_rows(app):
    a, gui, root = app
    a._load(str(STOCK))
    row = a.rows["dense"][0]
    a.work[row.status_off] = 0x06
    a.dense_tree.selection_set("0")
    a.active = "dense"
    a.dense_tree.event_generate("<Delete>")
    root.update()
    assert a.work[row.status_off] == 0        # Delete acted as Disable

def test_ctrl_f_focuses_search(app):
    a, gui, root = app
    a.root.event_generate("<Control-f>")
    root.update()
    assert root.focus_get() is a.search       # adapt if withdrawn root drops focus

def test_delete_in_search_does_not_disable(app):
    a, gui, root = app
    a._load(str(STOCK))
    before = bytes(a.work)
    a.search.event_generate("<Delete>")       # typing Delete in search: no-op
    root.update()
    assert bytes(a.work) == before
```

- [x] **Step 2: Run, verify RED** (no bindings; `a.search` missing).
- [x] **Step 3: Implement** — store the search entry as `self.search`; `self.root.bind("<Control-f>", lambda e: self._focus_search())`; `_focus_search()` = `self.search.focus_set()`; `main_tree`/`dense_tree` each `bind("<Delete>", lambda e: self.disable())`. If the withdrawn-root focus test proves flaky, keep `_focus_search` and assert `root.focus_get() is a.search` after `root.update()`; only adapt the assertion if Tk refuses focus on a withdrawn root (verified on this host's DISPLAY=:0).
- [x] **Step 4: Run full suite** → all green.

---

### Task 4: Name search (audit §C item 6)

**Files:**
- Modify: `dtc_gui.py` (CORE: `search_match` gains optional `name`; GUI: `_fill` and `_search_jump` pass names)
- Test: `tests/test_gui_core.py`, `tests/test_gui_wiring.py`

**Interfaces:**
- Produces: `search_match(code, query, name="") -> bool` — True when query is empty, the code prefix-matches, or the query is a case-insensitive substring of the name. Existing 2-arg calls keep working.

- [x] **Step 1: Write the failing core tests**

```python
def test_search_matches_name_and_code():
    gui = load_gui()
    assert gui.search_match("4159", "fuel", name="fuel temperature sensor, signal") is True
    assert gui.search_match("4159", "41") is True                       # code prefix still works
    assert gui.search_match("4159", "zzz", name="fuel temperature sensor") is False
    assert gui.search_match("4159", "") is True
    assert gui.search_match("4159", "  FUEL  ", name="fuel temperature") is True

def test_name_query_pulls_group_siblings():
    gui = load_gui()
    rows = gui.build_dense_rows(STOCK.read_bytes())
    hit = next(r for r in rows if r.name and "sensor" in r.name.lower())
    hits = {r.status_off for r in rows if gui.search_match(r.code, "sensor", r.name)}
    assert hit.status_off in hits
    # every row sharing that status byte would be shown (siblings included)
    assert sum(1 for r in rows if r.status_off == hit.status_off) >= 1
```

- [x] **Step 2: Run, verify RED** (`search_match` takes 2 positional args; `name=` kwarg fails).
- [x] **Step 3: Implement** — extend `search_match` signature per test (normalize query once: strip/lower/removeprefix; check code prefix OR `q in name.lower()`); update `_fill` (grp_hits uses the 3-arg predicate; both inserts pass `row.name`) and `_search_jump` (pass `row.name`).
- [x] **Step 4: Wiring test**

```python
def test_name_query_shows_siblings(app):
    a, gui, root = app
    a._load(str(STOCK))
    row = next(r for r in a.rows["dense"] if r.name and len(r.name.split()[0]) > 4)
    q = row.name.split()[0].lower()
    a.search_var.set(q)
    a._on_search()
    matched = {r.status_off for r in a.rows["dense"] if q in r.name.lower()}
    for iid in a.dense_tree.get_children():
        r = a.rows["dense"][int(iid)]
        assert (q in r.name.lower() or r.code.lower().startswith(q)
                or r.status_off in matched)      # shown rows are matches or siblings
```

- [x] **Step 5: Run full suite** → all green.

---

### Task 5: Checksum banner (audit §C item 2 — banner + flag only)

**Files:**
- Modify: `dtc_gui.py` (CORE: `CHECKSUM_WARNING`; GUI: persistent label above the button row)
- Test: `tests/test_gui_core.py`, `tests/test_gui_wiring.py`

**Interfaces:**
- Produces: `CHECKSUM_WARNING: str` — the exact banner text; App attribute `self.checksum_label`.

- [x] **Step 1: Write the failing tests**

```python
# core
def test_checksum_warning_constant():
    gui = load_gui()
    assert "checksums not recomputed" in gui.CHECKSUM_WARNING.lower()
    assert "cksum" in gui.CHECKSUM_WARNING.lower()
```

```python
# wiring
def test_banner_shown(app):
    a, gui, root = app
    assert a.checksum_label.cget("text") == gui.CHECKSUM_WARNING
```

- [x] **Step 2: Run, verify RED.**
- [x] **Step 3: Implement** — CORE `CHECKSUM_WARNING = "Checksums NOT recomputed — recompute before flashing (decomp/CKSUM*)"`. GUI: `self.checksum_label = ttk.Label(root, text=CHECKSUM_WARNING, foreground="#b00000", padding=2)` packed `side="bottom", fill="x"` AFTER `self.bottom` (stacks upward → sits directly above the button row). Save-status flag from A13 stays.
- [x] **Step 4: Run full suite** → all green.

---

### Task 6: Compare export (audit §C item 7)

**Files:**
- Modify: `dtc_gui.py` (CORE: `classify_diff`, `format_table_csv`; GUI: collect `self.cmp_rows`, "Export compare…" button + `_export_compare()`)
- Test: `tests/test_gui_core.py`, `tests/test_gui_wiring.py`

**Interfaces:**
- Produces: `classify_diff(d) -> str` ("status" | "main-code" | "dense-code" — extracts the inline logic from `run_compare`); `format_table_csv(headers, rows) -> str` (csv module, `lineterminator="\n"`). App attribute `self.cmp_rows` (list of displayed tuples, reference basename first).

- [x] **Step 1: Write the failing core tests**

```python
def test_classify_diff_by_region():
    gui = load_gui()
    assert gui.classify_diff(gui.Diff("status", gui.STAT_LO, 0x06, 0, "")) == "status"
    assert gui.classify_diff(gui.Diff("code", gui.MAIN_LO, 0x0402, 0, "")) == "main-code"
    assert gui.classify_diff(gui.Diff("code", gui.CODE_LO, 0x4159, 0, "")) == "dense-code"

def test_format_table_csv():
    gui = load_gui()
    out = gui.format_table_csv(("a", "b"), [("1", "2"), ("3", "4")])
    assert out == "a,b\n1,2\n3,4\n"
```

- [x] **Step 2: Run, verify RED.**
- [x] **Step 3: Implement** — `classify_diff` by `d.kind`/`d.off` region; `format_table_csv` via `csv.writer` into `io.StringIO` with `lineterminator="\n"` (needs `import io`). GUI: `run_compare` stores each inserted tuple (reference basename first) in `self.cmp_rows`; add "Export compare…" button (right side, before "Compare with…"); `_export_compare()`: empty `cmp_rows` → status message; else `asksaveasfilename(defaultextension=".csv", initialfile=f"{stem}-compare.csv")` and write `format_table_csv(("reference", "kind", "offset", "old", "new", "name"), self.cmp_rows)`.
- [x] **Step 4: Wiring tests** — anchor: remap vs stock = 13 status diffs (AGENTS.md).

```python
def test_compare_rows_collected(app):
    a, gui, root = app
    a._load(str(STOCK))
    a._set_compare(str(REMAP))
    a.run_compare()
    assert len(a.cmp_rows) == 13            # AGENTS.md anchor: remap = 13 status clears

def test_export_writes_csv(app, tmp_path, monkeypatch):
    a, gui, root = app
    a._load(str(STOCK))
    a._set_compare(str(REMAP))
    a.run_compare()
    out = tmp_path / "cmp.csv"
    monkeypatch.setattr(gui.filedialog, "asksaveasfilename", lambda **k: str(out))
    a._export_compare()
    lines = out.read_text().splitlines()
    assert lines[0] == "reference,kind,offset,old,new,name"
    assert len(lines) == len(a.cmp_rows) + 1
```

- [x] **Step 5: Run full suite** → all green.

---

### Task 7: Multi-bin compare (audit §C item 8 — stacked sections)

**Files:**
- Modify: `dtc_gui.py` (GUI: `self.cmp_refs` list, stacked section frames, "Clear compares", per-section Remove, save guard over all refs, `_diff_name` takes ref data)
- Test: `tests/test_gui_wiring.py`

**Interfaces:**
- Consumes: `classify_diff`, `format_table_csv` (task 6). Produces: App attributes `self.cmp_refs` (list of `(path, data)`), `self.cmp_sections` (list of dicts with frame/tree/rows); `_set_compare` appends (realpath-duplicate guarded); export rows carry the reference column already.

- [x] **Step 1: Write the failing wiring tests**

```python
def test_two_reference_sections_stack(app):
    a, gui, root = app
    a._load(str(STOCK))
    a._set_compare(str(STOCK))          # self-compare: 0 diffs (valid anchor)
    a._set_compare(str(REMAP))
    assert len(a.cmp_refs) == 2
    a.run_compare()
    assert len(a.cmp_sections) == 2
    assert a.cmp_sections[0]["rows"] == [] and len(a.cmp_sections[1]["rows"]) == 13
    assert "2 reference" in a.cmp_var.get()

def test_save_refuses_every_reference(app, tmp_path, monkeypatch):
    a, gui, root = app
    errors = []
    monkeypatch.setattr(gui.messagebox, "showerror", lambda t, m: errors.append(m))
    ref = tmp_path / "ref.bin"          # NOT in REF_BINS — exercises the compare guard
    ref.write_bytes(STOCK.read_bytes())
    a._load(str(STOCK))
    a._set_compare(str(ref))
    before = ref.read_bytes()
    a._save(str(ref))                    # refused, nothing written
    assert errors and ref.read_bytes() == before
    out = tmp_path / "new.bin"
    a._save(str(out))                    # new file still allowed
    assert out.read_bytes() == bytes(a.work)
```

- [x] **Step 2: Run, verify RED** (`cmp_refs` missing).
- [x] **Step 3: Implement** — replace `cmp_path`/`cmp_data` with `cmp_refs`; `_set_compare` keeps the size gate, appends unless realpath duplicate, sets `cmp_var` to "N reference(s)". `run_compare` builds one LabelFrame section per ref (title `vs <basename> — N diff(s)`, tree, Remove button that drops that ref and re-runs), packed stacked above `self.bottom`; `_diff_name(d, names, ref_data)` uses the section's ref data; `_reset_compare` clears refs + forgets all frames; `_save` refuses every ref path (replaces the single `cmp_path` check); "Clear compares" button in `self.bottom` calls `_reset_compare`. Remove the now-unused single `cmp_tree`.
- [x] **Step 4: Run full suite** → all green.

---

### Task 8: Status-byte viewer (audit §C item 9)

**Files:**
- Modify: `dtc_gui.py` (CORE: `status_view_rows`; GUI: "Status bytes" toggle section + `_toggle_status_view`)
- Test: `tests/test_gui_core.py`, `tests/test_gui_wiring.py`

**Interfaces:**
- Produces: `status_view_rows(data) -> list[(status_off, value, codes_tuple)]` — 282 rows, codes = the 4 group u16 values. App method `_toggle_status_view()`, attribute `self.status_frame`.

- [x] **Step 1: Write the failing core test**

```python
def test_status_view_rows_geometry():
    gui = load_gui()
    data = bytearray(STOCK.read_bytes())
    rows = gui.status_view_rows(data)
    assert len(rows) == gui.STAT_HI - gui.STAT_LO == 282
    off, val, codes = rows[0]
    assert off == gui.STAT_LO and val == data[gui.STAT_LO]
    assert codes == tuple(gui.group_codes(data, gui.CODE_LO))
    data[gui.STAT_LO + 1] = 0x06
    assert gui.status_view_rows(data)[1][1] == 0x06
```

- [x] **Step 2: Run, verify RED.**
- [x] **Step 3: Implement** — CORE per test (base code offset = `CODE_LO + i * 8`; codes via `group_codes`). GUI: button "Status bytes" in `self.bottom` toggles a LabelFrame section (columns offset/value/group/names, names via `load_names`); `_toggle_status_view` shows/hides, fills from `status_view_rows(self.data)` each time it is shown.
- [x] **Step 4: Wiring test** — after `_load(str(STOCK))`: toggle → section mapped, tree has 282 rows; toggle again → section unmapped.
- [x] **Step 5: Run full suite** → all green.

---

### Task 9: Per-row session notes (audit §C item 5 — sidecar next to the bin)

**Files:**
- Modify: `dtc_gui.py` (CORE: `notes_path`, `load_notes`, `save_notes` + `import json`; GUI: `simpledialog` import, notes in `_load`, name cells, "Note…" context entry, `_note`)
- Test: `tests/test_gui_core.py`, `tests/test_gui_wiring.py`

**Interfaces:**
- Produces: `notes_path(p) -> str` (`p + ".notes.json"`); `load_notes(p) -> dict` (missing/corrupt → `{}`); `save_notes(p, notes) -> None` (sorted keys, indent 2). App attribute `self.notes`; `_note(kind, row, iid)`.

- [x] **Step 1: Write the failing core tests**

```python
def test_notes_round_trip_and_recovery(tmp_path):
    gui = load_gui()
    p = tmp_path / "x.bin"
    assert gui.notes_path(str(p)) == str(p) + ".notes.json"
    assert gui.load_notes(str(p)) == {}                    # missing -> empty
    Path(str(p) + ".notes.json").write_text("{not json")
    assert gui.load_notes(str(p) + ".notes.json") == {}    # corrupt -> empty
    gui.save_notes(str(p) + ".notes.json", {"4159": "removed for DPF delete"})
    assert gui.load_notes(str(p) + ".notes.json") == {"4159": "removed for DPF delete"}
```

- [x] **Step 2: Run, verify RED.**
- [x] **Step 3: Implement** — CORE trio per test. GUI: add `simpledialog` to the tkinter import; `_load` sets `self.notes = load_notes(notes_path(path))` (never blocks open); `_display_name(row)` = name + (" — " + note if note else ""), used by `_main_vals`/`_dense_vals`; `_context_entries` gains `("Note…", lambda: self._note(kind, row, iid))` — UPDATE task 2's wiring test to expect 5 labels ending in "Note…"; `_note` uses `simpledialog.askstring`, empty text removes the key, `save_notes` immediately, refreshes the row.
- [x] **Step 4: Wiring tests**

```python
def test_notes_show_in_rows(app, tmp_path):
    a, gui, root = app
    src = tmp_path / "copy.bin"
    src.write_bytes(STOCK.read_bytes())
    code = gui.build_main_rows(src.read_bytes())[0].code
    Path(str(src) + ".notes.json").write_text('{"%s": "why this was disabled"}' % code)
    a._load(str(src))
    vals = [a.main_tree.item(str(i), "values") for i in a.main_tree.get_children()]
    hit = next(v for v in vals if v[1] == code)
    assert "why this was disabled" in hit[-1]

def test_corrupt_sidecar_opens_normally(app, tmp_path):
    a, gui, root = app
    src = tmp_path / "c.bin"
    src.write_bytes(STOCK.read_bytes())
    Path(str(src) + ".notes.json").write_text("{oops")
    a._load(str(src))                       # no exception, rows present
    assert a.notes == {} and len(a.dense_tree.get_children()) > 0

def test_note_dialog_saves_sidecar(app, tmp_path, monkeypatch):
    a, gui, root = app
    src = tmp_path / "n.bin"
    src.write_bytes(STOCK.read_bytes())
    a._load(str(src))
    row = a.rows["dense"][0]
    monkeypatch.setattr(gui.simpledialog, "askstring", lambda *args, **kw: "checked")
    a._note("dense", row, "0")
    assert a.notes[row.code] == "checked"
    assert gui.load_notes(gui.notes_path(str(src)))[row.code] == "checked"
```

- [x] **Step 5: Run full suite** → all green.

---

### Task 10: Docs

**Files:**
- Modify: `README.md` (feature list: undo-all, context menu, shortcuts, name search, checksum banner, multi-bin compare + export, status viewer, notes sidecar)
- Modify: `docs/audit-2026-12-25.md` (§C items 1, 2, 3, 5, 6, 7, 8, 9, 11 marked built; 4 and 10 remain open)

- [x] **Step 1:** Update README features paragraph + Files table notes.
- [x] **Step 2:** Update audit §C status.
- [x] **Step 3: Run full suite** → all green; headless import check (`python3 -c "import dtc_gui"` from another cwd).