# DTC-delete — EDC16C35 DTC analysis & deletion tooling

Reverse-engineered tooling for analyzing and deleting diagnostic trouble codes
(DTCs) in Bosch EDC16C35 ECU flash dumps (2,097,152 bytes). Built from the
MINI r56 (YK10KMX) ECU; all mechanisms were derived from and verified
byte-for-byte against the stock baseline and two real tuned reference bins.

## Memory map (offsets in the 2 MB flash)

| Region | Range | Contents |
|---|---|---|
| Main P-code table | `[0xCD740, 0xCDE72)` | 64 unique P-codes, 2-byte big-endian, sparse (66 nonzero slots), **no status bytes** |
| Dense code slots | `[0xCDE72, 0xCE742)` | 1128 slots = 934 chassis DTCs (C-codes) + 194 non-DTC slots |
| Dense status table | `[0xCE742, 0xCE85C)` | 282 status bytes; **each covers 4 consecutive code slots** (a "group") |

Geometry:
- codes are 2-byte big-endian: `code = (b[o] << 8) | b[o+1]`
- `status_off = 0xCE742 + ((code_off − 0xCDE72) // 2) // 4`
- group classification by sorted code gaps within a group:
  `{x,x+1,x+2,x+3}` = signal (738 codes, implausibility/range),
  `{x,x+5,x+A,x+B}` = electrical (196 codes). Two mixed groups
  (`0xCE828`, `0xCE829`) contain non-DTC `cd87`/`cd8b` siblings.
- stock status values are mostly `0x06`, some `0x0A`/`0x13` — not uniform.

## Deletion mechanisms (user-confirmed, byte-verified)

1. **Dense (chassis) — status-byte clear.** Deleting code C sets its status
   byte to `0x00`; the 2-byte code stays intact. This hides the code **and its
   3 group siblings** (group-level side effect — all planned targets are safe).
   This is exactly how the remap reference achieved its deletions
   (code `4159` at `0xCE3EC` intact, status `0xCE7F1` `0x06→0x00`).
2. **Main (P-codes) — zero the 2-byte code** (all occurrences in the table),
   the method sved used. No status byte exists there, so zeroing is the only
   data-level lever.

Both are reversible: restore the changed bytes.

**Fault-path caveat:** zeroing a main code removes the code *number*, not the
fault *detection* — detection logic lives in firmware; a scanner would show
`0x0000`/unknown for that slot. Dense status-clearing is the real disable
lever.

## Usage

```bash
# single codes (dry run first, always)
python3 dtc_delete.py input.bin output.bin 4159 0402 --dry-run
python3 dtc_delete.py input.bin output.bin 4159 0402

# whole list (editable_dtc_list.txt: 998 codes; dense list: 934)
python3 dtc_delete.py input.bin output.bin --list editable_dtc_list.txt --dry-run

# patch mode: record every byte change as a reusable patch, then re-apply
# it to a fresh read with strict per-byte verification (aborts on mismatch)
python3 dtc_delete.py input.bin output.bin 4159 0402 --emit-patch edits.patch
python3 dtc_delete.py --apply-patch edits.patch fresh_read.bin output.bin --dry-run
```

Codes not present in either region are reported `SKIP` and never written.
`--list` lines are parsed from the end: the first 4-hex-digit token is the
code (names/type may precede it; `#` starts a comment). Files too small for
the DTC regions or with no codes in them are refused (exit 2). The output
must be a NEW file — an existing output is refused unless `--force` is
passed. Deleting an already-hidden dense code reports `NOOP`, not a delete.

Patches are data-level recipes only (`offset old new` lines plus a source
md5 header): `--emit-patch` writes them next to a deletion run (`--dry-run`
previews without writing), and `--apply-patch` verifies every `old` byte
against the fresh bin before writing — any mismatch aborts with exit 2 and
writes nothing; bytes already at `new` report `ALREADY-APPLIED`. Checksums
are still NOT recomputed by either mode (fix externally, e.g. SVedit).

Helper: `find_dtcs.py input.bin CODE...` finds *every* occurrence of a 2-byte
code anywhere in the file with hex context (useful for confirming table entries
vs coincidental bytes).

GUI: `python3 dtc_gui.py` opens a tkinter window over the same core logic —
load a bin read-only, browse MAIN/DENSE DTCs (name, code, offset, status),
toggle disable/enable, compare bins, and save. The search box filters both
panels live by code (hex, case-insensitive, `0x` prefix optional, prefix
match) **and by name** from `dtc_names.csv` (e.g. "dpf"); Enter jumps to the
first match, Ctrl+F focuses the box, Delete disables the selected rows.
Right-click a row for disable / enable / restore-from-stock / copy offsets /
**note…** (per-code notes persist in a `<bin>.notes.json` sidecar beside the
bin and show inline, e.g. `4159 — removed for DPF delete`). Dense rows also
get **Disable group (all 4)** to hide a whole status-byte group at once. In
the DENSE panel, the 4-slot groups that share one status byte are made
obvious: a `group` column shows each group's head code, alternating background
bands mark group boundaries (disabled rows turn pink), and a search for one
code shows its whole group.
**Compare with…** stacks one labelled section per reference bin (add several,
remove individually), and **Export compare…** writes the diff table to CSV —
save and export are both guarded: never the input, stock, reference bins, or
an opened compare reference. **Status view** shows all 282 dense status bytes
read-only with their group codes, reflecting session edits. **Non-DTC view**
lists the 194 dense slots outside the 934-code list, read-only.
**Batch delete from list…** deletes every code in a text list (preview first,
undoable, same semantics as the CLI). **Restore from
stock** applies the stock byte and keeps the undo entry, so **Undo all** still
recovers the original bytes. A persistent red banner warns that checksums are
NOT recomputed. Disable/enable messages name the affected group (e.g.
`4159 → group 4154/4159/415E/415F hidden`) and sibling rows refresh
immediately. Saving only writes a new file: the input path, `stock.bin`, and
every compare reference are always refused. The checksum caveat below still
applies to anything the GUI saves.

