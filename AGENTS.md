# AGENTS.md — DTC-delete project guidance

Guidance for agents working in this directory. Read README.md for the full
picture; this file is the working contract.

## Hard rules

- **Never modify `stock.bin` or the three reference bins** (remap, sved, orig).
  They are baselines. The tool only ever writes to a new output path.
- Throwaway probe scripts go in `/tmp/opencode/` and are **deleted after use**;
  keep the project dir to the final deliverable set (see README file table).
- Always `--dry-run` before a real run, and byte-diff any produced bin against
  its input to confirm only intended bytes changed.
- **Checksums are not recomputed** — flag this whenever output is meant to be
  flashed (EDC16 checksum regions exist; see `decomp/CKSUM*`).
- **`dtc_gui.py` never writes input files** — the save guard refuses the input
  path and `stock.bin` always; output goes only to a new file.
- **The GUI's core stays testable headless** — row building, toggling,
  compare, and save guard are pure functions in `dtc_gui.py`'s CORE section.
  The module imports tkinter at top level, but importing needs no display and
  opens no window; GUI wiring must not leak into them.
- **The GUI is surgical only** — there is no batch/list deletion path; every
  delete is one selected row (Disable/Enable), group disable on selected rows,
  or undo-all. Do not re-add a "delete from list" feature.

## Geometry quick reference (do not re-derive)

- Flash: 2,097,152 bytes, EDC16C35. Codes: 2-byte big-endian.
- Main P-codes `[0xCD740, 0xCDE72)`: 64 unique codes, no status bytes.
- Dense codes `[0xCDE72, 0xCE742)` (1128 slots = 934 DTCs + 194 non-DTC).
- Dense status `[0xCE742, 0xCE85C)`: 282 bytes, 4 codes per byte (group).
- `status_off = 0xCE742 + ((code_off − 0xCDE72) // 2) // 4`

## Mechanism decisions (user-confirmed — do not relitigate)

- Dense deletion = **clear the status byte only** (code bytes intact; hides
  all 4 group siblings). Verified: this is how remap deleted 4159.
- Main deletion = **zero the 2-byte code** (all occurrences). Verified: sved's
  exact 20 bytes. Reversible.
- Zeroing a main code removes the label, not the detection — firmware keeps
  detecting; scanner shows unknown. Dense status-clear is the real disable.

## Data contracts

- `dtc_names.csv` is the single name source for lists and report. Precedence:
  manual car-verified notes (`../OBD data reader/dtc_notes.csv`) > ISTA
  (`CodesErr.xml`, DMOTOR/DMOTOR2, code prefix stripped) > MyPuppyD dictionary
  (`../ECU map/MyPuppyD(v0.0.5)/user_messages/english.dtc`: `[BMW]`/`[BMW\…]`
  sections for manufacturer codes, pre-header generic section for SAE codes;
  other-brand sections never used). Unnamed = blank (1490 is the one blank
  main code — no source covers it).
- **Parser contract:** `dense_cluster_dtc_list.txt` lines are scanned from the END and the first 4-hex-digit token is the code; names/type must stay BEFORE the code token — rebuilding list lines must preserve that order.
- Report dense counts use the 934-code set from `dense_cluster_dtc_list.txt` as basis (not all 1128 slots).

## Patch mode contract (`--emit-patch` / `--apply-patch`)

- Header `# DTC-delete patch v1` must be the first non-blank line; source md5 line second.
- Change lines: `{off:06X} {old:02X} {new:02X}  # comment`.
- Strict apply: current byte must equal `old` (apply), equal `new` (ALREADY-APPLIED, no write), anything else → abort exit 2 listing all mismatches, write nothing.
- Emit mode: patch failure rolls back the output file; nothing partial is left behind.
- `--apply-patch` cannot be combined with code arguments; `--emit-patch` cannot be combined with them either.

## Verification numbers (sanity anchors)

- stock: 0 deletions. remap: 13 status clears (52 codes hidden).
- sved: 10 main zeros + 95 dense status clears + 40 zeroed code slots.
- Full stock scan: 0 deletions (baseline). Stock has 4 status bytes already
  0x00, hiding 16 dense codes at factory (would-report NOOP, not delete).
- stock md5: `fee058eda980db535138662c1b489cc7`.

## Style

- Keep analyses mechanical and byte-exact; verify against reference bins
  before claiming correctness.
- Sved is a full tune (~54% bytes differ) — compare DTC regions only.
