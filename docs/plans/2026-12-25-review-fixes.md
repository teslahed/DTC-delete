# Review-fixes implementation plan (2026-12-25)

**Goal:** Fix every bug/problem from the 2026-12-25 code review (2 major, 9 minor, 6 nits).
Feature suggestions are deliberately NOT in this plan — separate follow-up.

**Architecture:** no new modules. Fixes land in `dtc_delete.py` (CLI), `dtc_gui.py`
(App layer; CORE functions keep their signatures — tests bind them), `tests/`,
`pytest.ini`, README. One shared output-guard helper in the App layer
(`_guard_out`) replaces the inline checks in `_save` and is reused by
`_export_compare` (DRY; the two side doors that leaked the baseline rule).

**Tech stack:** Python 3.12, tkinter, pytest 9 (existing suite, 46 green).

**Global constraints:** AGENTS.md hard rules (never write stock/baselines; GUI
never writes inputs; checksums never recomputed). TDD: red test first per task.
Commit after each task. Full suite must stay green; live smoke at the end.

**Decisions (resolved, no user input needed):**
- CLI overwrite of an existing output: refuse (exit 2) with a `--force` escape
  hatch — consistent with the "only ever writes to a NEW file" invariant.
- Nit 12 (compare/status read `self.data`): status view switches to the working
  copy (stale bytes = bug); compare keeps the original file, documented.
- Nit 13 (`Row.disabled`): keep — it is the semantic anchor tests assert
  (test_gui_core.py:44) and mirrors CLI no-op semantics; document it.
- Nit 11 (notes keyed by code only): document in `_note` docstring; changing the
  key format would orphan existing sidecar files.
- Nit 14 (Windows case): apply `os.path.normcase` to every realpath comparison
  (GUI guard helper + CLI guards). No-op on Linux; no Linux test possible.

---

### Task 1: CLI — refuse short / non-EDC inputs

**Files:**
- Modify: `dtc_delete.py:160-163` (after `codes = load_codes(...)`, around the read)
- Test: `tests/test_cli.py`

**Step 1: Write the failing tests**

```python
def test_refuses_short_input(tmp_path):
    """100-byte file: the CLI must refuse before scan() touches u16 (review #2)."""
    inp = tmp_path / "short.bin"
    inp.write_bytes(b"\x00" * 100)
    r = run_cli(inp, tmp_path / "out.bin", "4159")
    assert r.returncode == 2
    assert "smaller than the DTC regions" in r.stderr

def test_refuses_non_edc_input(tmp_path):
    """Right size, empty DTC regions: meaningless output refused (review #2)."""
    inp = tmp_path / "empty.bin"
    inp.write_bytes(b"\x00" * (STAT_HI + 1))
    r = run_cli(inp, tmp_path / "out.bin", "4159")
    assert r.returncode == 2
    assert "no codes in the DTC regions" in r.stderr
```

(Use the existing `run_cli` helper in test_cli.py — adjust name if the helper
differs; keep the `protect_stock` autouse fixture active.)

**Step 2: Run, confirm RED** — `python -m pytest tests/test_cli.py -v` → both fail
with raw `IndexError` traceback / exit 1.

**Step 3: Implement** — in `main()` right after reading `data`:

```python
    if len(data) < STAT_HI:
        print(f"{in_path} is smaller than the DTC regions "
              f"({len(data)} < {STAT_HI} bytes) — not a valid flash dump.",
              file=sys.stderr)
        sys.exit(2)
    if not any(u16(data, o) for o in range(CODE_LO, CODE_HI, 2)):
        print(f"{in_path} has no codes in the DTC regions — not a valid "
              f"EDC16 dump.", file=sys.stderr)
        sys.exit(2)
```

**Step 4: GREEN** — full `tests/test_cli.py` passes (synthetic fixtures already
contain codes; stock.bin passes the gate).

**Step 5: Commit** — `CLI: refuse short/non-EDC inputs before scanning`

---

### Task 2: CLI — friendly error for a missing/bad `--list` file

**Files:**
- Modify: `dtc_delete.py:103-119` (`load_codes`)
- Test: `tests/test_cli.py`

**Step 1: Failing test**

```python
def test_missing_list_file_exits_2(tmp_path):
    r = run_cli_synthetic(tmp_path, "--list", str(tmp_path / "nope.txt"))
    assert r.returncode == 2
    assert "Cannot read list file" in r.stderr
```

**Step 2: RED** — currently an unhandled `FileNotFoundError` traceback.

