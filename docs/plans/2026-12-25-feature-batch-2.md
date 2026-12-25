# Feature Batch 2 Implementation Plan (2026-12-25)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task (native execution in this session). Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Close the open audit §C features (2 gap, 4, 10, 12), verify the built ones (6, 7, 8, 9, 11), and recolor disabled dense DTC rows pink instead of green.

**Architecture:** New testable logic lands in `dtc_gui.py` CORE as pure functions; tkinter layer stays thin wiring. Icon staleness check lands in `launcher.py` (both installers run it on every start). Batch-delete reuses `dtc_delete.scan/delete/status_for` semantics exactly — CLI and GUI must agree.

**Tech Stack:** Python 3.12, tkinter/ttk, stdlib only. `dtc_gui.py` imports from `dtc_delete.py`.

**Spec:** `docs/audit-2026-12-25.md` §C items 2, 4, 6, 7, 8, 9, 10, 11, 12 + user decision: disabled dense rows get pink backgrounds, enabled rows keep the current green banding (single pink shade; main panel unchanged).

## Global Constraints

- Stdlib + tkinter only; no new dependencies.
- CORE stays headless-pure: no Tk objects, dialogs, or widget state in CORE functions.
- Never write `stock.bin`, the three reference bins, any input, or any compare reference; GUI edits live in `self.work` only.
- Checksums are never recomputed (AGENTS.md hard rule).
- Tests: `python3 -m pytest -q` (63 currently green). Wiring tests need `DISPLAY=:0`; dialogs are monkeypatched (`gui.messagebox`, `gui.filedialog`), never shown.
- TDD: red test first per task; commit per task with `git -c user.name=teslahed -c user.email=teslahed@users.noreply.github.com`; **do not push**.
- Anchors (AGENTS.md): dense region 1128 slots = 934 DTC + 194 non-DTC; stock dense status 277 nonzero / 5 zero of 282; stock md5 `fee058eda980db535138662c1b489cc7`.
- `dtc_delete.delete()` semantics are canonical: dense nonzero status → `("dense", detail)`; dense zero status → `("noop", …)`; main code → `("main", …)`; absent → `(None, reason)`.

## Review Focus

- Pink tag must update when a row is toggled, not only on `_fill` — stale pink/green after disable/enable. Pinned by task 1 wiring test.
- Batch-delete undo entries must be restorable by `restore_all` (Undo all) back to the exact original bytes. Pinned by task 3 core test.
- Batch delete must operate on `self.work` only — never the opened file or any baseline; the autouse `protect_reference_bins` fixture guards this. Pinned by task 3 wiring test.
- Group-disable on an already-hidden group must report "already hidden", not double-count. Pinned by task 2 wiring test.
- A failing icon rebuild must never block the launcher. Pinned by task 5 test (runner raises OSError).

---

### Task 1: Pink disabled dense rows

**Files:**
- Modify: `dtc_gui.py` (CORE: `dense_row_tags`; GUI: `_make_table` tag config, `_fill`, `_refresh`)
- Test: `tests/test_gui_core.py`, `tests/test_gui_wiring.py`

**Interfaces:**
- Produces: `dense_row_tags(row, work) -> tuple[str, ...]` — `("dis",)` when `work[row.status_off] == 0`, else `("g0",)`/`("g1",)` by `(row.status_off - STAT_LO) % 2`.

- [ ] **Step 1: Red tests**

Core (`test_gui_core.py`):

```python
def test_dense_row_tags_pink_when_disabled():
    gui = load_gui()
    data = STOCK.read_bytes()
    rows = gui.build_dense_rows(data)
    row = rows[0]   # any row; synthesize both states on its status byte
    work = bytearray(data); work[row.status_off] = 0
    assert gui.dense_row_tags(row, work) == ("dis",)
    work[row.status_off] = 0x06
    assert gui.dense_row_tags(row, work)[0] in ("g0", "g1")
```

Wiring (`test_gui_wiring.py`): load stock, find one dense row whose status byte is nonzero, select+disable it, assert its tree item tags == `("dis",)`; assert an untouched enabled row still carries a `g0`/`g1` band tag.

