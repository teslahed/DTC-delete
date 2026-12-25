# GUI design — dtc_gui.py  (approved 2026-12-25)

## Intent & why

Desktop GUI front-end for the DTC-delete tooling. The CLI works; this gives a
visual workflow: load a bin, browse all DTCs, see what's disabled, toggle
disable/enable, compare two bins — without hand-running commands.

## Goals

- Load any 2 MB EDC16C35 bin, **read-only**.
- Show MAIN (64 P-codes) and DENSE (934 chassis) as separate, visually
  distinct panels.
- Per DTC: name, code, offset (hex), status byte (hex, dense), state.
- Toggle disable/enable. Dense = clear/restore status byte (group of 4).
  Main = zero/restore the 2-byte code.
- "Restore from stock" for codes already disabled in the loaded file.
- Compare two bins: named diffs across main codes / dense codes / status bytes.
- Save **always to a new file**; refuse to save over the input path.
- Hex shown everywhere: offset, code bytes, status byte.

## Non-goals

- Not a checksum tool (output still needs a checksum fix before flashing).
- DTC regions only — not a general flash editor.
- No per-code bit-level status control (group-level clearing only).

## Anti-goals

- Never write to stock.bin or any reference/bin file opened as input.
- No untracked edits — every change is a remembered toggle.

## Constraints

- Python 3.12 + tkinter 8.6/ttk only (zero deps); X11 display :0 available.
- Reuse `dtc_delete.py` geometry/constants (import, don't duplicate).
- 2 MB in memory is fine.
- Dense re-enable needs the original status value: session undo for toggles;
  stock.bin reference for codes already disabled in the loaded file.
- stock.bin stays byte-identical (read-only baseline).

## Approaches

1. **tkinter/ttk, single file — CHOSEN.** Zero installs, imports the existing
   Python logic, native desktop on the user's display.
2. Local web app (http.server + browser). Rejected: extra process/port for a
   simple tool; revisit if richer styling is ever wanted.
3. PyQt/PySide. Rejected: heavy dependency, overkill.

## User-decided (approved in chat)

- Stack: tkinter.
- Re-enable: session undo + restore-from-stock for pre-disabled codes.
- Save: new file only; saving to the input path is refused.
- Layout: two colour-accented panels; dense rows show their 4-code group;
  compare view lists per-region named diffs.

## Builder calls (my decisions, marked for review)

- `ttk.Treeview` tables (fast for 934 rows), one per section; state shown as
  ✓/✗ column; selection + Disable/Enable/Restore buttons.
- Undo model: `dict[offset] = old_value`; enable restores the remembered value.
- Compare: reuse the region scan; diffs rendered in a third tree with names.
- Save guard: compare resolved paths; refuse if output == input.
- Core logic (row building, toggle, compare, save guard) kept as pure,
  importable functions so it can be unit-tested headless; GUI wiring thin.
- Dev tests live in /tmp/opencode per house rule, deleted after; results
  reported in chat. (Final call at plan time whether to keep a small test file.)
- Builder-check subagent skipped as my call: spec is fully user-stated and the
  design is compact; noted here so it's a conscious choice, not an omission.