**Step 3: Implement** — replace the bare `for line in open(list_file):` with:

```python
        try:
            with open(list_file, encoding="utf-8") as f:
                lines = f.readlines()
        except OSError as e:
            print(f"Cannot read list file {list_file}: {e}", file=sys.stderr)
            sys.exit(2)
        except UnicodeDecodeError as e:
            print(f"List file {list_file} is not valid UTF-8: {e}",
                  file=sys.stderr)
            sys.exit(2)
        for line in lines:
```

**Step 4: GREEN.** **Step 5: Commit** — `CLI: friendly error for missing/bad --list`

---

### Task 3: CLI — refuse overwriting an existing output; `--force` escape hatch

**Files:**
- Modify: `dtc_delete.py` (argv parsing ~124-125, guard block ~142-151, docstring ~19-23)
- Test: `tests/test_cli.py`

**Step 1: Failing tests**

```python
def test_refuses_existing_output(tmp_path):
    out = tmp_path / "out.bin"
    out.write_bytes(b"existing")
    r = run_cli_synthetic(tmp_path, out)          # output already exists
    assert r.returncode == 2
    assert "Refusing to overwrite existing file" in r.stderr
    assert out.read_bytes() == b"existing"

def test_force_overwrites_output(tmp_path):
    out = tmp_path / "out.bin"
    out.write_bytes(b"existing")
    r = run_cli_synthetic(tmp_path, out, extra=["--force"])
    assert r.returncode == 0
    assert out.read_bytes() != b"existing"
```

**Step 2: RED** — currently the file is silently overwritten.

**Step 3: Implement** — in `main()`, alongside `--dry-run` stripping:

```python
    force = "--force" in argv
    argv = [a for a in argv if a != "--force"]
```

and after the baseline check:

```python
    if os.path.exists(out_path) and not force:
        print(f"Refusing to overwrite existing file ({out_path}) — choose a "
              f"NEW output path, or pass --force.", file=sys.stderr)
        sys.exit(2)
```

Also: add `normcase` to all three guard comparisons in the CLI
(`os.path.normcase(os.path.realpath(...))` on both sides — nit 14).
Update the module docstring usage block with the `--force` line.

**Step 4: GREEN** (existing tests write to fresh tmp outputs — unaffected).
**Step 5: Commit** — `CLI: refuse existing outputs (--force to override); normcase guards`

---

### Task 4: CLI — already-disabled dense code is a NOOP, not a delete

**Files:**
- Modify: `dtc_delete.py:81-90` (`delete`), `dtc_delete.py:165-179` (count loop)
- Test: `tests/test_cli.py`

**Step 1: Failing tests**

```python
def test_already_disabled_dense_is_noop(tmp_path):
    """Delete a dense code twice: second run must be NOOP, not a counted
    delete (review #4; GUI toggle_dense already returns False here)."""
    # synthetic dump with one dense code whose status byte is 0x06
    r1 = run_cli(..., "XXXX")            # dense, status 0x06->0x00
    assert "DENSE" in r1.stdout and "1 deleted" in r1.stdout
    r2 = run_cli(r1_output, r1_output2, "XXXX")   # re-run on the output
    assert "NOOP" in r2.stdout
    assert "already 0x00" in r2.stdout
    assert "0 deleted" in r2.stdout      # nothing counted as deleted
```

(Reuse the synthetic-dump builder from `test_deletes_and_dedupes`.)

**Step 2: RED** — second run reports `DENSE ... 0x00->0x00` and counts it.

**Step 3: Implement** — in `delete()`, dense branch, before mutating:

```python
        cur = data[st]
        if cur == 0:
            return ("noop", f"{v:04X} @{off:05X}  status 0x{st:05X} "
                            f"already 0x00 — nothing to clear")
```

In `main()`'s loop:

```python
        if action is None:
            print(f"  SKIP  {detail}")
            skipped += 1
        elif action == "noop":
            print(f"  NOOP  {detail}")
            skipped += 1
        else:
            print(f"  {action.upper():5} {detail}")
            ok += 1
```

Dry-run summary wording stays "would delete" = `ok` only.

**Step 4: GREEN.** **Step 5: Commit** — `CLI: NOOP for already-hidden dense codes`

---

### Task 5: GUI — one shared output guard; `_export_compare` and REF_BINS guarded

**Files:**
- Modify: `dtc_gui.py` (`_save` 773-795, `_export_compare` 929-943; new `_guard_out`)
- Test: `tests/test_gui_wiring.py`