- [ ] **Step 2: Run → FAIL (AttributeError)**

Run: `DISPLAY=:0 python3 -m pytest tests/test_gui_core.py::test_dense_row_tags_pink_when_disabled tests/test_gui_wiring.py -k pink -q`

- [ ] **Step 3: Implement**

CORE `dense_row_tags(row, work)` per the interface. GUI: `tag_configure("dis", background="#f5d8e2")` on `dense_tree` next to g0/g1; `_fill` dense branch uses `dense_row_tags(row, self.work)`; `_refresh` also sets `tags=` for dense rows (same helper) so toggles recolor live.

- [ ] **Step 4: Run full wiring + core → PASS**

- [ ] **Step 5: Commit** — `GUI: disabled dense rows pink (was green banding)`

### Task 2: Context-menu "Disable group (all 4)" (§C item 2 gap)

**Files:**
- Modify: `dtc_gui.py` (`_context_entries`, new `_group_disable`)
- Test: `tests/test_gui_wiring.py`

**Interfaces:**
- Produces: `App._group_disable(row, iid)` — dense-only; clears the row's status byte via `toggle_dense`, refreshes group siblings, status shows `_group_note`; already-hidden → status "group already hidden".

- [ ] **Step 1: Red test** — dense `_context_entries` includes label `"Disable group (all 4)"`; main does not. Calling `a._group_disable(row, iid)` on an enabled dense row: `work[st] == 0`, `undo[st] == old`, siblings refresh. Second call → status mentions "already hidden".

- [ ] **Step 2: Run → FAIL**

- [ ] **Step 3: Implement** — `_context_entries` appends the dense-only entry (label + lambda); `_group_disable` as specified. The mechanism note: all 4 siblings share one status byte, so one clear hides all — the entry makes that explicit.

- [ ] **Step 4: Run → PASS** — full suite green.

- [ ] **Step 5: Commit** — `GUI: explicit 'Disable group (all 4)' context op (audit C2)`

### Task 3: Batch delete from list (§C item 4)

**Files:**
- Modify: `dtc_gui.py` (imports + CORE: `parse_code_list`, `plan_batch_delete`, `apply_batch_delete`; GUI: `_batch_delete` + toolbar button)
- Test: `tests/test_gui_core.py`, `tests/test_gui_wiring.py`

**Interfaces:**
- Produces:
  - `parse_code_list(path) -> list[str]` — mirrors `dtc_delete.load_codes` scanning (tokens from END, first 4-hex token, `#` comments) but raises `OSError`/`UnicodeDecodeError`; dedupes case-insensitively, order-preserving.
  - `plan_batch_delete(data, codes) -> list[tuple[str, str, str|None]]` — `(code, action, detail)` per unique code, action ∈ `{"dense","main","noop",None}` via `dtc_delete.delete(data, code, dry=True)`.
  - `apply_batch_delete(b, codes, undo) -> int` — mirrors `delete()` non-dry: dense nonzero → `undo.setdefault(st, b[st]); b[st]=0`; main → zero every occurrence with per-byte `setdefault` undo; noop/absent → no write. Returns count of codes changed. Undo entries are plain byte offsets → `restore_all` recovers originals.

- [ ] **Step 1: Red core tests** — `parse_code_list` on a tmp file with comment lines, trailing-token rows, duplicates, and a non-UTF8 file (raises `UnicodeDecodeError`); `plan_batch_delete` on stock copy returns dense/noop/main/skip actions matching `delete(dry=True)`; `apply_batch_delete` then `restore_all` returns bytes to the original (anchor check).

- [ ] **Step 2: Run → FAIL**

- [ ] **Step 3: Implement** — add `CODE_RE, delete` to the `dtc_delete` import; three CORE functions per interfaces; GUI `_batch_delete`: `filedialog.askopenfilename` → parse (errors → `messagebox.showerror`) → plan → `messagebox.askyesno` preview (counts + up to 5 dense/main lines) → apply → rebuild `self.rows` from `self.work` → `_fill(self.search_var.get())` → status summary. Button "Batch delete from list…" in `self.bottom`.