Launching: `./InstallLinux.sh` (Linux) / `InstallWindows.bat` (Windows) check
python3 + tkinter (stdlib-only GUI, no venv), build the icons, offer a
shortcut (project folder, then app menu + Desktop on Linux; Desktop + Start
Menu on Windows — each behind a Yes/No dialog), then start the GUI. The GUI
takes no command-line arguments — open bins through its file dialog. Icons:
`assets/icon.png` is used as-is on Linux; `tools/make_icons.py` builds
`assets/icon.ico` for the Windows shortcuts (a default is generated only if
the real PNG is missing).

## Files

| File | Role |
|---|---|
| `dtc_delete.py` | the deletion tool (code-value driven) |
| `dtc_gui.py` | tkinter GUI: browse/toggle MAIN+DENSE DTCs, name search, context menu + notes sidecar, group disable, batch delete from list, multi-bin compare + CSV export, status + non-DTC viewers, undo-all, dark-mode toggle (settings.json), save-as new file (pure core testable headless) |
| `InstallLinux.sh` / `InstallWindows.bat` | check python3+tkinter, build icons, offer shortcuts, start the GUI |
| `launcher.py` | per-machine shortcut creation (root/menu/Desktop; Yes/No dialogs; failure never blocks the app) |
| `tools/make_icons.py` | builds `assets/icon.ico` from `assets/icon.png` (stdlib only); generates a default PNG until the real icon arrives |
| `tests/test_launcher.py` | launcher tests (Linux-only; pytest via `pytest.ini` → `tests/`) |
| `find_dtcs.py` | occurrence finder with context |
| `dtc_names.csv` | name snapshot: `code,name,source` — 789/998 named (520 manual car-verified, 207 ISTA, 62 MyPuppyD dictionary; ISTA code prefixes stripped) |
| `dense_cluster_dtc_list.txt` | 934 chassis DTCs: `name  offset CODE signal|electrical`, grouped by high byte; also the report's 934-code basis |
| `editable_dtc_list.txt` | 998 codes (64 main + 934 dense), names prepended |
| `dtc_report.txt` | presence/deletion report of all bins vs `stock.bin`, named cleared groups |
| `remap_vs_orig_comparison.txt` | named orig-vs-remap diff with tune-goal mapping |
| `dtc_inventory.txt` | early code inventory (main table list) |
| `stock.bin` | **baseline — never modify** (md5 `fee058eda980db535138662c1b489cc7`) |
| `bin/stage1-DPF-EGR-4159-YK10KMXremap.bin` | reference: 13 dense status clears |
| `bin/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin` | reference: 10 main zeros + 95 dense clears + 40 zeroed code slots (full tune, ~54% bytes differ) |
| `bin/stage1--YK10KMXorig.bin` | reference: no DTC changes (= stock in DTC regions) |
| `decomp/`, `scripts/`, `test_vectors/` | prior reverse-engineering artifacts (decompiled DTC/checksum routines, probe scripts, test vectors) |
| `bin/` | the three reference bins (above) plus user bins and GUI `settings.json` |

## Verification history

- Tool reproduces remap's 13 status clears with **0 diffs** vs the remap bin,
  and sved's exact 20 changed main bytes.
- Dry run over the 998-list: 982 would-delete, 16 skipped (NOOP — stock has
  4 status bytes already 0x00, hiding 16 codes).
- Report expectations: stock 0 deletions; remap 13 clears (52 codes hidden,
  mapped to EGR-off / DPF-off / glow-4159 goals); sved 10 main + dense edits.

## Caveats

- **No checksum recomputation.** These are data-level edits only; EDC16 has
  checksum regions (see `decomp/CKSUM*`). Fix the checksum (SVedit/WinOLS)
  before flashing anything produced here.
- Group-level clearing hides all 4 codes sharing a status byte.
- sved is a full tune, not a pure stock+DTC-edit baseline — compare only its
  DTC regions.
- 209 of 998 codes are unnamed; of the 64 main P-codes only 1490 is unnamed.
  Names blank.

## Related projects

- `../OBD data reader/` — source of manual car-verified names (`dtc_notes.csv`)
- `../EC-APPS/EDIABAS/Bin/CodesErr.xml` — ISTA fault texts (DMOTOR/DMOTOR2)
- `../ECU map/MyPuppyD(v0.0.5)/user_messages/english.dtc` — DTC dictionary
  (`[BMW]` sections + generic SAE section; source of the 62 puppy-named codes)
- `../tuning-course-work/` — EDC16 tuning knowledge base