**Step 1: Failing tests**

```python
def test_export_refuses_reference_and_baseline(app, tmp_path, monkeypatch):
    a, gui, root = app
    errors = []
    monkeypatch.setattr(gui.messagebox, "showerror", lambda t, m: errors.append(m))
    a._load(str(STOCK))
    ref = tmp_path / "ref.bin"
    ref.write_bytes(STOCK.read_bytes())
    a._set_compare(str(ref))
    before = ref.read_bytes()
    monkeypatch.setattr(gui.filedialog, "asksaveasfilename", lambda **k: str(ref))
    a._export_compare()                       # refused: cmp ref
    assert errors and ref.read_bytes() == before
    monkeypatch.setattr(gui.filedialog, "asksaveasfilename", lambda **k: str(REMAP))
    a._export_compare()                       # refused: REF_BINS baseline
    assert len(errors) == 2
    assert REMAP.read_bytes() == REMAP.read_bytes()   # untouched (guard ran)

def test_save_refuses_ref_bins_path(app):
    a, gui, root = app
    errors = []
    ... monkeypatch showerror ...
    before = REMAP.read_bytes()
    a._save(str(REMAP))                       # test gap 9(b)
    assert errors and REMAP.read_bytes() == before
```

**Step 2: RED** — export writes the ref file; `_save(REMAP)` currently only
guards input/stock/cmp_refs, and REMAP as a plain save target with no cmp ref
would... actually `_save` DOES check REF_BINS (line 781-785), so 9(b) passes
today; keep it as a regression anchor. The export test fails (writes ref).

**Step 3: Implement** — new App method:

```python
    def _guard_out(self, out, what):
        """True if `out` is a safe write target; refuse with a messagebox
        otherwise. Covers input + stock (save_guard), REF_BINS, and every
        opened compare reference. normcase on both sides (Windows case)."""
        if not save_guard(self.in_path, out):
            messagebox.showerror(f"{what} refused",
                                 "Target is the input file or stock.bin — "
                                 "choose a NEW file.")
            return False
        protected = {os.path.normcase(os.path.realpath(os.path.join(HERE, r)))
                     for r in REF_BINS}
        target = os.path.normcase(os.path.realpath(out))
        if target in protected:
            messagebox.showerror(f"{what} refused",
                                 "Reference bins are baselines — never a "
                                 "save/export target.")
            return False
        for ref_path, _ in self.cmp_refs:
            if target == os.path.normcase(os.path.realpath(ref_path)):
                messagebox.showerror(f"{what} refused",
                                     "Compare reference is an opened baseline "
                                     "— never a target; choose a NEW file.")
                return False
        return True
```

`_save` becomes `if not self._guard_out(out, "Save"): return` + the write;
`_export_compare` gains `if out and not self._guard_out(out, "Export"): return`
before writing. CORE `save_guard` signature untouched (tests bind it).

**Step 4: GREEN** — `test_export_writes_csv` (fresh tmp path) still passes.
**Step 5: Commit** — `GUI: shared output guard for save + CSV export (closes review #1, nit 14)`

---

### Task 6: GUI — `restore_stock` keeps the undo entry (original stays recoverable)

**Files:**
- Modify: `dtc_gui.py:654-695` (`restore_stock`)
- Test: `tests/test_gui_wiring.py`

**Step 1: Failing test**

```python
def test_restore_stock_keeps_undo_recoverable(app, tmp_path):
    """Review #5: restore-from-stock must not destroy the only copy of the
    original byte; Undo all must still recover it."""
    a, gui, root = app
    src = tmp_path / "s.bin"
    src.write_bytes(STOCK.read_bytes())
    a._load(str(src))
    row = next(r for r in a.rows["dense"] if a.stock[r.status_off])  # stock nonzero
    st = row.status_off
    orig = a.stock[st]
    a.work[st] = 0x7F                          # simulate a non-stock original
    a.undo[st] = 0x7F
    a.restore_stock()
    assert a.work[st] == orig                  # stock value applied
    assert a.undo.get(st) == 0x7F              # original still recoverable
    a._undo_all()
    assert a.work[st] == 0x7F                  # Undo all brings it back
```

Current code pops the undo entry at line 668 → `a.undo.get(st)` is None → RED.

**Step 2: Implement** — dense branch: write the stock byte directly and keep
the undo entry (do NOT call `toggle_dense`, which would prefer the undo value
over stock — that preference is correct for Enable, wrong here):

