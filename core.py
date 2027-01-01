#!/usr/bin/env python3
"""
Shared core primitives for DTC-delete tool.

This module contains the pure, headless logic used by both the CLI (dtc_delete.py)
and the GUI (dtc_gui.py). It has no tkinter dependencies and can be imported
without a display.
"""

import hashlib
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

CODE_RE = re.compile(r'[0-9A-Fa-f]{4}')

# Hard rule (AGENTS.md): the tool only ever writes to a NEW file — never over
# the input and never over a baseline. Mirrors the GUI's save guards.
BASELINES = ("stock.bin",
             "bin/stage1-DPF-EGR-4159-YK10KMXremap.bin",
             "bin/SVEDIT_DPF_OFF_EGR_OFF_Reworkfile.bin",
             "bin/stage1--YK10KMXorig.bin")

CODE_LO, CODE_HI   = 0xCDE72, 0xCE742   # dense code region [lo, hi)
STAT_LO, STAT_HI   = 0xCE742, 0xCE85C   # dense status table [lo, hi), 282 bytes
MAIN_LO, MAIN_HI   = 0xCD740, 0xCDE72   # main P-code region [lo, hi)

CHECKSUM_WARNING = ("Checksums NOT recomputed — recompute before flashing "
                    "(decomp/CKSUM*)")


def u16(b, o):
    """Read unsigned 16-bit big-endian from bytearray/bytes at offset o."""
    return (b[o] << 8) | b[o + 1]


def scan(data):
    """Build code -> offset maps for the main and dense regions."""
    dense = {}   # value -> offset (dense codes appear once)
    main = {}    # value -> [offsets] (a value may repeat)
    for o in range(CODE_LO, CODE_HI, 2):
        v = u16(data, o)
        if v:
            dense.setdefault(v, o)
    for o in range(MAIN_LO, MAIN_HI, 2):
        v = u16(data, o)
        if v:
            main.setdefault(v, []).append(o)
    return dense, main


def status_for(dense_off):
    """Return the status byte offset for a dense code offset."""
    return STAT_LO + ((dense_off - CODE_LO) // 2) // 4


def group_codes(data, dense_off):
    """The 4 code values sharing dense_off's status byte."""
    idx = (dense_off - CODE_LO) // 2
    base = CODE_LO + (idx // 4) * 4 * 2
    return [u16(data, base + 2 * k) for k in range(4)]


def delete(data, code, dry=False):
    """Delete one code value. Returns (action, detail) or (None, reason)."""
    dense, main = scan(data)
    v = int(code, 16)

    if v in dense:
        off = dense[v]
        st = status_for(off)
        grp = group_codes(data, off)
        cur = data[st]
        if cur == 0:
            # Already hidden — a no-op, not a delete (GUI toggle_dense
            # returns False for the same case; the tools must agree).
            return ("noop", f"{v:04X} @{off:05X}  status 0x{st:05X} "
                            f"already 0x00 — nothing to clear")
        if not dry:
            data[st] = 0
        return ("dense", f"{v:04X} @{off:05X}  status 0x{st:05X} "
                         f"0x{cur:02X}->0x00  hides group "
                         + " ".join(f"{c:04X}" for c in grp))

    if v in main:
        offs = main[v]
        if not dry:
            for o in offs:
                data[o] = 0
                data[o + 1] = 0
        return ("main", f"{v:04X} @{[hex(o) for o in offs]}  zeroed 2-byte code")

    return (None, f"{code} not present in main or dense region")


def change_comment(original, o):
    """Best-effort label for a changed byte: the code it belongs to."""
    if STAT_LO <= o < STAT_HI:
        base = CODE_LO + ((o - STAT_LO) // 4) * 8
        for k in range(4):
            code = u16(original, base + 2 * k)
            if code:
                return f"{code:04X} dense status-clear"
        return "dense status-clear"
    if MAIN_LO <= o < MAIN_HI:
        return f"{u16(original, o & ~1):04X} main zero"
    return "byte change"


def format_patch(original, data, in_path):
    """Human-readable patch text for every byte change original->data:
    header (version, source md5, date, count) then `offset old new  # comment`
    lines. Offsets are 6 hex digits, bytes 2."""
    import datetime
    changes = [(o, original[o], data[o]) for o in range(len(original))
               if original[o] != data[o]]
    lines = [
        "# DTC-delete patch v1",
        f"# source: {in_path} md5 {hashlib.md5(original).hexdigest()}",
        f"# generated: {datetime.date.today().isoformat()}",
        f"# {len(changes)} changes",
    ]
    for o, old, new in changes:
        lines.append(f"{o:06X} {old:02X} {new:02X}  # {change_comment(original, o)}")
    return "\n".join(lines) + "\n"


def format_patch_json(original, data, in_path):
    """JSON patch for every byte change original->data."""
    import json
    import datetime
    changes = [(o, original[o], data[o]) for o in range(len(original))
               if original[o] != data[o]]
    patch = {
        "version": 1,
        "source": in_path,
        "source_md5": hashlib.md5(original).hexdigest(),
        "generated": datetime.date.today().isoformat(),
        "changes": [
            {"offset": o, "old": old, "new": new, "comment": change_comment(original, o)}
            for o, old, new in changes
        ],
    }
    return json.dumps(patch, indent=2)


class PatchError(Exception):
    """Malformed patch file."""


def parse_patch(text):
    """Parse patch text -> list of (offset, old, new). Raises PatchError on
    anything malformed. Comments (#...) and blank lines are ignored; the
    version header must be the first non-blank line."""
    entries, seen = [], set()
    version_seen = False
    for lineno, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        if line.startswith('#'):
            if not version_seen:
                if line == "# DTC-delete patch v1":
                    version_seen = True
                elif line.startswith("# DTC-delete patch"):
                    raise PatchError(f"line {lineno}: unsupported patch "
                                     f"version (expected v1)")
            continue
        body = line.split('#')[0].strip()
        if not version_seen:
            raise PatchError(f"line {lineno}: change line before the "
                             f"'# DTC-delete patch v1' header")
        m = re.fullmatch(r'([0-9A-Fa-f]{6})\s+([0-9A-Fa-f]{2})\s+'
                         r'([0-9A-Fa-f]{2})', body)
        if not m:
            raise PatchError(f"line {lineno}: malformed change line "
                             f"{line!r}")
        off, old, new = (int(g, 16) for g in m.groups())
        if old == new:
            raise PatchError(f"line {lineno}: old == new (0x{old:02X}) "
                             f"at {off:06X}")
        if off in seen:
            raise PatchError(f"line {lineno}: duplicate offset {off:06X}")
        seen.add(off)
        entries.append((off, old, new))
    if not version_seen:
        raise PatchError("missing '# DTC-delete patch v1' header")
    return entries


def looks_like_edc16(data):
    """True if the main and dense code regions hold plausible nonzero codes.
    Catches empty/corrupt files that pass the size gate; a random file of the
    right size cannot be ruled out without EDC16 signatures."""
    main_hits = sum(1 for o in range(MAIN_LO, MAIN_HI, 2) if u16(data, o))
    dense_hits = sum(1 for o in range(CODE_LO, CODE_HI, 2) if u16(data, o))
    return main_hits > 0 and dense_hits > 0


def save_guard(in_path, out_path):
    """False if out resolves to the input path, or to stock.bin (always
    refused); True otherwise. The GUI only ever saves to a NEW file."""
    out = os.path.realpath(out_path)
    if out == os.path.realpath(in_path):
        return False
    stock = os.path.realpath(os.path.join(HERE, "stock.bin"))
    if out == stock:
        return False
    return True