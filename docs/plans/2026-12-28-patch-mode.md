# Patch-File Mode Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `--emit-patch` records every byte change of a deletion run into a reusable patch file; `--apply-patch` reproduces that edit on a fresh bin with strict per-byte verification.

**Architecture:** Additive CLI surface in `dtc_delete.py` only. `delete()` keeps its exact 2-tuple return (the GUI's `plan_batch_delete` unpacks it — do not touch). The emitter diffs the pre-run snapshot against the edited data and derives comments from the original bytes; the applier verifies `old` bytes before writing anything.

**Tech Stack:** Python 3 stdlib only (`hashlib`, `re`, `sys`, `os`); tests via subprocess like `tests/test_cli.py`.

**Spec:** `docs/superpowers/specs/2026-12-28-patch-mode-design.md`

## Global Constraints

- Baselines (`stock.bin` + three `bin/` refs) are never written; output must be a NEW file unless `--force` (existing guard, reused as-is).
- No checksum work (AGENTS.md hard rule).
- `delete()` signature and return unchanged: `(action, detail)` or `(None, reason)`; GUI unpacks `*delete(...)`.
- Dry-run never writes anything (output, patch, or otherwise).
- Patch format: header `# DTC-delete patch v1`, `# source: {in} md5 {md5}`, `# generated: {date}`, `# {N} changes`; change lines `{off:06X} {old:02X} {new:02X}` + optional `# comment`. Comments ignored by parser.
- Comments (simplified from spec, self-decided): dense `# {code:04X} dense status-clear`, main `# {code:04X} main zero` — no occurrence numbering (YAGNI).
- All new behavior tested through `tests/test_patch.py` via subprocess against the synthetic 850 KB fixture (`make_bin` pattern from `tests/test_cli.py`: main `0402` at `MAIN_LO`, dense `4159` at `CODE_LO`, status `0x06` at `STAT_LO`). Tests touch only `tmp_path` files — never baselines.

## Review Focus

- Patch applied to a bin of a different size → offsets beyond the bin are rejected at parse/verify time (Task 3 test).
- Every line ALREADY-APPLIED → output is still written (copy of input), summary reports 0 applied (Task 2 test).
- `--emit-patch` to an existing path → refused unless `--force`, same guard as output (Task 1 test).
- Change line with a trailing `#` comment containing hex-like tokens → parser reads only the first three tokens (Task 3 test).
- Mismatch abort → NO output file created at all, and every mismatch offset is listed (Task 2 test).
- `--dry-run` with `--emit-patch` → prints the patch text, writes nothing (Task 1 test).

---

### Task 1: Patch emitter (`--emit-patch`)

**Files:**
- Modify: `dtc_delete.py`
- Test: `tests/test_patch.py` (create)

**Interfaces:**
- Produces: `format_patch(original: bytes, data: bytes, in_path: str) -> str` — full patch text (header + change lines); used by Task 2's round-trip test and by `main()`.
- CLI: `dtc_delete.py in out CODE... --emit-patch PATH [--dry-run]`.

- [ ] **Step 1: Write failing tests** in `tests/test_patch.py`:
  - `test_emit_patch_writes_expected_lines`: run CLI on fixture deleting `4159 0402 --emit-patch p.patch`; assert patch contains lines `00CE742 06 00  # 4159 dense status-clear`, `00CD740 04 00  # 0402 main zero`, `00CD741 02 00  # 0402 main zero`, and header `# DTC-delete patch v1` and `# source:` with the fixture's md5; assert output bin equals fixture-with-both-deletions.
  - `test_emit_patch_dry_run_writes_nothing`: same run + `--dry-run`; assert `p.patch` does not exist, output does not exist, stdout contains the patch lines.
  - `test_emit_patch_refuses_existing_path`: pre-create `p.patch`; run; expect exit 2 mentioning refusal; (with `--force` it overwrites).
  - `test_emit_patch_unwritable_path_exits_2`: patch path under a nonexistent directory → exit 2, clean `Cannot write patch` message.
- [ ] **Step 2: Run to verify RED:** `python3 -m pytest tests/test_patch.py -v` → FAIL (flag unknown / no output).
- [ ] **Step 3: Implement in `dtc_delete.py`:**
  - `format_patch(original, data, in_path)`: iterate `range(len(original))`, collect offsets where bytes differ; for each, derive comment: `STAT_LO <= o < STAT_HI` → group index `g=(o-STAT_LO)`, `base=CODE_LO+g*8`, first nonzero `u16(original, base+2k)` → `# {code:04X} dense status-clear`; `MAIN_LO <= o < MAIN_HI` → `code=u16(original, o & ~1)` → `# {code:04X} main zero`. Header lines: `# DTC-delete patch v1`, `# source: {in_path} md5 {hashlib.md5(original).hexdigest()}`, `# generated: {datetime.date.today().isoformat()}`, `# {N} changes`. Change line: `f"{o:06X} {original[o]:02X} {data[o]:02X}  # {comment}"`.
  - `main()`: parse `--emit-patch PATH` (needs argument, else exit 2 like `--list`); snapshot `original = bytes(data)` after the gate; after the code loop, if not dry: refuse existing patch path unless `--force` (same message style as output guard), write `format_patch(...)`, catch OSError → `Cannot write patch {path}: {e}` exit 2; if dry: print the patch text under a `Patch (not written):` heading. Add patch path to the summary line.
- [ ] **Step 4: Run to verify GREEN:** `python3 -m pytest tests/test_patch.py -v` → PASS; then `python3 -m pytest -q` → 99 + new passing.
- [ ] **Step 5: Commit:** `git add dtc_delete.py tests/test_patch.py && git commit -m "feat: --emit-patch records byte changes in a patch file"`

### Task 2: Patch parser + `--apply-patch` (happy path & strict semantics)

**Files:**
- Modify: `dtc_delete.py`
- Test: `tests/test_patch.py`

**Interfaces:**
- Consumes: `format_patch` from Task 1.
- Produces: `parse_patch(text: str) -> list[tuple[int,int,int]]` — raises `PatchError` (new exception class) with a message; entries `(offset, old, new)`.
- CLI: `dtc_delete.py --apply-patch PATCH in out [--dry-run] [--force]`.

- [ ] **Step 1: Write failing tests:**
  - `test_apply_patch_reproduces_direct_run`: emit patch from stock (`4159 0402`) to `tmp/p.patch` + direct output `tmp/direct.bin`; apply patch to stock → `tmp/applied.bin`; assert `applied.bin == direct.bin` byte-for-byte. (Reads stock only; writes tmp.)
  - `test_apply_patch_already_applied`: apply the same patch to `tmp/direct.bin` → exit 0, output written, stdout has `ALREADY-APPLIED` lines and summary `0 applied, 2 already-applied`; output equals its input.
  - `test_apply_patch_mismatch_aborts_and_writes_nothing`: copy fixture, flip two status/code bytes so two lines mismatch; apply → exit 2, stdout lists both mismatch offsets, output file does not exist.
  - `test_apply_patch_dry_run_writes_nothing`: valid patch + `--dry-run` → exit 0, no output file, per-line status printed.
- [ ] **Step 2: Run to verify RED.**
- [ ] **Step 3: Implement in `dtc_delete.py`:**
  - `class PatchError(Exception)`.
  - `parse_patch(text)`: first non-blank line must equal `# DTC-delete patch v1` else `PatchError("not a v1 patch / missing version header")`; skip blank and `#` lines; change-line regex `^([0-9A-Fa-f]{6})\s+([0-9A-Fa-f]{2})\s+([0-9A-Fa-f]{2})` matched against the line with any `#...` comment stripped first; anything else → `PatchError` with line number; `old == new` → `PatchError("old == new")`; duplicate offset → `PatchError("duplicate offset")`. Return list of tuples.
  - `main()`: parse `--apply-patch PATH` (one arg); reject if combined with `--list` or extra code args (exit 2, message); read patch file (OSError → exit 2); `PatchError` → print message, exit 2; run the SAME geometry gate on input; for each entry: `data[o] == old` → mark applied; `data[o] == new` → already; else collect mismatch. Mismatches non-empty → print every `offset: has XX expected YY`, exit 2, write nothing. Dry-run → print statuses, write nothing. Else write output through the existing guards (out≠in, baselines, existing-output/`--force`) — guards run BEFORE verification so refusals win; summary `Wrote {out} ({applied} applied, {already} already-applied)`.
- [ ] **Step 4: Run to verify GREEN** (`tests/test_patch.py`, then full suite).
- [ ] **Step 5: Commit:** `git add dtc_delete.py tests/test_patch.py && git commit -m "feat: --apply-patch reproduces an edit with strict byte verification"`

### Task 3: Parse rejections & guard hardening

**Files:**
- Modify: `dtc_delete.py`
- Test: `tests/test_patch.py`

**Interfaces:**
- Consumes: `parse_patch`, `--apply-patch` from Task 2.

- [ ] **Step 1: Write failing tests:**
  - `test_apply_patch_rejects_bad_format`: hand-written patches — missing header; line `00CE742 06` (short); line `00CE742 0G 00` (bad hex); `old == new` line; duplicate offset — each exit 2 with a clear message.
  - `test_apply_patch_rejects_offset_beyond_bin`: offset `FFF000` in patch, fixture is 850 KB → exit 2.
  - `test_apply_patch_ignores_comment_tokens`: valid patch whose comment contains `zz zz zz` → applies fine.
  - `test_apply_patch_refuses_baseline_and_existing_outputs`: output = `stock.bin` → exit 2; existing output without `--force` → exit 2; with `--force` → proceeds.
  - `test_apply_patch_geometry_gate`: input with no codes in regions → exit 2 (same message family as existing gate).
  - `test_apply_patch_rejects_list_or_codes`: `--apply-patch p in out --list x` and `--apply-patch p in out 4159` → exit 2.
- [ ] **Step 2: Run to verify RED** (only the not-yet-covered ones fail).
- [ ] **Step 3: Implement** any missing rejections in `dtc_delete.py` (most should already pass from Tasks 1–2; fix what fails).
- [ ] **Step 4: Run to verify GREEN:** full suite `python3 -m pytest -q`.
- [ ] **Step 5: Commit:** `git add dtc_delete.py tests/test_patch.py && git commit -m "test: patch-mode rejection and guard coverage"`

### Task 4: Docs + anchors

**Files:**
- Modify: `README.md` (Usage + Files table rows for the two new flags)
- Modify: `AGENTS.md` is NOT edited (contract file — only on request).

- [ ] **Step 1: Update README usage block** with `--emit-patch` / `--apply-patch` examples and the one-line caveat that patches are data-level only (checksums still not recomputed).
- [ ] **Step 2: Verify anchors:** `python3 -m pytest -q` green; stock md5 `fee058eda980db535138662c1b489cc7` unchanged; 998-list dry run still `982 would-delete, 16 skipped`; byte-diff a real emitted patch round-trip against stock in `/tmp/opencode/` (probe script, deleted after).
- [ ] **Step 3: Commit:** `git add README.md && git commit -m "docs: patch-file mode usage"`

## Self-review notes

- Spec coverage: emit (T1), format+parse (T1/T2), strict apply semantics (T2), rejections+guards (T3), dry-run (T1/T2), docs+anchors (T4). GUI untouched by design.
- `delete()` untouched → `plan_batch_delete` unpacking stays valid; full suite proves it.
- Comment simplification (no occurrence numbering) is a recorded self-decision, not a spec conflict (comments are optional per spec).