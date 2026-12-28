# Patch-file mode for dtc_delete.py — design (approved 2026-12-28)

## Intent

Turn a completed edit into a reusable, verifiable recipe: exact bytes at exact
offsets. After a re-read of the ECU (e.g. post-tune), the same deletions must
re-apply identically — and any divergence between the new read and the read the
patch came from must be caught BEFORE writing.

## Goals

- `--emit-patch PATH`: while deleting codes, also write a human-readable patch
  file of every byte change (offset, old, new, code/mechanism comment).
- `--apply-patch PATCH in out`: reproduce the edit on a fresh bin with strict
  per-byte verification.
- Dry-run works for both surfaces; save guards apply identically.

## Non-goals

- No checksum work (hard rule — AGENTS.md).
- No replacement of the code-value flow; patches complement it.
- No GUI integration in v1.
- No lenient/skip-mismatch apply mode (defeats the verification point).

## Constraints

- Baselines never written (existing guard); output must be a NEW file unless
  `--force`.
- Geometry gate (size + codes in main AND dense) runs before patch apply.
- Stdlib only; core stays headless-testable via subprocess CLI tests.

## Patch format

```
# DTC-delete patch v1
# source: <input path> md5 <md5>
# generated: <ISO date>
# <N> changes
000CE7F1 06 00    # 4159 dense status-clear, group 4154/4159/415E/415F hidden
000CD744 12 00    # 0402 main zero, occurrence 1/2
```

- Header lines start with `#`; version line is `# DTC-delete patch v1`.
- Change lines: `<6-hex offset> <2-hex old> <2-hex new>` + optional `# comment`.
- Parser ignores comments; blank lines ignored.

## Apply semantics (strict)

Per line, against the fresh bin:

| Case | Action |
|---|---|
| byte == old | apply new |
| byte == new | report ALREADY-APPLIED, count as skipped |
| otherwise | abort exit 2, write nothing, list every mismatch offset |

Parse-time rejections (exit 2): duplicate offsets, `old == new`, bad hex,
offset beyond bin size, missing/malformed version header. Version mismatch
(other than v1) is a hard reject.

## CLI surfaces

- `dtc_delete.py in out CODE... --emit-patch patch.txt [--dry-run]`
  — dry-run prints the patch that WOULD be written, writes nothing.
- `dtc_delete.py --apply-patch patch.txt in out [--dry-run] [--force]`
  — same guards (input/out equality, baselines, existing output).
- `--apply-patch` takes exactly one patch path; codes/`--list` are rejected
  together with it.

## Approach chosen

Offset-driven patch beside the value-driven code flow. Rejected: patch-only
mode (loses the "delete these codes from any bin" interface), GUI journal
export (deferred to a later feature).

## Verification

- TDD: `tests/test_patch.py` via subprocess against the synthetic fixture.
  Anchors: existing 99 tests green; 998-list dry run still 982/16; stock md5
  unchanged; emitted patch re-applied to stock reproduces the direct-run output
  byte-for-byte.