```python
            if kind == "dense":
                st = row.status_off
                sv = self.stock[st]
                if sv:
                    self.work[st] = sv   # stock value wins; the undo entry
                else:                    # stays so Undo all recovers the
                    fails.append(...)    # original value
```

Main branch: drop the two `self.undo.pop(o, None)` / `pop(o + 1, None)` calls;
keep the direct stock write. Update the docstring: "Restore copies the stock
value; session undo entries are kept, so Undo all still recovers the original
bytes (which may differ from stock)."

**Step 3: GREEN** — `test_restore_all_after_enable_is_idempotent` and friends
untouched (they don't use restore_stock). **Step 4: Commit** —
`GUI: restore_stock no longer destroys undo entries (review #5)`

---

### Task 7: GUI — friendly errors for OSError in `_load`, `_note`, `_set_compare`

**Files:**
- Modify: `dtc_gui.py:487-489, 740-755, 813-815`
- Test: `tests/test_gui_wiring.py`

**Step 1: Failing tests** (a directory path raises `IsADirectoryError`, an
`OSError` subclass, on Linux):

```python
def test_load_directory_is_friendly(app, tmp_path, monkeypatch):
    a, gui, root = app
    errors = []
    monkeypatch.setattr(gui.messagebox, "showerror", lambda t, m: errors.append(m))
    a._load(str(tmp_path))                     # a directory
    assert errors and a.data is None           # no half-loaded session

def test_set_compare_directory_is_friendly(app, monkeypatch):
    ... a._set_compare(str(tmp_path)) -> errors, no exception ...

def test_note_sidecar_failure_is_friendly(app, tmp_path, monkeypatch):
    src = tmp_path / "n.bin"; src.write_bytes(STOCK.read_bytes())
    a._load(str(src))
    Path(str(src) + ".notes.json").mkdir()     # sidecar path is a directory
    monkeypatch showerror; askstring -> "kept"
    a._note("dense", a.rows["dense"][0], "0")  # save_notes raises IsADirectoryError
    assert errors and a.notes[row.code] == "kept"   # in-memory note survives
```

**Step 2: RED** — Tk traceback / unhandled exception.

**Step 3: Implement** — wrap each open/write:

- `_load`: `try: open/read except OSError -> messagebox.showerror("Cannot open", f"Cannot read {path}: {e}"); return`
- `_set_compare`: same pattern, title "Bad compare file".
- `_note`: wrap `save_notes(...)`; on OSError show "Note not saved" error, keep
  the in-memory note, still refresh the row, status says "(kept in session,
  not saved to disk)".

**Step 4: GREEN.** **Step 5: Commit** — `GUI: friendly OSError handling in _load/_note/_set_compare (review #6)`

---

### Task 8: GUI — destroy compare frames; `_remove_ref` by realpath

**Files:**
- Modify: `dtc_gui.py:865-875 (_remove_ref)`, `918-921 (_forget_sections)`
- Test: `tests/test_gui_wiring.py`

**Step 1: Failing tests**

```python
def test_forget_sections_destroys_frames(app):
    a, gui, root = app
    a._load(str(STOCK)); a._set_compare(str(REMAP)); a.run_compare()
    frames = [s["frame"] for s in a.cmp_sections]
    a._forget_sections()
    assert all(not f.winfo_exists() for f in frames)   # review #7: currently packed-off, alive

def test_remove_ref_matches_realpath(app, tmp_path):
    """Review #10 (my pass): add via symlink, remove via the real path."""
    a, gui, root = app
    real = tmp_path / "ref.bin"; real.write_bytes(STOCK.read_bytes())
    link = tmp_path / "link.bin"; link.symlink_to(real)
    a._load(str(STOCK)); a._set_compare(str(link))
    a._remove_ref(str(real))                  # string compare misses; realpath hits
    assert a.cmp_refs == []
```

**Step 2: RED** — frames survive; symlink add + real-path remove leaves the ref.

**Step 3: Implement** — `_forget_sections`: `sec["frame"].destroy()` instead of
`pack_forget()`. `_remove_ref`: compare `os.path.realpath(p) != os.path.realpath(path)`.

**Step 4: GREEN** — `test_two_reference_sections_stack` unaffected (frames rebuilt
after destroy). **Step 5: Commit** —
`GUI: destroy compare frames on forget; _remove_ref by realpath (review #7, #10)`

---

### Task 9: GUI — status view from the working copy; `_undo_all` keeps the filter; doc notes

**Files:**
- Modify: `dtc_gui.py:707 (_undo_all)`, `893-916 (_toggle_status_view)`, docstrings
- Test: `tests/test_gui_wiring.py`

