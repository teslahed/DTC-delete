# DTC-delete Quick Start Guide

**Tool purpose**: Edit DTCs (Diagnostic Trouble Codes) in **EDC16C35 ECU flash dumps** — disable/enable individual codes or groups, with full reversibility.

> **⚠️ Checksums are NOT recomputed.** You must recalculate checksums externally (WinOLS, ECUTools, etc.) before flashing. The GUI/CLI shows a permanent warning banner.

---

## 1. Prerequisites

- **Python 3.10+** with `tkinter` (for GUI)
- **Valid EDC16C35 flash dump** — 2,097,152 bytes (2 MB), unencrypted
- **Checksum tool** — WinOLS, ECUTools, or equivalent for post-edit checksum fix

### Install
```bash
# Option A: Run directly (no install)
python3 dtc_delete.py --help
python3 dtc_gui.py

# Option B: Editable install (adds `dtc-delete` and `dtc-gui` commands)
pip install -e . --break-system-packages
dtc-delete --help
dtc-gui
```

---

## 2. Verify Your Dump Is Compatible

```bash
dtc-delete your_dump.bin --list-codes
```

**Success output** (shows DTCs with states):
```
DENSE 4159 @0CE3EC status 0xCE7F1=06 (enabled)
MAIN  0402 @0CD74A (enabled)
...
```

**Failure** = not EDC16C35, wrong size, or corrupted:
```
your_dump.bin is smaller than the DTC regions (123456 < 846684 bytes) — not a valid flash dump.
```

> **Common issue**: Partial dumps (e.g., only calibration region) won't work. You need the **full 2 MB flash**.

---

## 3. Typical Workflow

### GUI (recommended for exploration)
```bash
dtc-gui
```
1. **Open** your `.bin` file (File → Open…)
2. **Search** by code (e.g., `4159`) or name (e.g., `EGR`)
3. **Select** rows (click, Shift/Ctrl+click for multi-select)
4. **Disable** (Ctrl+D / Disable button) — hides the code
5. **Enable** (Ctrl+E / Enable button) — restores it
6. **Undo all** (Ctrl+Z) — reverts entire session
7. **Save as…** — writes NEW file (never overwrites input)
8. **Fix checksums** externally → flash

### CLI (for scripting / few codes)
```bash
# Dry run first (ALWAYS)
dtc-delete input.bin output.bin 4159 0402 --dry-run

# Real run
dtc-delete input.bin output.bin 4159 0402

# Read-only status check
dtc-delete input.bin --status 4159 0402

# Patch mode: record changes, apply to fresh read
dtc-delete input.bin output.bin 4159 --emit-patch changes.patch
dtc-delete --apply-patch changes.patch fresh_read.bin output.bin
```

---

## 4. Deletion Mechanics (what actually happens)

| Region | Action | Reversible? |
|--------|--------|-------------|
| **Dense (chassis)** | Clears **status byte** — hides code + 3 siblings sharing that byte | Yes — restore status byte |
| **Main (P-codes)** | **Zeros the 2-byte code** at all occurrences | Yes — restore original bytes |

> **Dense**: 934 codes, grouped 4 per status byte (282 bytes at `0xCE742`).
> **Main**: 64 unique P-codes, no status bytes (at `0xCD740`).

---

## 5. Output Files & Safety

| Rule | Enforced? |
|------|-----------|
| Never overwrites input file | ✅ Hard guard |
| Never writes `stock.bin` or reference bins | ✅ Hard guard |
| Output must be NEW file (or `--force`) | ✅ Guard |
| Dry-run writes nothing | ✅ |
| Checksums recomputed | ❌ **Never** — you must do this |

---

## 6. Common Tasks

### Disable a single code (e.g., EGR — `4159`)
```bash
dtc-delete dump.bin dump_no_egr.bin 4159
```

### Disable multiple codes
```bash
dtc-delete dump.bin dump_clean.bin 4159 0402 1234 P0101
```

### Use patch mode (safe for production)
```bash
# 1. Record changes on a known-good dump
dtc-delete master.bin master_patched.bin 4159 0402 --emit-patch egr_delete.patch

# 2. Apply same changes to a fresh ECU read (verifies byte-for-byte)
dtc-delete --apply-patch egr_delete.patch fresh_read.bin fresh_patched.bin
```

### Export current view to CSV (GUI)
- Apply filters (search, state: All/Enabled/Disabled)
- Click **Export CSV…** → saves visible rows with codes, offsets, names, states

---

## 7. Troubleshooting

| Error | Cause | Fix |
|-------|-------|-----|
| `smaller than the DTC regions` | Dump too small / partial | Get full 2 MB flash read |
| `no codes in the DTC regions` | Wrong ECU / corrupted | Verify ECU is EDC16C35 |
| `Refusing to overwrite` | Output exists | Use new filename or `--force` |
| `Invalid code` | Not 4 hex digits | Use format like `4159`, `0402`, `P0101` |
| GUI won't open (headless) | No display / `tkinter` missing | Install `python3-tk` (Debian/Ubuntu) |

---

## 8. File Reference

| File | Purpose |
|------|---------|
| `stock.bin` | Baseline reference (never modified) |
| `dtc_names.csv` | 789/998 codes named (manual > ISTA > MyPuppyD) |
| `dense_cluster_dtc_list.txt` | 934 dense codes with offsets & classification |
| `bin/*.bin` | Reference tunes (remap, sved, orig) — read-only |

---

## 9. Checksum Warning — Read This

> **The tool NEVER recomputes checksums.** EDC16 has multiple checksum regions (see `decomp/CKSUM*`). Flashing a modified binary without fixing checksums will brick the ECU.

**External tools that handle checksums:**
- **WinOLS** (commercial, industry standard)
- **ECUTools** / **Checksum correction plugins**
- **Custom scripts** (if you know the algorithm)

---

## 10. Getting Help

- Run any command with `--help` for usage
- `--dry-run` is your friend — use it every time
- Check `README.md` for deeper technical details
- Check `AGENTS.md` for developer contracts

---

**Remember**: This is a **surgical tool** for careful, individual DTC edits. No batch "delete all" — every change is deliberate, reversible, and verified.