- [ ] **Step 4: Red wiring tests** — stock copy + generated list (one enabled dense code, one main code); monkeypatch `filedialog.askopenfilename` + `messagebox.askyesno` (True, capture text): work changes for exactly those codes, undo entries exist, status mentions counts; askyesno False → nothing changes; missing list → `showerror`, no crash. Run → PASS after implement.

- [ ] **Step 5: Commit** — `GUI: batch delete from list with preview (audit C4)`

### Task 4: Non-DTC dense slots view (§C item 10)

**Files:**
- Modify: `dtc_gui.py` (CORE: `non_dtc_slots`; GUI: toggle button + read-only frame)
- Test: `tests/test_gui_core.py`, `tests/test_gui_wiring.py`

**Interfaces:**
- Produces: `non_dtc_slots(data) -> list[tuple[int, int]]` — dense region slots (`range(CODE_LO, CODE_HI, 2)`) minus the 934 listed offsets; values from `data`. 194 entries.

- [ ] **Step 1: Red tests** — core: len == 194, no listed offset present, values match stock bytes; wiring: "Non-DTC view" toggle shows frame (`winfo_manager() == "pack"`) with 194 rows from `self.work`, second toggle hides.

- [ ] **Step 2: Run → FAIL**

- [ ] **Step 3: Implement** — CORE function using `_dense_list_codes()` offsets; wiring mirrors the status-view toggle (frame built from `self.work`, read-only tree: offset, value hex).

- [ ] **Step 4: Run → PASS** — full suite green.

- [ ] **Step 5: Commit** — `GUI: non-DTC dense slots view (audit C10)`

### Task 5: Icon auto-update (§C item 12)

**Files:**
- Modify: `launcher.py` (`icons_stale`, `ensure_icons`, `main` hook)
- Test: `tests/test_launcher.py`

**Interfaces:**
- Produces: `icons_stale(project_dir) -> bool` — True when `assets/icon.ico` missing and `assets/icon.png` exists, or png mtime > ico mtime; False when png missing (installer generates the default). `ensure_icons(project_dir, runner=subprocess.run-like Callable) -> None` — if stale, run `[sys.executable, tools/make_icons.py]` with `cwd=project_dir`; OSError/CalledProcessError printed, never raised. `main()` calls `ensure_icons` before `create_launcher()`.

- [ ] **Step 1: Red tests** (tmp_path fixtures): stale matrix (ico missing → True; png newer → True; ico newer/equal → False; png missing → False); `ensure_icons` calls runner only when stale; runner raising OSError is swallowed.

- [ ] **Step 2: Run → FAIL**

- [ ] **Step 3: Implement** per interfaces. Linux desktop entries point at `icon.png` directly (no rebuild needed); the check keeps `icon.ico` fresh for Windows shortcuts, which both installers refresh via the launcher on every start.

- [ ] **Step 4: Run → PASS** — full suite green.

- [ ] **Step 5: Commit** — `launcher: rebuild icons when icon.png is newer (audit C12)`

### Task 6: Verify built features 6, 7, 8, 9, 11 + live smoke

**Files:** none (verification only; fix only if smoke finds a real bug, in its own commit)

- [ ] **Step 1:** Full suite `python3 -m pytest -q` — all green (63 + new).
- [ ] **Step 2:** Live smoke on `DISPLAY=:0` with a stock copy in `/tmp/opencode/`: load → disable one dense row (pink tag present) → group-disable via context op → batch delete with stubbed dialogs → non-DTC view shows 194 rows → status view 282 rows → export compare CSV to tmp → save to new file → save-to-input refused. `icons_stale(HERE)` on the repo is False.
- [ ] **Step 3:** Delete all smoke artifacts (AGENTS.md).

### Task 7: Docs

**Files:**
- Modify: `README.md`, `docs/audit-2026-12-25.md` (§C status lines for 2, 4, 10, 12 → BUILT; note pink recolor)

- [ ] **Step 1:** README GUI paragraph: batch-delete button + preview, group-disable context op, non-DTC view, pink disabled rows, icon auto-update note.
- [ ] **Step 2:** Audit §C status updates; suite re-run green.
- [ ] **Step 3:** Commit — `docs: feature batch 2 status + README updates`