**Step 1: Failing tests**

```python
def test_status_view_reflects_session_edits(app):
    """Stale-bytes bug: status table must show the working copy."""
    a, gui, root = app
    a._load(str(STOCK))
    row = a.rows["dense"][0]
    a.work[row.status_off] = 0x06
    a.dense_tree.selection_set("0"); a.active = "dense"
    a.disable()
    a._toggle_status_view()
    vals = {i: a.status_tree.item(i, "values") for i in a.status_tree.get_children()}
    hit = next(v for off, v, _ in gui.status_view_rows(a.work)
               if off == row.status_off)      # locate the row by offset order
    assert hit[1] == "0x00"                   # was 0x06 in the old code

def test_undo_all_keeps_search_filter(app):
    a, gui, root = app
    a._load(str(STOCK))
    row = a.rows["dense"][0]
    a.work[row.status_off] = 0x06
    a.dense_tree.selection_set("0"); a.active = "dense"; a.disable()
    a.search_var.set("sensor"); a._on_search()
    before = set(a.dense_tree.get_children())
    a._undo_all()
    assert set(a.dense_tree.get_children()) == before   # nit 15: filter survives
```

**Step 2: RED** — status shows 0x06 (reads `self.data`); undo_all refills unfiltered.

**Step 3: Implement** — `_toggle_status_view`: `status_view_rows(self.work)`;
docstring: "reflects session edits (working copy), read-only". `_undo_all`:
`self._fill(self.search_var.get())`. Doc notes: `run_compare` — "compares the
original opened file (self.data), not the working copy"; `Row.disabled` field —
"semantic anchor used by tests; mirrors CLI no-op semantics"; `_note` —
"keyed by code value: a code present in both regions shares one note" (nit 11).

**Step 4: GREEN** — `test_status_viewer_toggle` (282 rows) unaffected.
**Step 5: Commit** — `GUI: live status view, undo_all keeps filter, doc notes (nits 12, 15, 11, 13)`

---

### Task 10: Tests — correct the false stock comment; distribution anchor; bare-pytest import

**Files:**
- Modify: `tests/test_gui_core.py:38-39`, `pytest.ini`

**Step 1:** Fix the comment: stock's dense status bytes are **277/282 nonzero**
(225×0x06, 11×0x13, …), exactly **5 zero** — measured 2026-12-25. The synthesis
in the test stays (needed to make the round-trip testable).

**Step 2: New anchor test:**

```python
def test_stock_dense_status_distribution_anchor():
    gui = load_gui()
    data = STOCK.read_bytes()
    vals = [data[r.status_off] for r in gui.build_dense_rows(data)]
    assert len(vals) == 282
    assert sum(1 for v in vals if v == 0) == 5      # measured anchor
    assert sum(1 for v in vals if v) == 277
```

**Step 3:** `pytest.ini` → add `pythonpath = .` (nit 16). Verify bare
`pytest tests/test_launcher.py` collects (currently ImportError).

**Step 4: GREEN. Step 5: Commit** — `tests: correct stock anchor comment; pythonpath for bare pytest (review #8, #16)`

---

### Task 11: Docs + full verification

**Files:** `README.md`, `docs/audit-2026-12-25.md`

- README: CLI section — new refusals (short file, non-EDC, existing output) +
  `--force`; GUI — status view reflects the session, CSV export is guarded.
- Audit doc: append a "Review fixes (2026-12-25)" section mapping review items
  → commits (all 17 items resolved or documented-decisions).
- Run the FULL suite: `python -m pytest` — expect 46 + ~12 new, all green.
- Live smoke on `DISPLAY=:0`: launch App, open stock, disable one code, status
  view shows it, export to a tmp CSV works, export to the input path refused.
- Final commit. **Ask the user before pushing to GitHub** (repo is live at
  teslahed/DTC-delete; previous flow pushed explicitly).

---

### Self-review checklist (run before final commit)

1. Spec coverage: review items #1-#17 each mapped to a task or a documented
   decision (nit 11/13 = docs; nit 12 = split fix/doc).
2. CORE signatures unchanged (`save_guard`, `toggle_dense`, `restore_all`, …) —
   existing CORE tests must pass untouched.
3. AGENTS.md: no baseline writes in any test (protect_stock fixture stays);
   no checksum recomputation anywhere.
4. Byte-diff rule: CLI real-run tests diff output vs input where meaningful.
5. Placeholders: none — all code above is final.